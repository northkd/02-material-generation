"""Frozen ordered, alkali-containing <=20 primitive sites; official splits stay separate."""
from __future__ import annotations
from collections import Counter
import csv
import json
from pathlib import Path
import urllib.request

import numpy as np

from .io import digest, fresh_directory, read_jsonl, write_json, write_jsonl

DATA_COMMIT = "7121d159826efa2ba9500bf299250d96da37f146"
DATA_BASE = f"https://raw.githubusercontent.com/jiaor17/DiffCSP/{DATA_COMMIT}/data/mp_20"
ALKALI = {3, 11, 19}
SPLITS = ("train", "val", "test")


def validate_record(record):
    z = record["atomic_numbers"]
    f = np.asarray(record["frac_coords"], dtype=float)
    lattice = np.asarray(record["lattice"], dtype=float)
    if not 1 <= len(z) <= 20 or any(type(v) is not int or not 1 <= v <= 118 for v in z):
        raise ValueError("Require 1..20 integer, fully occupied atomic sites")
    if f.shape != (len(z), 3) or lattice.shape != (3, 3):
        raise ValueError("Inconsistent structure shape")
    if not np.isfinite(f).all() or not np.isfinite(lattice).all():
        raise ValueError("Non-finite structure")
    if np.linalg.det(lattice) <= 1e-8:
        raise ValueError("Require a nondegenerate positive-handed lattice")
    if "occupancies" in record and any(v != 1 for v in record["occupancies"]):
        raise ValueError("Partial occupancy and vacancy are outside scheme A")
    return record


def download_mp20(output):
    target = Path(output) / "data" / "mp20_raw"
    target.mkdir(parents=True, exist_ok=True)
    entries = []
    for split in SPLITS:
        p = target / f"{split}.csv"
        url = f"{DATA_BASE}/{split}.csv"
        if not p.exists():
            temporary = p.with_suffix(".part")
            with urllib.request.urlopen(url, timeout=120) as response, temporary.open("wb") as f:
                while block := response.read(1024 * 1024):
                    f.write(block)
            temporary.rename(p)
        entries.append({"split": split, "url": url, "sha256": digest(p), "size": p.stat().st_size})
    write_json(target / "source.json", {"repository": "https://github.com/jiaor17/DiffCSP",
              "commit": DATA_COMMIT, "data_origin": "CDVAE MP-20 via DiffCSP",
              "files": entries, "note": "Original train/val/test CSVs; no pretrained model is included."})
    return target


def prepare_mp20(raw, target, limit=0):
    from pymatgen.core import Structure
    from pymatgen.symmetry.analyzer import SpacegroupAnalyzer

    target = fresh_directory(target)
    records = {split: [] for split in SPLITS}
    counts = {}
    rejected = []
    seen_ids = set()
    for split in SPLITS:
        counter = Counter()
        with (Path(raw) / f"{split}.csv").open(newline="") as f:
            for index, row in enumerate(csv.DictReader(f)):
                counter["scanned"] += 1
                sample_id = row.get("material_id") or row.get("mp_id") or row.get("id")
                if not sample_id:
                    raise ValueError("CSV lacks a material identity; refusing an unverifiable split")
                try:
                    structure = Structure.from_str(row["cif"], fmt="cif")
                    if not structure.is_ordered:
                        counter["rejected_disorder"] += 1
                        continue
                    if not (set(structure.atomic_numbers) & ALKALI):
                        counter["rejected_no_Li_Na_K"] += 1
                        continue
                    primitive = SpacegroupAnalyzer(structure, symprec=0.01, angle_tolerance=5.0).find_primitive()
                    if primitive is None or not primitive.is_ordered:
                        raise ValueError("Primitive reduction failed or returned disorder")
                    primitive = primitive.get_reduced_structure(reduction_algo="niggli").get_sorted_structure()
                    if not 1 <= len(primitive) <= 20:
                        counter["rejected_site_count"] += 1
                        continue
                    if sample_id in seen_ids:
                        raise ValueError("Duplicate material ID within/across official splits")
                    # Cholesky removes only a global rotation from the cell metric.
                    # Fractional coordinates keep the same basis. This is not a global crystal canonicalizer.
                    lattice = np.asarray(primitive.lattice.matrix)
                    if np.linalg.det(lattice) < 0:
                        lattice[0] *= -1
                        frac = np.asarray(primitive.frac_coords).copy()
                        frac[:, 0] *= -1
                    else:
                        frac = primitive.frac_coords
                    record = validate_record({"id": str(sample_id), "split": split,
                        "source_kind": "real_mp20", "source_row": index,
                        "atomic_numbers": [int(x) for x in primitive.atomic_numbers],
                        "frac_coords": np.mod(frac, 1).tolist(),
                        "lattice": np.linalg.cholesky(lattice @ lattice.T).tolist()})
                    records[split].append(record)
                    seen_ids.add(sample_id)
                    counter["accepted"] += 1
                except Exception as exc:
                    if "Duplicate material ID" in str(exc):
                        raise
                    counter["parse_or_reduction_error"] += 1
                    rejected.append({"split": split, "id": str(sample_id), "error": str(exc)})
                if limit and len(records[split]) >= limit:
                    break
        if not records[split]:
            raise ValueError(f"No accepted records in {split}")
        counts[split] = dict(counter)
        write_jsonl(target / f"{split}.jsonl", records[split])
    manifest = {"kind": "real_mp20", "status": "ENGINEERING_SUBSET" if limit else "PILOT_DATA",
        "limit_per_split": limit, "original_commit": DATA_COMMIT,
        "preprocessing": {"ordered": True, "alkali": ["Li", "Na", "K"], "primitive_sites_max": 20,
            "symprec": 0.01, "angle_tolerance": 5.0, "reduction": "pymatgen Niggli then sorted sites",
            "lattice_gauge": "positive lower Cholesky of row-cell Gram matrix",
            "dedup": "material IDs checked; structural near-duplicate audit remains required before P1b"},
        "counts": counts, "files": {s: digest(target / f"{s}.jsonl") for s in SPLITS},
        "raw_files": {s: digest(Path(raw) / f"{s}.csv") for s in SPLITS}}
    write_json(target / "manifest.json", manifest)
    write_jsonl(target / "rejected.jsonl", rejected)
    return manifest


def make_fixture(target, seed=4301):
    """Analytic synthetic data for code verification, not a crystal benchmark or model output."""
    target = fresh_directory(target)
    rng = np.random.default_rng(seed)
    for split, count in (("train", 64), ("val", 24), ("test", 24)):
        rows = []
        for i in range(count):
            alkali = [3, 11, 19][int(rng.integers(3))]
            z = [alkali, 8, 8, 14]
            lattice = np.diag([4.5 + alkali / 20, 5.0, 5.5]) + np.tril(rng.normal(0, 0.08, (3, 3)), -1)
            frac = np.mod(np.array([[.1,.1,.1],[.6,.6,.1],[.6,.1,.6],[.1,.6,.6]]) + rng.normal(0,.025,(4,3)), 1)
            rows.append(validate_record({"id": f"synthetic-{split}-{i}", "split": split,
                        "source_kind": "synthetic_fixture", "atomic_numbers": z,
                        "frac_coords": frac.tolist(), "lattice": lattice.tolist()}))
        write_jsonl(target / f"{split}.jsonl", rows)
    manifest = {"kind": "synthetic_fixture", "status": "SMOKE_ONLY", "seed": seed,
                "files": {s: digest(target / f"{s}.jsonl") for s in SPLITS},
                "ground_truth": "Independent analytic generator; not generated by the trained model"}
    write_json(target / "manifest.json", manifest)
    return manifest


def load_dataset(path):
    path = Path(path)
    manifest = json.loads((path / "manifest.json").read_text())
    result = {s: read_jsonl(path / f"{s}.jsonl") for s in SPLITS}
    all_ids = set()
    for split, rows in result.items():
        if manifest["files"][split] != digest(path / f"{split}.jsonl"):
            raise ValueError(f"Dataset changed after preparation: {split}")
        for row in rows:
            validate_record(row)
            if row["split"] != split or row["id"] in all_ids:
                raise ValueError("Split mismatch or overlapping sample IDs")
            all_ids.add(row["id"])
    return result, manifest
