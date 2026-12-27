# Batch 2 item 4 part B (research 11, 2026-12-26), tenth read-only look, under the coordinator's order of 11:59
# (note c3340fe4..., section 2): the import path of the deployed AutoBot fit (womdr/provider.py lines 236-272,
# womdr/seed_main.py lines 36-52, and the configuration keys frozen_dir and code), whether the folders it puts on the
# path hold a stratum module (one-level ls), and the k31 builder lines that define the speed and the roster order
# (history_k31.py lines 40-90, run_k31.py lines 88-100 and 176-250).  Code and configuration text, names and digests
# only.  No record value, truth, label, stream, ledger or journal content.  Writes nothing; touches no process.
set -u
echo "STEP host $(hostname) $(date '+%F %T %z')"
AR=/home/thsxw/cl436_womd_reader/formal_dev35_evo20
A=$AR/deploy/dev35
K=/mnt/evo/thsxw/cl1137_reader_real_inputs/ksrc
echo "== womdr/provider.py lines 236-272"
sed -n 236,272p $A/womdr/provider.py | cut -c1-200
echo "== womdr/seed_main.py lines 36-52"
sed -n 36,52p $A/womdr/seed_main.py | cut -c1-200
echo "== config keys naming code folders"
tr ',' '\n' < $AR/bindings/config.json | grep -n -E "frozen_dir|\"code|code_dir|dev35" | head -12 | cut -c1-220
for d in $(tr ',' '\n' < $AR/bindings/config.json | grep -E "frozen_dir" | grep -o '"/[^"]*"' | tr -d '"'); do
  echo "DIR $d: $(ls $d 2>/dev/null | grep -E '^cl24[0-9]_core\.py$|^cl259_core\.py$|^features\.py$|^cl162$' | tr '\n' ' ')"
done
echo "== ksrc/history_k31.py lines 40-90"
sed -n 40,90p $K/history_k31.py | cut -c1-200
echo "== ksrc/run_k31.py lines 88-100 and 176-250"
sed -n 88,100p $K/run_k31.py | cut -c1-200
sed -n 176,250p $K/run_k31.py | cut -c1-200
echo "DATE $(date '+%F %T %z')"
