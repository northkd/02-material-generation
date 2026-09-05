from __future__ import annotations
from collections import Counter
import csv
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import platform
import resource
import sys
import time

import numpy as np
import torch

from .data import load_dataset
from .io import ROOT, digest, write_json, write_jsonl
from .model import SharedFlow, decode_samples, flow_loss, metadata_from_train, sample_path, tensorize


def hardware(threads):
    available = len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else os.cpu_count()
    if not 1 <= threads <= available:
        raise ValueError(f"threads={threads} exceeds available CPU affinity {available}")
    torch.set_num_threads(threads)
    torch.set_num_interop_threads(1)
    torch.use_deterministic_algorithms(True)
    return {"platform": platform.platform(), "glibc": platform.libc_ver(), "python": sys.version,
            "torch": str(torch.__version__), "cuda_build": torch.version.cuda,
            "affinity_cpus": available, "threads": threads, "hostname": platform.node(),
            "pbs_job_id": os.environ.get("PBS_JOBID"), "precision": "float32"}


def begin_run(path, config, hardware_info, command):
    manifest = {"schema": "tqpc-p1-run-v1", "run_id": path.name,
        "started_utc": datetime.now(timezone.utc).isoformat(), "state": "RUNNING",
        "evidence_status": config["status"], "command": command, "config": config,
        "hardware": hardware_info, "model_identity": "independent_shared_flow_engineering_v1",
        "official_backbone_reproduced": False, "p1b_complete": False, "p2_authorized_by_result": False,
        "code_files": {str(p.relative_to(ROOT)): digest(p) for p in sorted(ROOT.rglob("*.py"))
                       if not any(part.startswith(".") for part in p.relative_to(ROOT).parts)}}
    write_json(path / "manifest.json", manifest)
    return manifest


def finish_run(path, manifest, start, error=None):
    manifest.update({"finished_utc": datetime.now(timezone.utc).isoformat(),
        "state": "FAILED" if error else "COMPLETED", "wall_seconds": time.perf_counter() - start,
        "peak_rss_mib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024})
    if error:
        manifest["error"] = str(error)
    write_json(path / "manifest.json", manifest)


def train(path, data_path, config, resume=None):
    datasets, data_manifest = load_dataset(data_path)
    metadata = metadata_from_train(datasets["train"])
    train_set = tensorize(datasets["train"], metadata)
    # Fixed Z=1..118 vocabulary does not inspect validation/test to choose elements.
    try:
        val_set = tensorize(datasets["val"], metadata)
    except KeyError as exc:
        raise ValueError(f"Validation contains an element absent from training: {exc}") from exc
    torch.manual_seed(config["seed"])
    model = SharedFlow(len(metadata["vocabulary"]), **config["model"])
    optimizer = torch.optim.AdamW(model.parameters(), lr=config["train"]["lr"], weight_decay=1e-4)
    rng = torch.Generator().manual_seed(config["seed"] + 1)
    start_step = 0
    if resume:
        previous = torch.load(resume, map_location="cpu", weights_only=True)
        if previous["data_manifest"] != data_manifest or previous["model_config"] != config["model"]:
            raise ValueError("Resume requires the same dataset and architecture")
        if previous["training_config"] != config["train"] or previous["seed"] != config["seed"]:
            raise ValueError("Resume requires identical training configuration and seed")
        model.load_state_dict(previous["state_dict"])
        optimizer.load_state_dict(previous["optimizer"])
        rng.set_state(previous["rng_state"])
        start_step = previous["step"]
        if start_step >= config["train"]["steps"]:
            raise ValueError("Checkpoint already completed the configured training")
    config_train = config["train"]
    write_json(path / "training_data.json", data_manifest)
    start = time.perf_counter()
    with (path / "training.jsonl").open("w") as log:
        for step in range(start_step + 1, config_train["steps"] + 1):
            indices = torch.randint(len(train_set[0]), (config_train["batch_size"],), generator=rng)
            batch = tuple(t[indices] for t in train_set)
            model.train()
            optimizer.zero_grad(set_to_none=True)
            loss, losses = flow_loss(model, batch, rng)
            if not torch.isfinite(loss):
                raise FloatingPointError(f"Non-finite training loss at step {step}")
            loss.backward()
            norm = torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0, error_if_nonfinite=True)
            optimizer.step()
            if step == 1 or step % config_train["log_every"] == 0 or step == config_train["steps"]:
                model.eval()
                with torch.inference_mode():
                    val_rng = torch.Generator().manual_seed(config["seed"] + 2)
                    val_batch = tuple(t[:min(len(t), 64)] for t in val_set)
                    val_loss, _ = flow_loss(model, val_batch, val_rng)
                row = {"step": step, "train_loss": float(loss.detach()), "val_denoising_loss": float(val_loss),
                       "grad_norm_before_clip": float(norm), "elapsed_seconds": time.perf_counter() - start, **losses}
                log.write(json.dumps(row, allow_nan=False) + "\n")
                log.flush()
                print(f"step {step}/{config_train['steps']} train={row['train_loss']:.4f} val={row['val_denoising_loss']:.4f}", flush=True)
            if step % config_train["checkpoint_every"] == 0 or step == config_train["steps"]:
                payload = {"format": "engineering_shared_flow_v1", "state_dict": model.state_dict(),
                    "optimizer": optimizer.state_dict(), "rng_state": rng.get_state(), "step": step,
                    "metadata": metadata, "model_config": config["model"], "training_config": config_train,
                    "seed": config["seed"], "data_manifest": data_manifest,
                    "training_source": data_manifest["kind"], "official_pretrained": False}
                torch.save(payload, path / f"checkpoint-step-{step:08d}.pt")
    checkpoint = path / f"checkpoint-step-{config_train['steps']:08d}.pt"
    write_json(path / "model.json", {"checkpoint": checkpoint.name, "sha256": digest(checkpoint),
        "parameters": sum(p.numel() for p in model.parameters()), "training_source": data_manifest["kind"],
        "official_pretrained": False, "selection_rule": "last configured step; no test-based selection",
        "heldout_score": "validation denoising loss, not normalized likelihood",
        "metadata": metadata, "resume_parent": str(resume) if resume else None})
    return checkpoint


def draw(model, metadata, count, n_atoms, nfe, batch_size, seed, route):
    started = time.perf_counter()
    chunks = []
    fixed_chunks = []
    # Separate RNGs keep structure noise in A->X independent of the marginal A draw.
    joint_rng = torch.Generator().manual_seed(seed)
    conditional_rng = torch.Generator().manual_seed(seed + 1)
    calls = 0
    for offset in range(0, count, batch_size):
        size = min(batch_size, count - offset)
        marginal = sample_path(model, size, n_atoms, nfe, joint_rng)
        calls += nfe
        if route == "staged":
            fixed = marginal[0].clone()
            sample = sample_path(model, size, n_atoms, nfe, conditional_rng, fixed_atoms=fixed)
            calls += nfe
            if not torch.equal(sample[0], fixed):
                raise AssertionError("Exact atom lock failed")
            fixed_chunks.append(fixed)
        else:
            sample = marginal
        chunks.append(sample)
    joined = tuple(torch.cat([chunk[i] for chunk in chunks]) for i in range(3))
    rows = decode_samples(joined, metadata, route)
    if route == "staged":
        fixed = torch.cat(fixed_chunks)
        for row, condition in zip(rows, fixed):
            row["condition_atomic_numbers"] = [metadata["vocabulary"][int(v)] for v in condition]
    return rows, {"route": route, "samples": count, "nfe_per_sample": nfe * (2 if route == "staged" else 1),
        "joint_stage_nfe": nfe, "conditional_stage_nfe": nfe if route == "staged" else 0,
        "total_batched_forward_calls": calls, "total_sample_forward_evaluations": count * nfe * (2 if route == "staged" else 1),
        "wall_seconds": time.perf_counter() - started, "seed": seed,
        "marginal_A_method": "independent joint sample, discard X" if route == "staged" else None,
        "conditional_X_noise": "fresh independent stream" if route == "staged" else None}


def evaluate(path, checkpoint, data_path, config):
    from .metrics import compare, evaluate_routes, fit_metric
    from pymatgen.core import Lattice, Structure
    payload = torch.load(checkpoint, map_location="cpu", weights_only=True)
    if payload["format"] != "engineering_shared_flow_v1":
        raise ValueError("This runner accepts only its own engineering model; no unofficial MCFlow adapter")
    datasets, data_manifest = load_dataset(data_path)
    if data_manifest != payload["data_manifest"]:
        raise ValueError("Checkpoint and evaluation dataset do not match")
    model = SharedFlow(len(payload["metadata"]["vocabulary"]), **payload["model_config"])
    model.load_state_dict(payload["state_dict"])
    settings = config["sample"]
    # N is fixed initial information, chosen from TRAIN only if omitted.
    n_atoms = settings["n_atoms"] or Counter(len(r["atomic_numbers"]) for r in datasets["train"]).most_common(1)[0][0]
    reference = [r for r in datasets["test"] if len(r["atomic_numbers"]) == n_atoms]
    if len(reference) < settings["count"]:
        raise ValueError(f"Need {settings['count']} distinct held-out rows with N={n_atoms}; have {len(reference)}. Reduce count in a pilot config; never resample truth with replacement.")
    rng = np.random.default_rng(config["seed"] + 3)
    indices = rng.choice(len(reference), settings["count"], replace=False)
    reference = [reference[int(i)] for i in indices]
    write_jsonl(path / "heldout_reference.jsonl", reference)
    training_rows = [r for r in datasets["train"] if len(r["atomic_numbers"]) == n_atoms]
    # Metric fit uses only a fixed-size training subset; no generated/test tuning.
    metric = fit_metric(training_rows[:min(128, len(training_rows))], config["metrics"])
    write_json(path / "metric_calibration.json", metric)
    summary = []
    features_by_nfe = {}
    for nfe in sorted(set(settings["nfe"] + [settings["reference_nfe"]])):
        target = path / f"nfe-{nfe}"
        target.mkdir()
        direct, direct_cost = draw(model, payload["metadata"], settings["count"], n_atoms, nfe,
                                   settings["batch_size"], config["seed"] + nfe * 10 + 100, "direct")
        staged, staged_cost = draw(model, payload["metadata"], settings["count"], n_atoms, nfe,
                                   settings["batch_size"], config["seed"] + nfe * 10 + 200, "staged")
        write_jsonl(target / "direct.jsonl", direct)
        write_jsonl(target / "staged.jsonl", staged)
        cif_errors = []
        for route, rows in (("direct", direct), ("staged", staged)):
            directory = target / "cif" / route
            directory.mkdir(parents=True)
            for index, row in enumerate(rows):
                try:
                    structure = Structure(Lattice(row["lattice"]), row["atomic_numbers"], row["frac_coords"])
                    structure.to(filename=str(directory / f"{index:06d}.cif"), fmt="cif")
                except (ValueError, OverflowError) as exc:
                    cif_errors.append({"route": route, "index": index, "error": str(exc)})
        write_json(target / "cif_export.json", {"errors": cif_errors,
            "raw_samples": "All outputs remain in direct.jsonl/staged.jsonl even if CIF export fails"})
        report, features_by_nfe[nfe] = evaluate_routes(direct, staged, reference, metric, config["metrics"], config["seed"] + nfe)
        report.update({"nfe": nfe, "fixed_initial_N": n_atoms,
            "reference_nfe_candidate": nfe == settings["reference_nfe"],
            "reference_convergence_verified": False,
            "evidence_status": config["status"], "training_source": payload["training_source"],
            "checkpoint_sha256": digest(checkpoint), "cost": {"direct": direct_cost, "staged": staged_cost}})
        write_json(target / "metrics.json", report)
        summary.append(report)
        print(f"NFE {nfe}: {len(direct)} direct + {len(staged)} staged; atom lock {report['staged_exact_lock_rate']:.1%}", flush=True)
    candidate = settings["reference_nfe"]
    convergence = {f"{route}_nfe_{nfe}_vs_{candidate}": compare(
        values[route], features_by_nfe[candidate][route], metric, config["metrics"], config["seed"] + 700 + nfe)
        for nfe, values in features_by_nfe.items() if nfe != candidate for route in ("direct", "staged")}
    write_json(path / "nfe_comparisons.json", {"reference_nfe_candidate": candidate,
        "comparisons": convergence, "convergence_verified": False,
        "interpretation": "Independent samples at different step counts; finite-sample two-sample comparisons do not establish solver convergence or equivalence."})
    write_json(path / "summary.json", {"status": config["status"], "runs": summary,
        "interpretation": "Engineering pipeline only. An NFE sweep is not proof of convergence or harmful pathology."})
    with (path / "metrics_summary.csv").open("w", newline="") as f:
        columns = ["nfe", "comparison", "mmd2_unbiased", "permutation_p_unadjusted", "c2st_balanced_accuracy_cv",
                   "direct_seconds", "staged_seconds", "evidence_status"]
        writer = csv.DictWriter(f, columns)
        writer.writeheader()
        for report in summary:
            for pair, comparison in report["comparisons"].items():
                writer.writerow({"nfe": report["nfe"], "comparison": pair,
                    **{key: comparison[key] for key in columns[2:5]},
                    "direct_seconds": report["cost"]["direct"]["wall_seconds"],
                    "staged_seconds": report["cost"]["staged"]["wall_seconds"], "evidence_status": config["status"]})
    return summary
