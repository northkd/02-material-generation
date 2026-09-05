#!/usr/bin/env bash
# Submitted by submit_pbs.sh, which puts PBS stdout/stderr in output/pbs first.
#PBS -N tqpc-p1
#PBS -j oe
set -euo pipefail
: "${TQPC_CODE:?Use scripts/submit_pbs.sh}"
: "${TQPC_OUTPUT:?}"
: "${TQPC_MODE:?}"
: "${TQPC_THREADS:=32}"
export PYTHONDONTWRITEBYTECODE=1 PYTHONNOUSERSITE=1
export OMP_NUM_THREADS="$TQPC_THREADS" MKL_NUM_THREADS="$TQPC_THREADS"
export OPENBLAS_NUM_THREADS="$TQPC_THREADS" NUMEXPR_NUM_THREADS="$TQPC_THREADS"
export PIP_NO_INDEX=1 HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 WANDB_MODE=disabled
cd -- "$TQPC_CODE"
TQPC_PYTHON="$TQPC_CODE/.venv/bin/python"
[[ -x "$TQPC_PYTHON" ]] || { echo 'Run bootstrap_offline.sh at the final HPC path before submission'; exit 2; }
TQPC_RUN="pbs-${PBS_JOBID//[^a-zA-Z0-9._-]/_}-${TQPC_MODE}"
case "$TQPC_MODE" in
  smoke) exec "$TQPC_PYTHON" run.py smoke --output "$TQPC_OUTPUT" --threads "$TQPC_THREADS" --run-id "$TQPC_RUN" ;;
  prepare) exec "$TQPC_PYTHON" run.py prepare --output "$TQPC_OUTPUT" --name "$TQPC_RUN" ;;
  train) exec "$TQPC_PYTHON" run.py train --output "$TQPC_OUTPUT" --threads "$TQPC_THREADS" --run-id "$TQPC_RUN" --data "${TQPC_DATA:?}" --config "$TQPC_CONFIG" ;;
  sample) exec "$TQPC_PYTHON" run.py sample --output "$TQPC_OUTPUT" --threads "$TQPC_THREADS" --run-id "$TQPC_RUN" --data "${TQPC_DATA:?}" --checkpoint "${TQPC_CHECKPOINT:?}" --config "$TQPC_CONFIG" ;;
  seeds) exec "$TQPC_PYTHON" scripts/run_seeds.py --output "$TQPC_OUTPUT" --threads "$TQPC_THREADS" --workers "$TQPC_WORKERS" --data "${TQPC_DATA:?}" --config "$TQPC_CONFIG" --prefix "$TQPC_RUN" ;;
  *) echo "Unknown mode: $TQPC_MODE"; exit 2 ;;
esac
