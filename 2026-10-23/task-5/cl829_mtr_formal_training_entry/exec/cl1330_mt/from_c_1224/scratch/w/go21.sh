S="C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w"; Q="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent"; P="C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe"
export PYTHONPATH="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields"
r() { timeout 420 "$P" -B -s "$S/$1/rehearsal/run41.py" "$S/run41/$2" $3 > "$S/$1/$2_$3.txt" 2>&1; echo "$1 $2 $3 exit $? $(tail -n 1 "$S/$1/$2_$3.txt" | cut -c1-100) $(date +%H:%M:%S)"; }
s() { timeout 420 "$P" -B -s "$Q/records/split21.py" "$S/next12" "$S/next12/split" > "$S/next12/split.txt" 2>&1; echo "split exit $? $(date +%H:%M:%S)"; }
mkdir -p "$S/run41/v3" "$S/run41/v4"; [ -d "$S/run41/v3/varied_ppp" ] || cp -r "$S/run41/v2/varied_ppp" "$S/run41/v2/varied_prp" "$S/run41/v2/varied_rrr" "$S/run41/v3/"
if [ "$1" = a ]; then r next12 v2 person; r next12 v2 no_C; r mut12_late v2 plain; r mut12_leak v2 person; r mut12_files_nodigest v2 person; r mut12_order_any v2 person
else s; r mut12_values v2 plain; r next12 gen60 person; r next12 v2 plain; r next12 v2 judged; r next12 v2 lasting; fi
