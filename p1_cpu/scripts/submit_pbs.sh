#!/usr/bin/env bash
set -euo pipefail
TQPC_CODE=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
TQPC_OUTPUT="$(dirname -- "$TQPC_CODE")/output"
TQPC_MODE=smoke
TQPC_THREADS=32
TQPC_WORKERS=6
TQPC_CORES=192
TQPC_QUEUE=compute
TQPC_WALLTIME=01:00:00
TQPC_CONFIG="$TQPC_CODE/configs/cpu_pilot.json"
TQPC_DATA=""
TQPC_CHECKPOINT=""
TQPC_MEMORY=""
TQPC_DRY_RUN=0
while (($#)); do
  case "$1" in
    --mode) TQPC_MODE=$2; shift 2 ;;
    --queue) TQPC_QUEUE=$2; shift 2 ;;
    --threads) TQPC_THREADS=$2; shift 2 ;;
    --workers) TQPC_WORKERS=$2; shift 2 ;;
    --cores) TQPC_CORES=$2; shift 2 ;;
    --walltime) TQPC_WALLTIME=$2; shift 2 ;;
    --mem) TQPC_MEMORY=$2; shift 2 ;;
    --output) TQPC_OUTPUT=$2; shift 2 ;;
    --data) TQPC_DATA=$2; shift 2 ;;
    --checkpoint) TQPC_CHECKPOINT=$2; shift 2 ;;
    --config) TQPC_CONFIG=$2; shift 2 ;;
    --dry-run) TQPC_DRY_RUN=1; shift ;;
    *) echo "Unknown option: $1"; exit 2 ;;
  esac
done
case "$TQPC_MODE" in
  smoke|prepare|train|sample|seeds) ;;
  *) echo "Unknown mode: $TQPC_MODE"; exit 2 ;;
esac
TQPC_CONFIG=$(realpath -e -- "$TQPC_CONFIG")
if [[ "$TQPC_MODE" == train || "$TQPC_MODE" == sample || "$TQPC_MODE" == seeds ]]; then
  [[ -n "$TQPC_DATA" ]] || { echo '--data is required'; exit 2; }
  TQPC_DATA=$(realpath -e -- "$TQPC_DATA")
fi
if [[ "$TQPC_MODE" == sample ]]; then
  [[ -n "$TQPC_CHECKPOINT" ]] || { echo '--checkpoint is required'; exit 2; }
  TQPC_CHECKPOINT=$(realpath -e -- "$TQPC_CHECKPOINT")
fi
for TQPC_NUMBER in "$TQPC_THREADS" "$TQPC_WORKERS" "$TQPC_CORES"; do
  [[ "$TQPC_NUMBER" =~ ^[1-9][0-9]*$ ]] || { echo 'Core/thread/worker counts must be positive integers'; exit 2; }
done
((TQPC_THREADS <= TQPC_CORES)) || { echo 'Threads exceed allocated cores'; exit 2; }
if [[ "$TQPC_MODE" == seeds ]]; then
  ((TQPC_THREADS * TQPC_WORKERS <= TQPC_CORES)) || { echo 'workers x threads exceeds allocated cores'; exit 2; }
fi
mkdir -p -- "$TQPC_OUTPUT/pbs"
TQPC_OUTPUT=$(cd -- "$TQPC_OUTPUT" && pwd)
# qsub -v uses commas as separators. Fail instead of corrupting a path silently.
for TQPC_PATH in "$TQPC_CODE" "$TQPC_OUTPUT" "$TQPC_DATA" "$TQPC_CHECKPOINT" "$TQPC_CONFIG"; do
  [[ "$TQPC_PATH" != *','* && "$TQPC_PATH" != *$'\n'* ]] || { echo 'PBS exported paths cannot contain commas or newlines'; exit 2; }
done
TQPC_QSUB=${TQPC_QSUB:-/opt/pbs/bin/qsub}
TQPC_SELECT="select=1:ncpus=$TQPC_CORES:mpiprocs=1:ompthreads=$TQPC_THREADS"
[[ -z "$TQPC_MEMORY" ]] || TQPC_SELECT="$TQPC_SELECT:mem=$TQPC_MEMORY"
TQPC_LOG="$TQPC_OUTPUT/pbs/submit-$(date -u +%Y%m%dT%H%M%S)-$$.log"
TQPC_ARGS=(-q "$TQPC_QUEUE" -l "$TQPC_SELECT" -l "walltime=$TQPC_WALLTIME" -o "$TQPC_LOG"
  -v "TQPC_CODE=$TQPC_CODE,TQPC_OUTPUT=$TQPC_OUTPUT,TQPC_MODE=$TQPC_MODE,TQPC_THREADS=$TQPC_THREADS,TQPC_WORKERS=$TQPC_WORKERS,TQPC_DATA=$TQPC_DATA,TQPC_CHECKPOINT=$TQPC_CHECKPOINT,TQPC_CONFIG=$TQPC_CONFIG"
  "$TQPC_CODE/scripts/pbs_job.sh")
if ((TQPC_DRY_RUN)); then
  printf '%q ' "$TQPC_QSUB" "${TQPC_ARGS[@]}"
  printf '\n'
else
  "$TQPC_QSUB" "${TQPC_ARGS[@]}" | tee "$TQPC_LOG.jobid"
fi
