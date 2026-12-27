# Batch 2 item 4 part B (research 11, 2026-12-26), seventh read-only look, under the coordinator's order of 11:59
# (note c3340fe4..., section 2 and section 5 item 1): the digest each T1 first read bound to its speed input k31_a.jsonl
# (configuration text), the stratum modules each cell's fit imports (digests), the DenseTNT bridge reader lines that
# read the speed, the Wayformer history builder lines that order the roster, and the names in the T1 input folder.
# Code and configuration text, names and digests only.  No record value, truth, label, stream, ledger or journal
# content.  Writes nothing; touches no process.
set -u
echo "STEP host $(hostname) $(date '+%F %T %z')"
N=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
D=/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1
A=/home/thsxw/cl436_womd_reader/formal_dev35_evo20/deploy/dev35/cl298
E=/home/thsxw/WF-O-CL1307-a01.entry
NDEV=$N/code/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298
DDEV=$D/code/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl298
echo "== NDP s5_source_pins.json (configuration text)"
stat -c %s $N/code/s5_source_pins.json
tr ',' '\n' < $N/code/s5_source_pins.json | grep -n -E "k31|features|sha|cl1137" | head -20 | cut -c1-200
echo "== DT bridge/reader.py lines 1-60 and the binding text naming k31_a"
sed -n 1,60p $D/code/bridge/reader.py | cut -c1-200
for J in $D/KIT24.json $D/facts $D/bound; do [ -f "$J" ] && tr ',' '\n' < "$J" | grep -n -E "k31|features" | head -6 | cut -c1-200 | sed "s|^|BIND $J |"; done
echo "== stratum modules: digests (NDP dev, DT dev, AutoBot deploy)"
for f in cl240_core.py cl243_core.py cl259_core.py cl298_core.py; do
  echo "MOD $f $(sha256sum $NDEV/$f 2>/dev/null | cut -c1-64) $(sha256sum $DDEV/$f 2>/dev/null | cut -c1-64) $(sha256sum $A/$f 2>/dev/null | cut -c1-64)"
done
echo "== T1 input folder names"
ls -la /mnt/evo/thsxw/cl1137_reader_real_inputs | head -20 | cut -c1-200
ls /mnt/evo/thsxw/cl1137_reader_real_inputs/inputs | head -20 | tr '\n' ' '; echo
echo "== Wayformer wfledger/history.py lines 40-195 (window build and roster order)"
sed -n 40,195p $E/wfledger/history.py | cut -c1-200
echo "DATE $(date '+%F %T %z')"
