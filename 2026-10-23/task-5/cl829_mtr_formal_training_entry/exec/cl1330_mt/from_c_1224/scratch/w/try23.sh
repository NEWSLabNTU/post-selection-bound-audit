S="C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w"; Q="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent"
P="C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe"; V="$S/run41/v2"
export PYTHONPATH="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
mkdir -p "$S/t23"; A="${A:-$S/next14}"
for k in "$@"; do "$P" -B -s -X utf8 "$Q/records/state23.py" "$A" "$V/varied_ppp/parts.json" "$V" $k > "$S/t23/$k.txt" 2>&1; echo "$k exit $? $(tail -1 "$S/t23/$k.txt" | cut -c1-200) $(date +%H:%M:%S)"; done
