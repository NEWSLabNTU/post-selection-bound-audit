# Local CPU stand-in rehearsal of the throughput entry (C05 synthetic decoder, actual bound NMS); not a speed reading.
# usage: bash tools/rehearse_local.sh RUN_NAME PLAN_NAME PLAN_SHA256
set -u
N=$(cd "$(dirname "$0")/.." && pwd)
T=$N/rehearsal_1/tree
OUT=$N/rehearsal_1/runs/$1
mkdir -p "$N/rehearsal_1/runs"
python -B "$T/label_free_entry/throughput/entry_tp.py" throughput --mode synthetic --seed 20261006 \
  --input "$T/input/INPUT.json" --input-sha256 4a9446508a69fe5510b9c7dbcdf54873028ea064bd806f4cb1eeeb4329d8229e \
  --out "$OUT" --plan "$T/plan/$2" --plan-sha256 "$3"
echo "THROUGHPUT_RC=$?"
cd "$T/label_free_entry/throughput" && python -B readback_tp.py "$OUT"
echo "READBACK_RC=$?"
