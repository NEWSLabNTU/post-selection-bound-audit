# Batch 2 item 4 part B (research 11, 2026-12-26), sixth read-only look, under the coordinator's order of 11:59 (note
# c3340fe4..., section 2): (a) the AutoBot first-read record items that depend on the speed (SEED_AGGREGATES keys
# fast_records and N6_layers_per_exclusion_set: their text, which holds counts only) and the deployed features.py
# COUNTS line; (b) the Wayformer source code that names its history input (code text only; no data file opened).
# No truth, label, stream, ledger or journal content.  Writes nothing; touches no process.
set -u
echo "STEP host $(hostname) $(date '+%F %T %z')"
A=/home/thsxw/cl436_womd_reader/formal_dev35_evo20
E=/home/thsxw/WF-O-CL1307-a01.entry
echo "== AutoBot deployed features.py names"
grep -n -E "^COUNTS|^ALL_NAMES|^S0_NAMES" $A/deploy/dev35/cl298/features.py | cut -c1-200
echo "== AutoBot SEED_AGGREGATES speed items (three seeds)"
for s in 20261006 20261007 20261008; do
  J=$A/run-root/seed/$s/SEED_AGGREGATES.json
  echo "SEEDFILE $s $(sha256sum $J | cut -c1-64)"
  grep -o -E '"fast_records": *[^,}]*' $J | head -2 | cut -c1-200
  grep -o -E '"N6_layers_per_exclusion_set": *\{[^}]*\}' $J | head -1 | cut -c1-900
done
echo "== AutoBot code that writes these two items"
grep -rn -E "fast_records|N6_layers_per_exclusion_set" $A/deploy/dev35 --include=*.py 2>/dev/null | head -8 | cut -c1-220
echo "== Wayformer sources.py lines 1-80"
sed -n 1,80p $E/wayformer/sources.py | cut -c1-200
echo "== Wayformer wfledger/history.py lines 1-40 and 195-260"
sed -n 1,40p $E/wfledger/history.py | cut -c1-200
sed -n 195,260p $E/wfledger/history.py | cut -c1-200
echo "DATE $(date '+%F %T %z')"
