#!/usr/bin/env bash
set -euo pipefail
TQPC_CODE=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
TQPC_OUTPUT=${1:-"$(dirname -- "$TQPC_CODE")/output"}
TQPC_OUTPUT=$(cd -- "$TQPC_OUTPUT" && pwd)
TQPC_SOFTWARE="$TQPC_OUTPUT/software"
TQPC_RUNTIME="$TQPC_CODE/.runtime"
TQPC_VENV="$TQPC_CODE/.venv"
export PYTHONDONTWRITEBYTECODE=1
export PIP_NO_INDEX=1
export PIP_DISABLE_PIP_VERSION_CHECK=1
export PIP_NO_CACHE_DIR=1
export PYTHONNOUSERSITE=1
export XDG_CACHE_HOME="$TQPC_OUTPUT/cache"
export MPLCONFIGDIR="$TQPC_OUTPUT/cache/matplotlib"
# Use a relocatable interpreter, then create the venv at its FINAL HPC path.
# Do not copy a venv created on the download machine.
if [[ ! -x "$TQPC_RUNTIME/python/bin/python3" ]]; then
  mkdir -p -- "$TQPC_RUNTIME"
  tar -xzf "$TQPC_SOFTWARE/cpython-3.10.21+20260825-x86_64-unknown-linux-gnu-install_only_stripped.tar.gz" -C "$TQPC_RUNTIME"
fi
"$TQPC_RUNTIME/python/bin/python3" - "$TQPC_SOFTWARE" <<'PY'
import hashlib, json, pathlib, sys
root = pathlib.Path(sys.argv[1])
for entry in json.loads((root / 'manifest.json').read_text())['files']:
    p = root / entry['path']
    h = hashlib.sha256()
    with p.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    if p.stat().st_size != entry['size'] or h.hexdigest() != entry['sha256']:
        raise SystemExit(f'Incomplete or corrupt transfer: {p}')
print('Offline files verified')
PY
if [[ ! -x "$TQPC_VENV/bin/python" ]]; then
  "$TQPC_RUNTIME/python/bin/python3" -m venv "$TQPC_VENV"
fi
TQPC_REQUIREMENTS="$TQPC_CODE/env/requirements.lock.txt"
if [[ ! -f "$TQPC_REQUIREMENTS" ]]; then
  TQPC_REQUIREMENTS="$TQPC_CODE/env/requirements.in"
fi
mkdir -p -- "$TQPC_OUTPUT/environment"
"$TQPC_VENV/bin/python" -m pip install --no-index --find-links "$TQPC_SOFTWARE/wheelhouse" -r "$TQPC_REQUIREMENTS" > "$TQPC_OUTPUT/environment/install.log" 2>&1
"$TQPC_VENV/bin/python" -m pip check
"$TQPC_VENV/bin/python" -m pip freeze > "$TQPC_OUTPUT/environment/installed.txt"
"$TQPC_VENV/bin/python" - <<'PY' | tee "$TQPC_OUTPUT/environment/runtime.txt"
import platform, sys, torch, numpy, scipy, sklearn
from pymatgen.core import Structure
assert sys.version_info[:2] == (3, 10)
assert torch.version.cuda is None, 'Expected CPU-only PyTorch wheel'
print('Python:', sys.version)
print('Platform:', platform.platform(), platform.libc_ver())
print('PyTorch:', torch.__version__, 'CUDA build:', torch.version.cuda)
print('NumPy:', numpy.__version__, 'SciPy:', scipy.__version__, 'scikit-learn:', sklearn.__version__)
PY
printf 'Ready: %s\n' "$TQPC_VENV/bin/python"
