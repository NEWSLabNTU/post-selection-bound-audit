# Local CPU stand-in rehearsal of the throughput entry, package r2 (C05 synthetic decoder, actual bound NMS); not a speed reading.
# usage: bash tools/rehearse_local_r2.sh TAG RUN_NAME PLAN_NAME PLAN_SHA256 [BUDGET_AGE_S]
# BUDGET_AGE_S given: --budget-origin-unix is set to (now - BUDGET_AGE_S), as a retry inside the same budget would.
set -u
N=$(cd "$(dirname "$0")/.." && pwd)
T=$N/rehearsal_$1/tree
OUT=$N/rehearsal_$1/runs/$2
mkdir -p "$N/rehearsal_$1/runs"
EXTRA=""
if [ $# -ge 5 ]; then
  EXTRA="--budget-origin-unix $(( $(date +%s) - $5 ))"
  echo "BUDGET_ORIGIN $EXTRA"
fi
python -B "$T/label_free_entry/throughput/entry_tp.py" throughput --mode synthetic --seed 20261006 \
  --input "$T/input/INPUT.json" --input-sha256 4a9446508a69fe5510b9c7dbcdf54873028ea064bd806f4cb1eeeb4329d8229e \
  --out "$OUT" --plan "$T/plan/$3" --plan-sha256 "$4" $EXTRA
echo "THROUGHPUT_RC=$?"
cd "$T/label_free_entry/throughput" && python -B readback_tp.py "$OUT"
echo "READBACK_RC=$?"
