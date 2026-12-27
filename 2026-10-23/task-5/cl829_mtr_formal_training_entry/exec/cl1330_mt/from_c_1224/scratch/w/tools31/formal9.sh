# digests first, then the run, then the digests once more
cd D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields || exit 9
P=C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
W=C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w
[ -e records/PLAN_DIGEST_r9.txt ] && { echo "digests of r9 already recorded"; exit 8; }
[ -e records/r9 ] && { echo "r9 already run"; exit 7; }
{ date '+%Y-%m-%d %H:%M:%S'; sha256sum ACCEPTANCE_PLAN_r9.md staged_r9.py mtr_sink39.py projection39.py profile39.py endpoint39.py check_extra39.py check_records39.py KEYS33.txt SHAPES39.txt TABLE_NAMES31.txt check_statistics31.py fields31.py make_shapes39.py made30.py made31.py made35.py made38.py run_endpoint39.py run_finish39.py run_joint39.py run_missing39.py run_records39.py run_refuse39.py run_seed39.py check_code39.py drive39.py; } > records/PLAN_DIGEST_r9.txt
wc -l records/PLAN_DIGEST_r9.txt
WORKERS=6 $P -B -X utf8 drive39.py $W/ff9 $W/ff8 > $W/ff9.txt 2>&1 </dev/null
grep "^!!" $W/ff9.txt; grep -c "exit" $W/ff9.txt; head -n 1 $W/ff9.txt; tail -n 1 $W/ff9.txt
tail -n +2 records/PLAN_DIGEST_r9.txt | sha256sum -c --quiet && echo "all digests as before the run"
