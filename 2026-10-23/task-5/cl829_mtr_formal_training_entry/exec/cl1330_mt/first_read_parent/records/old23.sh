# The new cases on the version before the repair (records/before23 over code/ and rehearsal/): they must fail there. Usage: old23.sh <case>...
S="C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w"; Q="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent"
P="C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe"; V="$S/run41/v2"
export PYTHONPATH="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
O="$S/old23"; [ -d "$O" ] || { mkdir "$O"; cp -r "$Q/code" "$Q/rehearsal" "$O/"; cp -r "$Q/records/before23/code" "$Q/records/before23/rehearsal" "$O/"; }
for k in "$@"; do "$P" -B -s -X utf8 "$Q/records/state23.py" "$O" "$V/varied_ppp/parts.json" "$V" $k > "$Q/records/old23_$k.txt" 2>&1; rc=$?; echo "$k exit $rc | $(grep -c '^FAIL' "$Q/records/old23_$k.txt") checks fail | $(tail -1 "$Q/records/old23_$k.txt" | cut -c1-120)"; done
