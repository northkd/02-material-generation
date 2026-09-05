"""Build one portable archive of code + output assets; never includes a host venv."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sys
import tarfile
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tqpc_p1.io import digest, write_json


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT.parent / 'output')
    parser.add_argument('--name', default='p1_cpu_hpc_bundle.tar.gz')
    args = parser.parse_args()
    output = args.output.resolve()
    if Path(args.name).name != args.name:
        parser.error('name must be a file name')
    bundle = output / args.name
    if bundle.exists():
        parser.error('Bundle already exists; use a new name to preserve prior deliveries')
    entries = []
    for path in sorted(ROOT.rglob('*')):
        relative = path.relative_to(ROOT)
        if not path.is_file() or any(part.startswith('.') or part == '__pycache__' for part in relative.parts):
            continue
        if path.suffix == '.pyc':
            continue
        entries.append((path, 'p1_cpu/' + relative.as_posix()))
    for directory in ('software', 'data', 'runs', 'batches', 'environment', 'p1_setup'):
        for path in sorted((output / directory).rglob('*')):
            if path.is_file() and path.name not in ('ARTIFACT_MANIFEST.json', 'bundle_verification.json'):
                entries.append((path, 'output/' + path.relative_to(output).as_posix()))
    manifest = output / 'p1_setup/ARTIFACT_MANIFEST.json'
    write_json(manifest, {'format': 'tqpc-offline-bundle-v1', 'artifact_count': len(entries),
        'files': [{'path': name, 'bytes': path.stat().st_size, 'sha256': digest(path)} for path, name in entries],
        'note': 'Manifest itself excluded from its own list. Local .venv/.runtime and operations logs excluded.'})
    entries.append((manifest, 'output/p1_setup/ARTIFACT_MANIFEST.json'))
    with tarfile.open(bundle, 'w:gz', compresslevel=3) as archive:
        for path, name in entries:
            archive.add(path, arcname=name, recursive=False)
    checksum = digest(bundle)
    bundle.with_name(bundle.name + '.sha256').write_text(f'{checksum}  {bundle.name}\n')
    print(json.dumps({'bundle': str(bundle), 'bytes': bundle.stat().st_size, 'sha256': checksum,
                      'files': len(entries)}, indent=2))


if __name__ == '__main__':
    main()
