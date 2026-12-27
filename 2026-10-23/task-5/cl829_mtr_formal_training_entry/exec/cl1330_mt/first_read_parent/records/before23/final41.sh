# The last run of every test on the programs that are delivered. Usage: final41.sh <stream a|b|c>; made-up data, PC only. Outputs in records/final
S="C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w"; Q="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent"
P="C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe"; O="$Q/records/final"; V="$S/run41/v2"; X="$V/varied_ppp/parts.json"
export PYTHONPATH="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
one() { out="$O/$1.txt"; shift; timeout 400 "$P" -B -s -X utf8 "$@" > "$out" 2>&1; echo "$(basename "$out") exit $? | $(tail -n 1 "$out" | cut -c1-120) | $(date +%H:%M:%S)"; }
run() { for k in "$@"; do one "run41_$k" "$Q/rehearsal/run41.py" "$V" "$k"; done; }
case $1 in
a) one unit20 "$Q/records/unit20.py" "$Q/code" "$S/final/unit"; one whole18 "$Q/records/whole18.py" "$Q/code" "$S/final/whole"
   one ids17 "$Q/records/stand_in17.py" "$Q/code" - - ids
   one gate17_1e-13 "$Q/records/stand_in17.py" "$Q/code" "$X" "$S/final/g13" gate 1e-13 refused; one gate17_1e-8 "$Q/records/stand_in17.py" "$Q/code" "$X" "$S/final/g8" gate 1e-8 accepted
   one split21 "$Q/records/split21.py" "$Q" "$S/final/split"
   mkdir -p "$S/final/store" "$S/final/release"; one test_store "$Q/records/A_store_release/test_store.py" "$S/final/store"; one test_release "$Q/records/A_store_release/test_release.py" "$S/final/release" "$S/tq/parts_wrapped.json"
   one test_ledger "$Q/records/ledger41/check_ledger41.py" "$S/final/ledger"
   for k in stale_state no_product gap; do one "state18_$k" "$Q/records/state18.py" "$Q" "$X" "$V" $k; done;;
b) run plain no_C spent numbers expires judged archive;;
c) run by_itself person review lasting refuse; one run41_gen60_parents "$Q/rehearsal/run41.py" "$S/run41/gen60" parents;;
esac
