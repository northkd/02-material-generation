#!/usr/bin/env python3
"""Run the dependency-free confirmatory TQPC P0 representation audit."""

from __future__ import annotations

import argparse
from functools import partial
import hashlib
import json
import math
from pathlib import Path
import random
import resource
from statistics import NormalDist, median
import sys
import time

from p0metrics import (
    Crystal,
    RepresentationError,
    Site,
    determinant,
    four_state_case,
    generic_invariant_distance,
    generic_multibody_distance,
    jensen_shannon_divergence,
    marginal_distribution,
    mirror_x_positive_cell,
    origin_shift,
    permute_sites,
    proper_rotation,
    quotient_aware_distance,
    random_chiral_crystal,
    raw_vector_distance,
    supercell_diagonal,
    supercell_general,
    total_variation,
    transform_basis,
    validate_crystal,
)


def clopper_pearson_zero_upper(sample_size: int, *, confidence: float = 0.95) -> float:
    """Exact one-sided binomial upper bound when zero failures are observed."""
    if sample_size <= 0:
        raise ValueError("sample_size must be positive")
    if not 0.0 < confidence < 1.0:
        raise ValueError("confidence must lie strictly between zero and one")
    return 1.0 - (1.0 - confidence) ** (1.0 / sample_size)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def wilson_upper(failures: int, sample_size: int, *, confidence: float = 0.95) -> float:
    """One-sided Wilson upper bound, used only when failures are nonzero."""
    if sample_size <= 0 or not 0 <= failures <= sample_size:
        raise ValueError("require 0 <= failures <= sample_size and sample_size > 0")
    if not 0.0 < confidence < 1.0:
        raise ValueError("confidence must lie strictly between zero and one")
    proportion = failures / sample_size
    z = NormalDist().inv_cdf(confidence)
    denominator = 1.0 + z * z / sample_size
    center = proportion + z * z / (2.0 * sample_size)
    radius = z * math.sqrt(
        proportion * (1.0 - proportion) / sample_size
        + z * z / (4.0 * sample_size * sample_size)
    )
    return min(1.0, (center + radius) / denominator)


def failure_upper(failures: int, sample_size: int, *, confidence: float) -> float:
    if failures == 0:
        return clopper_pearson_zero_upper(sample_size, confidence=confidence)
    return wilson_upper(failures, sample_size, confidence=confidence)


def fixed_chiral_crystal() -> Crystal:
    return Crystal(
        lattice=((4.1, 0.2, 0.1), (0.3, 5.0, 0.2), (0.4, 0.6, 6.2)),
        sites=(
            Site("Li", (0.08, 0.12, 0.15)),
            Site("Na", (0.31, 0.24, 0.29)),
            Site("O", (0.18, 0.48, 0.37)),
            Site("F", (0.42, 0.33, 0.61)),
        ),
    )


def metric_kwargs(config):
    return {
        "initial_shell": config["initial_candidate_shell"],
        "round_digits": config["signature_round_digits"],
        "max_neighbors": config["max_neighbors"],
        "max_enumerated_images": config["max_enumerated_images_per_center"],
        "determinant_floor": config["lattice_determinant_floor"],
    }


def repeated_species_chiral_crystal() -> Crystal:
    base = fixed_chiral_crystal()
    return Crystal(
        lattice=base.lattice,
        sites=(
            Site("Li", base.sites[0].frac),
            Site("Co", base.sites[1].frac),
            Site("O", base.sites[2].frac),
            Site("O", base.sites[3].frac),
        ),
    )


def legal_transformations(crystal: Crystal):
    rotation_30 = (
        (0.8660254037844386, -0.5, 0.0),
        (0.5, 0.8660254037844386, 0.0),
        (0.0, 0.0, 1.0),
    )
    return {
        "origin_shift": origin_shift(crystal, (0.93, -0.21, 0.47)),
        "atom_permutation": permute_sites(crystal, (2, 0, 3, 1)),
        "proper_rotation": proper_rotation(crystal, rotation_30),
        "primitive_basis_SL3Z": transform_basis(
            crystal, ((0, 1, 0), (-1, 0, 0), (0, 0, 1))
        ),
        "strong_shear_SL3Z": transform_basis(
            crystal, ((1, 20, -5), (0, 1, 0), (0, 0, 1))
        ),
        "multi_axis_SL3Z": transform_basis(
            crystal, ((1, 2, -1), (0, 1, 3), (0, 0, 1))
        ),
        "conventional_2x1x1": supercell_diagonal(crystal, (2, 1, 1)),
        "supercell_2x2x1": supercell_diagonal(crystal, (2, 2, 1)),
        "general_supercell_det2": supercell_general(
            crystal, ((1, 1, 0), (0, 2, 1), (0, 0, 1))
        ),
        "general_supercell_det3": supercell_general(
            crystal, ((1, 1, 0), (0, 1, 0), (0, 0, 3))
        ),
    }


def invalid_fixtures(base: Crystal):
    return {
        "split_occupancy": Crystal(base.lattice, (Site("Li", (0.1, 0.2, 0.3), 0.5),)),
        "empty_site": Crystal(base.lattice, (Site("Li", (0.1, 0.2, 0.3), 0.0),)),
        "vacancy_label": Crystal(base.lattice, (Site("vacancy", (0.1, 0.2, 0.3)),)),
        "duplicate_records": Crystal(
            base.lattice,
            (Site("Li", (0.1, 0.2, 0.3)), Site("Na", (1.1, 0.2, 0.3))),
        ),
        "singular_lattice": Crystal(
            ((1.0, 0.0, 0.0), (2.0, 0.0, 0.0), (0.0, 0.0, 1.0)),
            (Site("Li", (0.1, 0.2, 0.3)),),
        ),
        "left_handed_lattice": Crystal(
            ((-1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)),
            (Site("Li", (0.1, 0.2, 0.3)),),
        ),
    }


def metric_distances(left: Crystal, right: Crystal, kwargs):
    return {
        "raw": raw_vector_distance(left, right),
        "generic_radial": generic_invariant_distance(left, right, **kwargs),
        "generic_multibody": generic_multibody_distance(left, right, **kwargs),
        "quotient_aware": quotient_aware_distance(left, right, **kwargs),
    }


def evaluate_fixed(config):
    tolerance = config["distance_tolerance"]
    kwargs = metric_kwargs(config)
    base = fixed_chiral_crystal()
    legal_rows = []
    for name, transformed in legal_transformations(base).items():
        distances = metric_distances(base, transformed, kwargs)
        invariant_pass = all(
            distances[key] <= tolerance
            for key in ("generic_radial", "generic_multibody", "quotient_aware")
        )
        legal_rows.append(
            {"fixture": name, "distances": distances, "invariance_pass": invariant_pass}
        )

    mirror = mirror_x_positive_cell(base)
    mirror_distances = metric_distances(base, mirror, kwargs)

    invalid_rows = []
    for name, fixture in invalid_fixtures(base).items():
        try:
            validate_crystal(fixture, determinant_floor=config["lattice_determinant_floor"])
            invalid_rows.append({"fixture": name, "rejected": False, "reason": None})
        except RepresentationError as exc:
            invalid_rows.append({"fixture": name, "rejected": True, "reason": str(exc)})

    direct, staged, validity = four_state_case()
    four_state = {
        "prototype_marginal_tv": total_variation(
            marginal_distribution(direct, "prototype"),
            marginal_distribution(staged, "prototype"),
        ),
        "environment_marginal_tv": total_variation(
            marginal_distribution(direct, "environment"),
            marginal_distribution(staged, "environment"),
        ),
        "joint_tv": total_variation(direct, staged),
        "joint_js": jensen_shannon_divergence(direct, staged),
        "validity": validity,
    }

    shear_rejected = False
    shear_reason = None
    try:
        proper_rotation(base, ((1.0, 1.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)))
    except ValueError as exc:
        shear_rejected = True
        shear_reason = str(exc)

    mono_small = Crystal(
        ((3.0, 0.0, 0.0), (0.0, 3.0, 0.0), (0.0, 0.0, 3.0)),
        (Site("Li", (0.0, 0.0, 0.0)),),
    )
    mono_large = Crystal(
        ((4.0, 0.0, 0.0), (0.0, 4.0, 0.0), (0.0, 0.0, 4.0)),
        (Site("Li", (0.0, 0.0, 0.0)),),
    )
    repeated = repeated_species_chiral_crystal()
    regressions = {
        "det_one_shear_rejected": shear_rejected,
        "det_one_shear_reason": shear_reason,
        "monoatomic_scale": metric_distances(mono_small, mono_large, kwargs),
        "repeated_species_mirror": metric_distances(
            repeated, mirror_x_positive_cell(repeated), kwargs
        ),
    }
    return {
        "four_state": four_state,
        "legal_equivalences": legal_rows,
        "mirror": {
            "distances": mirror_distances,
            "generic_multibody_is_blind": mirror_distances["generic_multibody"] <= tolerance,
            "quotient_detects": mirror_distances["quotient_aware"] > config["mirror_threshold"],
        },
        "invalid_inputs": invalid_rows,
        "review_regressions": regressions,
    }


def random_sl3z(rng: random.Random, *, operations: int, shear_limit: int):
    """Generate a bounded determinant-one integer matrix by elementary row additions."""
    matrix = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    for _ in range(operations):
        for _attempt in range(100):
            target, source = rng.sample(range(3), 2)
            factor = rng.choice(tuple(range(-shear_limit, 0)) + tuple(range(1, shear_limit + 1)))
            candidate = [row[:] for row in matrix]
            candidate[target] = [
                candidate[target][j] + factor * candidate[source][j] for j in range(3)
            ]
            if max(abs(value) for row in candidate for value in row) <= shear_limit:
                matrix = candidate
                break
        else:
            raise RuntimeError("failed to sample a bounded SL(3,Z) transform")
    result = tuple(tuple(row) for row in matrix)
    if round(determinant(result)) != 1:
        raise RuntimeError("internal SL(3,Z) generator error")
    return result


def random_general_supercell(rng: random.Random, case_id: int):
    shear_a = rng.randint(-2, 2)
    shear_b = rng.randint(-2, 2)
    families = (
        ((2, shear_a, shear_b), (0, 1, 0), (0, 0, 1)),
        ((1, shear_a, 0), (0, 2, shear_b), (0, 0, 1)),
        ((1, shear_a, 0), (0, 1, shear_b), (0, 0, 3)),
    )
    return families[case_id % len(families)]


def random_legal_transform(base: Crystal, rng: random.Random, case_id: int, config):
    rotation = ((0.0, -1.0, 0.0), (1.0, 0.0, 0.0), (0.0, 0.0, 1.0))
    kind = case_id % 7
    if kind == 0:
        return "origin_shift", origin_shift(
            base, tuple(rng.uniform(-2.0, 2.0) for _ in range(3))
        )
    if kind == 1:
        return "atom_permutation", permute_sites(base, tuple(rng.sample(range(4), 4)))
    if kind == 2:
        return "proper_rotation", proper_rotation(base, rotation)
    if kind == 3:
        matrix = random_sl3z(
            rng,
            operations=config["random_sl3z_operations"],
            shear_limit=config["random_sl3z_shear_limit"],
        )
        return "random_SL3Z", transform_basis(base, matrix)
    if kind == 4:
        return "fixed_strong_SL3Z", transform_basis(
            base, ((1, 20, -5), (0, 1, 0), (0, 0, 1))
        )
    if kind == 5:
        matrix = random_general_supercell(rng, case_id)
        return "general_supercell", supercell_general(base, matrix)
    return "diagonal_supercell", supercell_diagonal(base, (2, 1, 1))


def evaluate_random(config):
    seed = config["random_seed"]
    tolerance = config["distance_tolerance"]
    confidence = config["one_sided_confidence"]
    legal_count = config["random_legal_cases"]
    mirror_count = config["random_chiral_mirror_cases"]
    kwargs = metric_kwargs(config)
    species_patterns = tuple(tuple(pattern) for pattern in config["random_species_patterns"])

    legal_rng = random.Random(seed)
    legal_failures = []
    transform_counts = {}
    species_pattern_counts = {}
    max_distances = {key: 0.0 for key in ("generic_radial", "generic_multibody", "quotient_aware")}
    for case_id in range(legal_count):
        species_pattern = species_patterns[case_id % len(species_patterns)]
        pattern_name = "/".join(species_pattern)
        species_pattern_counts[pattern_name] = species_pattern_counts.get(pattern_name, 0) + 1
        base = random_chiral_crystal(
            legal_rng,
            boundary_case=(case_id % 4 == 0),
            species_pattern=species_pattern,
        )
        name, transformed = random_legal_transform(base, legal_rng, case_id, config)
        transform_counts[name] = transform_counts.get(name, 0) + 1
        distances = metric_distances(base, transformed, kwargs)
        for key in max_distances:
            max_distances[key] = max(max_distances[key], distances[key])
        if any(distances[key] > tolerance for key in max_distances):
            legal_failures.append(
                {"case_id": case_id, "transform": name, "distances": distances}
            )

    mirror_rng = random.Random(seed + 1)
    mirror_failures = []
    baseline_false_positives = []
    baseline_detected_count = 0
    min_quotient = math.inf
    max_multibody = 0.0
    mirror_pattern_counts = {}
    for case_id in range(mirror_count):
        species_pattern = species_patterns[case_id % len(species_patterns)]
        pattern_name = "/".join(species_pattern)
        mirror_pattern_counts[pattern_name] = mirror_pattern_counts.get(pattern_name, 0) + 1
        base = random_chiral_crystal(
            mirror_rng,
            boundary_case=(case_id % 4 == 0),
            species_pattern=species_pattern,
        )
        distances = metric_distances(base, mirror_x_positive_cell(base), kwargs)
        max_multibody = max(max_multibody, distances["generic_multibody"])
        min_quotient = min(min_quotient, distances["quotient_aware"])
        if distances["generic_multibody"] > tolerance:
            baseline_false_positives.append({"case_id": case_id, "distances": distances})
        if distances["generic_multibody"] > config["mirror_threshold"]:
            baseline_detected_count += 1
        if distances["quotient_aware"] <= config["mirror_threshold"]:
            mirror_failures.append({"case_id": case_id, "distances": distances})

    return {
        "seed": seed,
        "legal": {
            "cases": legal_count,
            "transform_counts": transform_counts,
            "species_pattern_counts": species_pattern_counts,
            "failures": len(legal_failures),
            "failure_examples": legal_failures[:10],
            "max_distances": max_distances,
            "failure_rate_upper": failure_upper(
                len(legal_failures), legal_count, confidence=confidence
            ),
        },
        "chiral_mirror": {
            "cases": mirror_count,
            "quotient_failures": len(mirror_failures),
            "failure_examples": mirror_failures[:10],
            "generic_multibody_false_positives": len(baseline_false_positives),
            "generic_multibody_false_positive_examples": baseline_false_positives[:10],
            "generic_multibody_detected_count": baseline_detected_count,
            "minimum_quotient_distance": min_quotient,
            "maximum_generic_multibody_distance": max_multibody,
            "species_pattern_counts": mirror_pattern_counts,
            "failure_rate_upper": failure_upper(
                len(mirror_failures), mirror_count, confidence=confidence
            ),
        },
    }


def evaluate_known_limitations(config):
    """Re-run the previously failing basis change plus harder fixed transforms."""
    tolerance = config["distance_tolerance"]
    kwargs = metric_kwargs(config)
    base = fixed_chiral_crystal()
    transforms = (
        ((1, 2, 0), (0, 1, 0), (0, 0, 1)),
        ((1, 20, -5), (0, 1, 0), (0, 0, 1)),
        ((2, 1, 0), (1, 1, 0), (0, 0, 1)),
        ((1, 2, -1), (0, 1, 3), (0, 0, 1)),
    )
    cases = []
    for transform in transforms:
        distances = metric_distances(base, transform_basis(base, transform), kwargs)
        cases.append(
            {
                "transform": transform,
                "distances": distances,
                "invariance_pass": all(
                    distances[key] <= tolerance
                    for key in ("generic_radial", "generic_multibody", "quotient_aware")
                ),
            }
        )
    passed = all(case["invariance_pass"] for case in cases)
    return {
        "adaptive_enumeration_strong_SL3Z": {
            "cases": cases,
            "invariance_pass": passed,
            "status": "RESOLVED" if passed else "FAILED",
        },
        "remaining_scope_limitations": [
            "finite local pseudometrics are not claimed to be characteristic",
            "configured enumeration budget may return UNSUPPORTED instead of an incorrect distance",
            "near-zero or canonically unordered chiral triples can be inconclusive",
        ],
    }


def benchmark_metrics(config):
    base = fixed_chiral_crystal()
    pairs = list(legal_transformations(base).items())
    pairs.append(("chiral_mirror", mirror_x_positive_cell(base)))
    repetitions = config["benchmark_repetitions"]
    kwargs = metric_kwargs(config)
    functions = {
        "raw": raw_vector_distance,
        "generic_radial": partial(generic_invariant_distance, **kwargs),
        "generic_multibody": partial(generic_multibody_distance, **kwargs),
        "quotient_aware": partial(quotient_aware_distance, **kwargs),
    }
    results = {}
    for name, function in functions.items():
        for _, comparison in pairs:
            function(base, comparison)
        elapsed = []
        for _ in range(repetitions):
            start = time.perf_counter_ns()
            for _, comparison in pairs:
                function(base, comparison)
            elapsed.append((time.perf_counter_ns() - start) / 1_000_000.0)
        results[name] = {
            "median_ms": median(elapsed),
            "repetitions": repetitions,
            "pair_count": len(pairs),
        }
    return results


def decide(fixed, random_results, known_limitations, config):
    tolerance = config["distance_tolerance"]
    mirror_threshold = config["mirror_threshold"]
    regressions = fixed["review_regressions"]
    mono = regressions["monoatomic_scale"]
    repeated = regressions["repeated_species_mirror"]
    core_ok = (
        config["run_type"] == "confirmatory"
        and config["output_contract_status"] == "frozen"
        and fixed["four_state"]["prototype_marginal_tv"] <= tolerance
        and fixed["four_state"]["environment_marginal_tv"] <= tolerance
        and abs(fixed["four_state"]["joint_tv"] - 1.0) <= tolerance
        and abs(fixed["four_state"]["joint_js"] - math.log(2.0)) <= 1e-12
        and all(row["invariance_pass"] for row in fixed["legal_equivalences"])
        and fixed["mirror"]["quotient_detects"]
        and all(row["rejected"] for row in fixed["invalid_inputs"])
        and regressions["det_one_shear_rejected"]
        and mono["generic_multibody"] > mirror_threshold
        and mono["quotient_aware"] > mirror_threshold
        and repeated["quotient_aware"] > mirror_threshold
        and random_results["legal"]["failures"] == 0
        and random_results["chiral_mirror"]["quotient_failures"] == 0
        and known_limitations["adaptive_enumeration_strong_SL3Z"]["invariance_pass"]
    )
    if not core_ok:
        return {
            "candidate_verdict": "P0 NO-GO",
            "project_gate": "P1 BLOCKED",
            "project_gate_reasons": ["至少一项冻结的 P0 硬门槛失败；先查 metrics.json。"],
        }
    baseline_blind = (
        fixed["mirror"]["generic_multibody_is_blind"]
        and repeated["generic_multibody"] <= tolerance
        and random_results["chiral_mirror"]["generic_multibody_false_positives"] == 0
    )
    baseline_detects_all = (
        fixed["mirror"]["distances"]["generic_multibody"] > mirror_threshold
        and repeated["generic_multibody"] > mirror_threshold
        and random_results["chiral_mirror"]["generic_multibody_detected_count"]
        == random_results["chiral_mirror"]["cases"]
    )
    if baseline_detects_all:
        return {
            "candidate_verdict": "P0 DOWNGRADE",
            "project_gate": "P1 MAY START WITH DOWNGRADED CLAIM",
            "project_gate_reasons": [
                "generic multibody 已达到同样的镜像区分目标，不能主张 quotient-specific 增益。"
            ],
        }
    if not baseline_blind:
        return {
            "candidate_verdict": "P0 NO-GO",
            "project_gate": "P1 BLOCKED",
            "project_gate_reasons": [
                "反射不变量 generic multibody 出现非零但又未稳定达到降级门槛，先排查实现或数值误差。"
            ],
        }
    return {
        "candidate_verdict": "P0 GO",
        "project_gate": "P1 MAY START",
        "project_gate_reasons": [],
        "claim_boundary": (
            "只放行 P1 的实证研究；不把有限局部 pseudometric 宣称为完整或 characteristic 的商空间 metric。"
        ),
    }


def render_report(result):
    fixed = result["fixed"]
    random_results = result["random"]
    verdict = result["verdict"]
    lines = [
        "# P0 Representation Report — Confirmatory Run",
        "",
        f"- Run ID: `{result['run_id']}`",
        f"- Status: **{verdict['candidate_verdict']}**",
        f"- Project gate: **{verdict['project_gate']}**",
        f"- Wall-clock: {result['resources']['wall_clock_seconds']:.3f} s",
        f"- Peak RSS: {result['resources']['peak_rss_mib']:.2f} MiB",
        f"- Config SHA-256: `{result['provenance']['config_sha256']}`",
        f"- Metric code SHA-256: `{result['provenance']['metric_code_sha256']}`",
        f"- Runner SHA-256: `{result['provenance']['runner_sha256']}`",
        "",
        "> 结论只覆盖冻结的方案 A、固定反例和合成生成器。P0 放行表示可以开始 P1，不等于已经证明局部签名完备。",
        "",
        "## 四状态精确反例",
        "",
        "| 指标 | 结果 | 预期 |",
        "|---|---:|---:|",
        f"| prototype marginal TV | {fixed['four_state']['prototype_marginal_tv']:.12g} | 0 |",
        f"| environment marginal TV | {fixed['four_state']['environment_marginal_tv']:.12g} | 0 |",
        f"| joint TV | {fixed['four_state']['joint_tv']:.12g} | 1 |",
        f"| joint JS | {fixed['four_state']['joint_js']:.12g} | log(2) |",
        "",
        "## 固定合法等价 fixture",
        "",
        "| Fixture | Raw | Generic radial | Generic multibody | Quotient-aware | Pass |",
        "|---|---:|---:|---:|---:|---|",
    ]
    for row in fixed["legal_equivalences"]:
        d = row["distances"]
        lines.append(
            f"| {row['fixture']} | {d['raw']:.6g} | {d['generic_radial']:.6g} | "
            f"{d['generic_multibody']:.6g} | {d['quotient_aware']:.6g} | "
            f"{'PASS' if row['invariance_pass'] else 'FAIL'} |"
        )

    mirror = fixed["mirror"]["distances"]
    lines.extend(
        [
            "",
            "## 镜像、非法表示与回归",
            "",
            (
                "固定手性镜像："
                f"generic radial={mirror['generic_radial']:.6g}，"
                f"generic multibody={mirror['generic_multibody']:.6g}，"
                f"quotient-aware={mirror['quotient_aware']:.6g}。"
            ),
            "",
            "| 非法输入 | 处理 | 原因 |",
            "|---|---|---|",
        ]
    )
    for row in fixed["invalid_inputs"]:
        lines.append(
            f"| {row['fixture']} | {'REJECT' if row['rejected'] else 'ACCEPT (FAIL)'} | "
            f"{row['reason'] or '未拒绝'} |"
        )
    regressions = fixed["review_regressions"]
    mono = regressions["monoatomic_scale"]
    repeated = regressions["repeated_species_mirror"]
    lines.extend(
        [
            "",
            f"- det=1 非正交剪切：{'已拒绝' if regressions['det_one_shear_rejected'] else '仍被误收'}。",
            f"- 单元素尺度反例：generic multibody={mono['generic_multibody']:.6g}，quotient-aware={mono['quotient_aware']:.6g}。",
            f"- Li/Co/O/O 镜像：generic multibody={repeated['generic_multibody']:.6g}，quotient-aware={repeated['quotient_aware']:.6g}。",
        ]
    )

    confidence_percent = 100 * result["config"]["one_sided_confidence"]
    resolved = result["known_limitations"]["adaptive_enumeration_strong_SL3Z"]
    lines.extend(
        [
            "",
            "## Held-out 随机性质测试",
            "",
            f"- Seed：`{random_results['seed']}`；本次配置标记为 `{result['config']['run_type']}`。",
            f"- 合法等价：{random_results['legal']['cases']} 例，失败 {random_results['legal']['failures']} 例；{confidence_percent:.0f}% 单侧失败率上界 {random_results['legal']['failure_rate_upper']:.4%}。",
            f"- 手性镜像：{random_results['chiral_mirror']['cases']} 例，quotient 失败 {random_results['chiral_mirror']['quotient_failures']} 例，generic multibody 误报 {random_results['chiral_mirror']['generic_multibody_false_positives']} 例；失败率上界 {random_results['chiral_mirror']['failure_rate_upper']:.4%}。",
            f"- 旧强基变换反例及扩展组：**{resolved['status']}**（{len(resolved['cases'])} 个固定变换）。",
            "- 这个统计只适用于冻结的合成生成器和变换混合，不代表任意晶体的普适错误率。",
            "",
            "## 同一工作负载的运行成本",
            "",
            "| Metric | 固定比较组中位耗时 | 对数 |",
            "|---|---:|---:|",
        ]
    )
    for name, row in result["benchmarks"].items():
        lines.append(f"| {name} | {row['median_ms']:.3f} ms | {row['pair_count']} |")

    lines.extend(
        [
            "",
            "## 裁决和边界",
            "",
            f"P0 裁决：**{verdict['candidate_verdict']}**；下一步：**{verdict['project_gate']}**。",
            "",
        ]
    )
    if verdict.get("claim_boundary"):
        lines.append(verdict["claim_boundary"])
    lines.extend(f"- {reason}" for reason in verdict.get("project_gate_reasons", []))
    lines.extend(
        [
            "",
            "仍未主张：签名完备或 characteristic；任意晶体上的普适保证；standard-Borel、RCD 或 distribution-level projectivity。枚举超过资源上限时必须返回 `UNSUPPORTED`/异常，不能伪造一个距离。",
            "",
        ]
    )
    return "\n".join(lines)


def run(config, run_id):
    start = time.perf_counter()
    fixed = evaluate_fixed(config)
    random_results = evaluate_random(config)
    known_limitations = evaluate_known_limitations(config)
    benchmarks = benchmark_metrics(config)
    elapsed = time.perf_counter() - start
    result = {
        "run_id": run_id,
        "config": config,
        "fixed": fixed,
        "random": random_results,
        "known_limitations": known_limitations,
        "benchmarks": benchmarks,
        "resources": {
            "wall_clock_seconds": elapsed,
            "peak_rss_mib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0,
            "cpu_count_declared": 2,
            "gpu_used": False,
        },
    }
    result["verdict"] = decide(fixed, random_results, known_limitations, config)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--run-id", required=True)
    args = parser.parse_args()
    config = json.loads(args.config.read_text(encoding="utf-8"))
    args.output_dir.mkdir(parents=True, exist_ok=True)
    result = run(config, args.run_id)
    canonical_config = Path(__file__).with_name("config.json").resolve()
    config_path = (
        "experiments/p0_representation/config.json"
        if args.config.resolve() == canonical_config
        else str(args.config.resolve())
    )
    result["provenance"] = {
        "config_path": config_path,
        "config_sha256": sha256_file(args.config),
        "metric_code_sha256": sha256_file(Path(__file__).with_name("p0metrics.py")),
        "runner_sha256": sha256_file(Path(__file__)),
        "python": sys.version,
        "command": (
            "python3 run_p0.py --config config.json "
            "--output-dir <run-output-dir> --run-id " + args.run_id
        ),
        "exit_status": 0,
    }
    (args.output_dir / "metrics.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    (args.output_dir / "P0_REPRESENTATION_REPORT.md").write_text(
        render_report(result), encoding="utf-8"
    )
    print(
        json.dumps(
            {"run_id": args.run_id, **result["verdict"], **result["resources"]},
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    main()
