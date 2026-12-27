# The last run of every test on the programs that are delivered. After final41.sh (before24). Usage: final24.sh <stream a|b|c|d|e|f|g|i|j|h>  (h <root of the plain run> after b); made-up data, PC only. Outputs in records/final
S="C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w"; Q="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent"
P="C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe"; O="$Q/records/final"; V="$S/run41/v2"; X="$V/varied_ppp/parts.json"
export PYTHONPATH="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
one() { out="$O/$1.txt"; shift; timeout 400 "$P" -B -s -X utf8 "$@" > "$out" 2>&1; rc=$?; echo "$(basename "$out") exit $rc | $(tail -n 1 "$out" | cut -c1-120) | $(date +%H:%M:%S)"; }
run() { for k in "$@"; do one "run41_$k" "$Q/rehearsal/run41.py" "$V" "$k"; done; }
case $1 in
a) one unit24 "$Q/records/unit24.py" "$Q/code" "$S/final24/unit24"; one whole18 "$Q/records/whole18.py" "$Q/code" "$S/final24/whole"
   one ids17 "$Q/records/stand_in17.py" "$Q/code" - - ids
   one gate17_1e-13 "$Q/records/stand_in17.py" "$Q/code" "$X" "$S/final24/g13" gate 1e-13 refused; one gate17_1e-8 "$Q/records/stand_in17.py" "$Q/code" "$X" "$S/final24/g8" gate 1e-8 accepted
   one split21 "$Q/records/split21.py" "$Q" "$S/final24/split"
   mkdir -p "$S/final24/store" "$S/final24/release"; one test_store "$Q/records/A_store_release/test_store.py" "$S/final24/store"; one test_release "$Q/records/A_store_release/test_release.py" "$S/final24/release" "$S/tq/parts_wrapped.json"
   one test_ledger "$Q/records/ledger41/check_ledger41.py" "$S/final24/ledger"
   for k in stale_state no_product gap; do one "state18_$k" "$Q/records/state18.py" "$Q" "$X" "$V" $k; done;;
b) run plain no_C spent numbers;;
d) run expires judged archive;;
c) run by_itself person review;;
e) run lasting refuse; one run41_gen60_parents "$Q/rehearsal/run41.py" "$S/run41/gen60" parents;;
f) one programs "$Q/rehearsal/programs41.py" "$Q"
   for k in c_pass all_there product sealed; do one "state24_$k" "$Q/records/state24.py" "$Q" "$X" "$V" $k; done;;
i) for k in damaged journal gone; do one "state24_$k" "$Q/records/state24.py" "$Q" "$X" "$V" $k; done;;
j) for k in noroot back noC; do one "state24_$k" "$Q/records/state24.py" "$Q" "$X" "$V" $k; done;;
g) for k in memory spare changed; do one "state24_$k" "$Q/records/state24.py" "$Q" "$X" "$V" $k; done
   one none23 "$Q/records/none23.py" "$S/final24/none"; one run41_no_label_rows "$S/final24/none/rehearsal/run41.py" "$V" plain;;
esac
# the root = the one run41 plain of stream b made
[ "$1" = h ] && one direct41 "$Q/rehearsal/direct41.py" "$V/varied_ppp" "$2" "$S/final24/direct_$$"
true
