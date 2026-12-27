# Batch 2 item 4 part B (research 11, 2026-12-26), fifth read-only look, under the coordinator's order of 11:59 (note
# c3340fe4..., section 2, question 1 conditions 1-2 and question 2 conditions 1-3): for each cell, the input the
# deployed first-read fit takes its speed from, the digest the first read bound to it, and the first-read items that
# depend on the speed.  Prints code and configuration text (capped), file names, sizes and digests, JSON key names.
# No record value, truth, label, stream, ledger or journal content.  Writes nothing; touches no process.
set -u
echo "STEP host $(hostname) $(date '+%F %T %z')"
N=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
D=/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1
NC=$N/code/tree/cl436_womd_reader_implementation/k31_cl1027
DC=$D/code/cl436_womd_reader_implementation/k31_cl1027
A=/home/thsxw/cl436_womd_reader/formal_dev35_evo20
W=/home/thsxw/WF-MAIN-CL1313-a01
echo "== T1 roots, top level names"
ls $N | head -30 | tr '\n' ' '; echo
ls $D | head -30 | tr '\n' ' '; echo
echo "== T1 code digests: path NDP DT"
for f in cl1257_main/main.py cl1257_main/r9_input.py cl1084_g/candidate/reader_r2.py cl1084_g/candidate/ledger.py; do
  echo "PY $f $(sha256sum $NC/$f 2>/dev/null | cut -c1-64) $(sha256sum $DC/$f 2>/dev/null | cut -c1-64)"
done
echo "== T1 configuration text naming k31_a (path strings and the nearest digest field)"
for R in $N $D; do
  for J in $(ls $R/*.json $R/launch/*.json $R/code/*.json 2>/dev/null | head -12); do
    grep -o -E '"[^"]{0,40}"\s*:\s*"[^"]*k31_a[^"]*"|k31_a[^"]{0,120}' "$J" 2>/dev/null | head -4 | sed "s|^|CFG $J |" | cut -c1-260
  done
done
grep -n -E "k31_a|sha256|digest" $NC/cl1257_main/r9_input.py 2>/dev/null | head -12 | cut -c1-200
echo "== T1 main.py speed and profile lines (NDP tree)"
grep -n -E "speed|def profiles|speed_tier|cells=|top1" $NC/cl1257_main/main.py | head -24 | cut -c1-200
grep -n -E "def speed_tier|SPEED_CUTS *=" $NC/cl1084_g/candidate/*.py $NC/../*.py 2>/dev/null | head -6 | cut -c1-200
echo "== T1 cl243_core / cl240_core used by reader_r2 (where they resolve from)"
grep -n -E "^import|^from|sys.path|def dependencies" $NC/cl1084_g/candidate/reader_r2.py | head -20 | cut -c1-200
echo "== AutoBot deployed code: ALL_NAMES, history table, speed column"
grep -rn -E "^ALL_NAMES *=|ALL_NAMES\[" $A/deploy/dev35 --include=*.py 2>/dev/null | head -10 | cut -c1-220
grep -n -E "ALL_NAMES|common *=|hist *=|womd_table|import" $A/deploy/dev35/womdr/arms.py | head -24 | cut -c1-220
echo "== AutoBot config: the history entry and digests next to it"
grep -o -E '"history"[^}]{0,400}' $A/bindings/config.json | head -3 | cut -c1-500
grep -o -E '"[^"]*FEATURES_WOMD_HISTORY[^"]*"[^,}]{0,10}[,}][^,}]{0,160}' $A/bindings/config.json | head -4 | cut -c1-300
F=/mnt/evo/thsxw/womd_eval/formal_v1/cl279_port/FEATURES_WOMD_HISTORY.csv
echo "FILE $(stat -c '%s %y' $F) $(sha256sum $F | cut -c1-64)"
head -1 $F | cut -c1-400
echo "== AutoBot first-read record folders (names only) and JSON keys naming speed tiers or layers"
ls $A/run-root/seed/20261006 2>/dev/null | head -30 | tr '\n' ' '; echo
for J in $(ls $A/run-root/seed/20261006/*.json 2>/dev/null | head -20); do
  echo "KEYS $J $(grep -o -E '"[^"]*(P3|P10|tier|fast|layer|strat|v0)[^"]*" *:' "$J" | sort -u | head -12 | tr '\n' ' ' | cut -c1-400)"
done
echo "== Wayformer first read: run folder names and the configuration that names code and inputs"
ls $W | head -20 | tr '\n' ' '; echo
ls $W/WF-MAIN-CL1313-06-a01 | head -30 | tr '\n' ' '; echo
for J in $(ls $W/WF-MAIN-CL1313-06-a01/*.json $W/*.json 2>/dev/null | head -12); do
  echo "JSON $J $(stat -c %s $J) keys: $(grep -o -E '"[A-Za-z_]+" *:' "$J" | sort -u | head -30 | tr '\n' ' ' | cut -c1-300)"
  grep -o -E '"[^"]*(code_root|entry|action_cache|cache|history|inputs|APP|app)[^"]*" *: *"[^"]*"' "$J" | head -6 | cut -c1-260
done
E=/home/thsxw/WF-O-CL1307-a01.entry
echo "== Wayformer app tree (top level) and the source module lines naming the history input"
ls $E 2>/dev/null | head -30 | tr '\n' ' '; echo
grep -rn -E "action_cache|CACHE *=|CI *=|def order_sources|obj_trajs|\.h5|\.npz|\.jsonl|\.pkl" $E/wayformer/sources.py $E/wfledger/history.py 2>/dev/null | head -30 | cut -c1-220
grep -n -E "^RUN|^APP" $E/receipts.py 2>/dev/null | head -4 | cut -c1-200
C=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/action_cache
echo "== Wayformer action cache: names and sizes only (top level)"
ls -la $C 2>/dev/null | head -20 | cut -c1-200
echo "DATE $(date '+%F %T %z')"
