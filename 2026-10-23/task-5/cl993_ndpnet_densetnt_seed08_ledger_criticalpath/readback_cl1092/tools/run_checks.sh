# Usage: run_checks.sh <06 record> <07 record> <out folder (exists)>. The unchanged dense07 check_readback.py on each record, then check_final.py.
set -u
PY=/c/Users/12254/AppData/Local/Programs/Python/Python39/python.exe; H=/d/Codex/2026-10-23/task-5/cl993_ndpnet_densetnt_seed08_ledger_criticalpath; D=$H/dense07_concurrency
W6=/d/Codex/2026-10-23/task-5/cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/dense06_terminal_sample/formal_20261006.complete.json
"$PY" -B "$D/tools/check_readback.py" "$1" 20261006 "$W6" > "$3/CHECK_READBACK06_FINAL_01.txt"; echo "06 rc $?"
"$PY" -B "$D/tools/check_readback.py" "$2" 20261007 "$D/records/transfer07/source_transfer07.json" > "$3/CHECK_READBACK07_FINAL_01.txt"; echo "07 rc $?"
"$PY" -B "$H/readback_cl1092/tools/check_final.py" real "$3/CHECK_FINAL_01.txt" "$1" "$3/CHECK_READBACK06_FINAL_01.txt" "$2" "$3/CHECK_READBACK07_FINAL_01.txt"; echo "final rc $?"
