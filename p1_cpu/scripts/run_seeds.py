"""Independent training + sampling replicas within ONE allocated PBS node."""
from __future__ import annotations
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import subprocess
import sys
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tqpc_p1.io import fresh_directory, write_json


def cpu_groups(workers, threads):
    allowed = set(os.sched_getaffinity(0))
    if workers * threads > len(allowed):
        raise ValueError(f"{workers} x {threads} exceeds {len(allowed)} CPUs in scheduler affinity")
    groups = []
    used = set()
    for node in sorted(Path('/sys/devices/system/node').glob('node[0-9]*/cpulist')):
        cpus = set()
        for token in node.read_text().strip().split(','):
            parts = [int(v) for v in token.split('-')]
            cpus.update(range(parts[0], parts[-1] + 1))
        cpus = sorted((cpus & allowed) - used)
        for start in range(0, len(cpus) - threads + 1, threads):
            group = cpus[start:start + threads]
            groups.append(group)
            used.update(group)
            if len(groups) == workers:
                return groups
    remaining = sorted(allowed - used)
    while len(groups) < workers:
        groups.append(remaining[:threads])
        remaining = remaining[threads:]
    return groups


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output', type=Path, required=True)
    p.add_argument('--data', type=Path, required=True)
    p.add_argument('--config', type=Path, required=True)
    p.add_argument('--prefix', required=True)
    p.add_argument('--workers', type=int, default=6)
    p.add_argument('--threads', type=int, default=32)
    args = p.parse_args()
    if args.workers < 1 or args.threads < 1 or Path(args.prefix).name != args.prefix:
        p.error('Invalid worker/thread count or prefix')
    groups = cpu_groups(args.workers, args.threads)
    config = json.loads(args.config.read_text())
    target = fresh_directory(args.output / 'batches' / args.prefix)
    write_json(target / 'allocation.json', {'cpu_groups': groups, 'threads_each': args.threads,
                                           'numa_policy': 'CPU affinity; memory uses default first-touch policy'})

    def worker(index):
        seed = config['seed'] + index * 1000
        name = f'{args.prefix}-seed-{seed}'
        base = [sys.executable, str(ROOT / 'run.py')]
        common = ['--output', str(args.output.resolve()), '--data', str(args.data.resolve()),
                  '--config', str(args.config.resolve()), '--threads', str(args.threads), '--seed', str(seed)]
        environment = os.environ.copy()
        for key in ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'NUMEXPR_NUM_THREADS'):
            environment[key] = str(args.threads)
        # taskset executes before Python starts: no BLAS threads escape their CPU group.
        prefix = ['taskset', '--cpu-list', ','.join(str(c) for c in groups[index])]
        with (target / f'{name}.log').open('w') as log:
            result = subprocess.run(prefix + base + ['train', '--run-id', name + '-train'] + common,
                                     env=environment, stdout=log, stderr=subprocess.STDOUT)
            if result.returncode:
                return {'seed': seed, 'state': 'TRAIN_FAILED', 'exit_code': result.returncode}
            checkpoint = args.output.resolve() / 'runs' / (name + '-train') / f"checkpoint-step-{config['train']['steps']:08d}.pt"
            result = subprocess.run(prefix + base + ['sample', '--run-id', name + '-sample', '--checkpoint', str(checkpoint)] + common,
                                     env=environment, stdout=log, stderr=subprocess.STDOUT)
            return {'seed': seed, 'state': 'COMPLETED' if result.returncode == 0 else 'SAMPLE_FAILED',
                    'exit_code': result.returncode, 'train_run': name + '-train', 'sample_run': name + '-sample'}

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(worker, range(args.workers)))
    write_json(target / 'results.json', results)
    if any(row['state'] != 'COMPLETED' for row in results):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
