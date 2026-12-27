# Batch 2 item 4 part B (research 11, 2026-12-26), ninth read-only look, under the coordinator's order of 11:59
# (note c3340fe4..., sections 2 and 5): where the deployed AutoBot fit sets its import path (womdr text), whether
# another folder of the deployed tree holds a stratum module (one-level ls), the distinct names in the cell and stat
# columns of the AutoBot PROFILE_AGGREGATES.csv (name columns only, no value column), and the T1 input builder code
# in ksrc that defines the speed field and orders the roster (code text and digests).  No record value, truth,
# label, stream, ledger or journal content.  Writes nothing; touches no process.
set -u
echo "STEP host $(hostname) $(date '+%F %T %z')"
AR=/home/thsxw/cl436_womd_reader/formal_dev35_evo20
A=$AR/deploy/dev35
K=/mnt/evo/thsxw/cl1137_reader_real_inputs/ksrc
echo "== AutoBot womdr: import path lines"
grep -n -E "sys\.path|DEV *=|ROOT *=" $A/womdr/*.py | head -20 | cut -c1-220
echo "== AutoBot deployed: stratum modules in other folders (one level each)"
for d in cl131 cl308ref frozen governing receipts_real scorer standin womdr; do echo "DIR $d: $(ls $A/$d 2>/dev/null | grep -E '^cl24[0-9]_core\.py$|^cl259_core\.py$|^features\.py$|^cl162$' | tr '\n' ' ')"; done
echo "CL162 $(ls -d $A/cl298/cl162 $A/cl162 2>/dev/null | tr '\n' ' ')"
echo "== AutoBot PROFILE_AGGREGATES.csv distinct names (columns side, predictor, cell, time, stat)"
P=$AR/run-root/seed/20261006/PROFILE_AGGREGATES.csv
echo "ROWS $(wc -l < $P)"
for c in 1 2 3 4 5; do echo "COL$c $(cut -d, -f$c $P | sort -u | head -60 | tr '\n' ' ')"; done
echo "== T1 builder code in ksrc"
for f in features_v1.py history_k31.py policies.py run_k31.py; do echo "SHA $f $(sha256sum $K/$f | cut -c1-64) $(wc -l < $K/$f)"; done
grep -n -E "speed|sorted|sort\(|slot_ids|cand_ids|roster|outside" $K/history_k31.py $K/run_k31.py | head -60 | cut -c1-220
grep -n -E "def |speed" $K/features_v1.py | head -30 | cut -c1-200
echo "DATE $(date '+%F %T %z')"
