# Batch 2 item 4 part B (research 11, 2026-12-26), eighth read-only look, under the coordinator's order of 11:59
# (note c3340fe4..., section 2): the import path the deployed AutoBot fit sets before it imports its stratum modules
# and features (arms.py lines 95-140), the imports of the deployed features.py, digests of the AutoBot deployed
# modules cited in batch 2 (cl245_core, cl253_core) and of the other stratum modules, the deployed NDPNet pin file
# digest, the column names of the AutoBot PROFILE_AGGREGATES.csv (first line only), and the names in the T1 input
# subfolders records, ksrc, msrc (one level).  Code text, names and digests only.  No record value, truth, label,
# stream, ledger or journal content.  Writes nothing; touches no process.
set -u
echo "STEP host $(hostname) $(date '+%F %T %z')"
N=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
AR=/home/thsxw/cl436_womd_reader/formal_dev35_evo20
A=$AR/deploy/dev35
echo "== AutoBot deployed arms.py lines 88-140"
sed -n 88,140p $A/womdr/arms.py | cut -c1-200
echo "== AutoBot deployed features.py imports"
grep -n -E "^import|^from|^ *import |^ *from .* import" $A/cl298/features.py | head -20 | cut -c1-200
echo "== AutoBot deployed folder names (one level)"
ls $A | tr '\n' ' '; echo
ls $A/frozen 2>/dev/null | tr '\n' ' '; echo
ls $A/*.py 2>/dev/null | tr '\n' ' '; echo
echo "== AutoBot deployed module digests"
for f in cl240_core.py cl243_core.py cl245_core.py cl247_core.py cl248_core.py cl253_core.py cl259_core.py cl298_core.py features.py; do
  echo "MOD $f $(sha256sum $A/cl298/$f 2>/dev/null | cut -c1-64) frozen:$(sha256sum $A/frozen/$f 2>/dev/null | cut -c1-64)"
done
echo "== AutoBot deployed cl298_core lines 165-169 and 216-220"
sed -n 165,169p $A/cl298/cl298_core.py | cut -c1-200
sed -n 216,220p $A/cl298/cl298_core.py | cut -c1-200
echo "== NDP deployed s5_source_pins.json digest"
sha256sum $N/code/s5_source_pins.json | cut -c1-64
echo "== AutoBot PROFILE_AGGREGATES.csv first line (column names)"
head -1 $AR/run-root/seed/20261006/PROFILE_AGGREGATES.csv | cut -c1-600
echo "== T1 input subfolder names (one level)"
for d in records ksrc msrc; do echo "DIR $d: $(ls /mnt/evo/thsxw/cl1137_reader_real_inputs/$d 2>/dev/null | head -30 | tr '\n' ' ')"; done
echo "DATE $(date '+%F %T %z')"
