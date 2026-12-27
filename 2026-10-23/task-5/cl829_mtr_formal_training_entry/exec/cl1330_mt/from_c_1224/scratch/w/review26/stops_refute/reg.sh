# regression of the remedy with the package's own tests; two streams
S="C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w"; B="$S/review26/stops_refute"; V="$S/run41/v2"
export PYTHONPATH="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
P="C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe"
for k in "$@"; do case $k in
s:*) c=${k#s:}; timeout 300 "$P" -B -s -X utf8 "$B/pkg_mine/records/state26.py" "$B/pkg_mine" "$V/varied_ppp/parts.json" "$V" "$c" > "$B/reg_s_$c.txt" 2>&1; echo "$k $?" >> "$B/reg_log.txt";;
*) timeout 400 "$P" -B -s -X utf8 "$B/pkg_mine/rehearsal/run41.py" "$V" "$k" > "$B/reg_$k.txt" 2>&1; echo "$k $?" >> "$B/reg_log.txt";;
esac; done; echo "stream done $*" >> "$B/reg_log.txt"
