"""Finite smooth invariant features and descriptive two-sample diagnostics.

Not a complete crystal metric, not energy/DFT stability, and not a P1 GO rule.
"""
from __future__ import annotations
from itertools import combinations
import math
import numpy as np
from scipy.spatial.distance import cdist, pdist, squareform
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import balanced_accuracy_score
from sklearn.model_selection import StratifiedKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from .data import ALKALI, validate_record
from .p0metrics import Crystal, Site, RepresentationError, _finite_neighbor_records, determinant, validate_crystal

FEATURE_SIZE = 118 + 1 + 1 + 16 + 9 + 9


def rbf_mean(values, centers, width):
    if not len(values):
        return np.zeros(len(centers))
    return np.exp(-.5 * ((np.asarray(values)[:, None] - centers[None]) / width) ** 2).mean(0)


def features(row, neighbors):
    out = np.zeros(FEATURE_SIZE, dtype=float)
    for z in row["atomic_numbers"]:
        out[z - 1] += 1 / len(row["atomic_numbers"])
    info = {"id": row["id"], "alkali_hit": bool(set(row["atomic_numbers"]) & ALKALI),
            "feature_available": False, "geometry_valid": None}
    try:
        validate_record(row)
        crystal = Crystal(tuple(tuple(v) for v in row["lattice"]),
            tuple(Site(str(z), tuple(f)) for z, f in zip(row["atomic_numbers"], row["frac_coords"])))
        validate_crystal(crystal)
        radial = []
        angles = []
        chiral = []
        shortest = math.inf
        for site in crystal.sites:
            records = _finite_neighbor_records(crystal, site, initial_shell=1, round_digits=7,
                max_neighbors=neighbors, max_enumerated_images=200000)
            radii = [r for _, r, _ in records]
            shortest = min(shortest, min(radii))
            radial.append(rbf_mean(radii, np.linspace(0, 8, 16), .4))
            vectors = [np.asarray(v) / r for _, r, v in records]
            cosines = [float(np.clip(np.dot(a, b), -1, 1)) for a, b in combinations(vectors, 2)]
            angles.append(rbf_mean(cosines, np.linspace(-1, 1, 9), .15))
            triples = []
            keyed = [((species, round(radius, 7)), vector / radius)
                     for species, radius, raw_vector in records for vector in [np.asarray(raw_vector)]]
            for triple in combinations(keyed, 3):
                if len({key for key, _ in triple}) < 3:
                    continue
                ordered = sorted(triple, key=lambda item: item[0])
                triples.append(determinant([v for _, v in ordered]))
            chiral.append(rbf_mean(triples, np.linspace(-1, 1, 9), .15))
        volume_per_atom = np.linalg.det(np.asarray(row["lattice"])) / len(row["atomic_numbers"])
        out[118:] = np.concatenate([[1, np.log(volume_per_atom)], np.mean(radial, axis=0),
                                    np.mean(angles, axis=0), np.mean(chiral, axis=0)])
        info.update({"feature_available": True, "geometry_valid": bool(shortest >= .5 and volume_per_atom >= .1),
                     "minimum_periodic_distance_angstrom": shortest, "volume_per_atom_angstrom3": float(volume_per_atom)})
    except (ValueError, RepresentationError, np.linalg.LinAlgError, OverflowError) as exc:
        # Missing geometry is encoded explicitly. Every output remains in comparisons.
        # Enumeration resource failure is NOT evidence of physical invalidity.
        info["feature_error"] = str(exc)
    return out, info


def feature_matrix(rows, neighbors):
    pairs = [features(row, neighbors) for row in rows]
    return np.stack([v for v, _ in pairs]), [info for _, info in pairs]


def fit_metric(rows, settings):
    if len(rows) < 3:
        raise ValueError("Need at least 3 training records to calibrate metrics")
    x, info = feature_matrix(rows, settings["neighbors"])
    if not all(v["feature_available"] for v in info):
        raise ValueError("Metric failed on calibration data; inspect preprocessing instead of dropping truth")
    mean = x.mean(0)
    std = np.where(x.std(0) >= .05, x.std(0), 1.0)
    scaled = (x - mean) / std
    distances = pdist(scaled, metric="sqeuclidean")
    positive = distances[distances > 1e-12]
    bandwidth2 = float(np.median(positive)) if len(positive) else 1.0
    matrix = squareform(distances)
    np.fill_diagonal(matrix, np.inf)
    coverage_threshold2 = float(np.quantile(matrix.min(axis=1), .95))
    return {"name": "finite_periodic_smooth_features_v1", "dimension": FEATURE_SIZE,
            "mean": mean.tolist(), "std": std.tolist(), "bandwidth_squared": bandwidth2,
            "coverage_threshold_squared": coverage_threshold2, "fit_source": "train only",
            "calibration_ids": [r["id"] for r in rows], "neighbors": settings["neighbors"],
            "feature_blocks": ["composition 118", "geometry available", "log volume per atom",
                "radial RBF 16", "angle RBF 9", "signed normalized triple RBF 9"],
            "complete_or_characteristic_crystal_metric": False}


def mmd_u_from_kernel(kernel, left, right):
    n, m = len(left), len(right)
    if n < 2 or m < 2:
        raise ValueError("Unbiased MMD needs at least two samples per side")
    xx = kernel[np.ix_(left, left)]
    yy = kernel[np.ix_(right, right)]
    xy = kernel[np.ix_(left, right)]
    return float((xx.sum() - np.trace(xx)) / (n * (n - 1)) +
                 (yy.sum() - np.trace(yy)) / (m * (m - 1)) - 2 * xy.mean())


def compare(x, y, metric, settings, seed):
    all_x = np.concatenate([x, y])
    kernel = np.exp(-cdist(all_x, all_x, metric="sqeuclidean") / (2 * metric["bandwidth_squared"]))
    left = np.arange(len(x))
    right = np.arange(len(x), len(all_x))
    estimate = mmd_u_from_kernel(kernel, left, right)
    rng = np.random.default_rng(seed)
    exceed = 0
    for _ in range(settings["permutations"]):
        p = rng.permutation(len(all_x))
        exceed += mmd_u_from_kernel(kernel, p[:len(x)], p[len(x):]) >= estimate - 1e-12
    p_value = (exceed + 1) / (settings["permutations"] + 1) if settings["permutations"] else None
    labels = np.concatenate([np.zeros(len(x), dtype=int), np.ones(len(y), dtype=int)])
    folds = min(settings["c2st_folds"], len(x), len(y))
    accuracies = []
    if folds >= 2:
        for train, test in StratifiedKFold(folds, shuffle=True, random_state=seed).split(all_x, labels):
            estimator = make_pipeline(StandardScaler(), LogisticRegression(C=1.0, max_iter=1000, random_state=seed))
            estimator.fit(all_x[train], labels[train])
            accuracies.append(balanced_accuracy_score(labels[test], estimator.predict(all_x[test])))
    return {"left_n": len(x), "right_n": len(y), "mmd2_unbiased": estimate,
        "permutation_p_unadjusted": p_value, "permutations": settings["permutations"],
        "c2st_balanced_accuracy_cv": float(np.mean(accuracies)) if accuracies else None,
        "c2st_fold_scores": [float(v) for v in accuracies],
        "inference": "Descriptive pilot; p-values are unadjusted across comparisons/NFE. No formal decision."}


def validity(infos):
    total = len(infos)
    return {"total": total, "alkali_hit_rate": sum(r["alkali_hit"] for r in infos) / total,
        "geometry_valid_fraction_of_all": sum(r["geometry_valid"] is True for r in infos) / total,
        "geometry_unknown_fraction": sum(r["geometry_valid"] is None for r in infos) / total,
        "feature_available_rate": sum(r["feature_available"] for r in infos) / total,
        "meaning": "Geometric sanity only: minimum periodic distance >=0.5 A, volume/atom >=0.1 A^3. Not chemical or energetic stability."}


def evaluate_routes(direct, staged, reference, metric, settings, seed):
    values, infos = {}, {}
    for name, rows in (("direct", direct), ("staged", staged), ("data", reference)):
        raw, infos[name] = feature_matrix(rows, settings["neighbors"])
        if name == "data" and not all(r["feature_available"] for r in infos[name]):
            raise ValueError("Metric failed on held-out truth; run cannot silently omit those records")
        values[name] = (raw - np.asarray(metric["mean"])) / np.asarray(metric["std"])
    comparisons = {f"{a}_vs_{b}": compare(values[a], values[b], metric, settings, seed + i)
                   for i, (a, b) in enumerate((("direct", "staged"), ("direct", "data"), ("staged", "data")))}
    coverage = {name: float((cdist(values["data"], values[name], metric="sqeuclidean").min(1)
                            <= metric["coverage_threshold_squared"]).mean()) for name in ("direct", "staged")}
    report = {"comparisons": comparisons, "validity": {name: validity(rows) for name, rows in infos.items()},
        "per_sample_checks": infos, "feature_coverage_of_heldout": coverage,
        "staged_exact_lock_rate": sum(r["atomic_numbers"] == r["condition_atomic_numbers"] for r in staged) / len(staged),
        "all_generated_samples_retained": True, "filtering_or_topk": False,
        "metric_limitation": "Finite descriptors can miss physical differences; generated feature failures have an explicit missing-geometry indicator."}
    return report, values
