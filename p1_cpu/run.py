#!/usr/bin/env python3
"""Explicit CPU commands. All generated artifacts live under --output."""
from __future__ import annotations
import argparse
import contextlib
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys
import time
import traceback
sys.dont_write_bytecode = True

from tqpc_p1.io import DEFAULT_OUTPUT, ROOT, fresh_directory, write_json


class Tee:
    def __init__(self, terminal, file):
        self.terminal, self.file = terminal, file

    def write(self, value):
        self.terminal.write(value)
        self.file.write(value)
        self.file.flush()

    def flush(self):
        self.terminal.flush()
        self.file.flush()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("command", choices=["doctor", "fixture", "prepare", "smoke", "train", "sample"])
    p.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    p.add_argument("--config", type=Path)
    p.add_argument("--run-id", default=None)
    p.add_argument("--threads", type=int, default=2)
    p.add_argument("--seed", type=int)
    p.add_argument("--data", type=Path)
    p.add_argument("--raw", type=Path)
    p.add_argument("--name", default="mp20-alkali-v1")
    p.add_argument("--limit-per-split", type=int, default=0)
    p.add_argument("--checkpoint", type=Path)
    p.add_argument("--resume", type=Path)
    args = p.parse_args()
    args.output = args.output.resolve()
    os.environ.setdefault("XDG_CACHE_HOME", str(args.output / "cache"))
    os.environ.setdefault("MPLCONFIGDIR", str(args.output / "cache" / "matplotlib"))
    from tqpc_p1.data import make_fixture, prepare_mp20
    if args.command in {"prepare", "fixture"}:
        if Path(args.name).name != args.name:
            p.error("--name must be a directory name, not a path")
        target = args.output / "data" / args.name
        if args.command == "fixture":
            report = make_fixture(target, args.seed or 4301)
        else:
            report = prepare_mp20(args.raw or args.output / "data" / "mp20_raw", target, args.limit_per_split)
        print(f"Prepared dataset: {target}")
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return
    from tqpc_p1.runner import begin_run, evaluate, finish_run, hardware, train
    info = hardware(args.threads)
    if args.command == "doctor":
        write_json(args.output / "environment" / "preflight.json", info)
        print(json.dumps(info, indent=2))
        return
    if args.command == "sample" and not args.checkpoint:
        p.error("sample requires --checkpoint")
    if args.command in {"train", "sample"} and not args.data:
        p.error("train/sample requires --data")
    cfg_path = args.config or ROOT / "configs" / ("smoke.json" if args.command == "smoke" else "cpu_pilot.json")
    config = json.loads(cfg_path.read_text())
    if config["status"] not in {"SMOKE_ONLY", "PILOT_ONLY"}:
        p.error("This prototype cannot label a run as a confirmatory P1 experiment")
    if args.seed is not None:
        config["seed"] = args.seed
    for key in ("steps", "batch_size", "log_every", "checkpoint_every"):
        if config["train"][key] < 1:
            p.error(f"train.{key} must be positive")
    if config["sample"]["count"] < 2 or config["sample"]["batch_size"] < 1:
        p.error("Need at least two samples and a positive batch size")
    run_id = args.run_id or f"{args.command}-{datetime.now(timezone.utc):%Y%m%dT%H%M%S%fZ}"
    if Path(run_id).name != run_id:
        p.error("run-id must be one directory name")
    target = fresh_directory(args.output / "runs" / run_id)
    started = time.perf_counter()
    manifest = begin_run(target, config, info, sys.argv)
    with (target / "run.log").open("w") as logfile, contextlib.redirect_stdout(Tee(sys.stdout, logfile)), contextlib.redirect_stderr(Tee(sys.stderr, logfile)):
        try:
            if args.command == "smoke":
                config["status"] = "SMOKE_ONLY"
                manifest["evidence_status"] = "SMOKE_ONLY"
                dataset = args.output / "data" / f"fixture-{run_id}"
                make_fixture(dataset, config["seed"] + 30)
                checkpoint = train(target, dataset, config)
                evaluate(target, checkpoint, dataset, config)
            elif args.command == "train":
                train(target, args.data.resolve(), config, args.resume)
            else:
                evaluate(target, args.checkpoint.resolve(), args.data.resolve(), config)
        except Exception as exc:
            traceback.print_exc()
            finish_run(target, manifest, started, error=exc)
            raise
        finish_run(target, manifest, started)
        print(f"Completed {config['status']}: {target}")


if __name__ == "__main__":
    main()
