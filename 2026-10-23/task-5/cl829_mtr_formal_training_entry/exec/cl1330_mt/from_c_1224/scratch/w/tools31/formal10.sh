# digests first, then the run, then the digests once more
cd D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields || exit 9
P=C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe
W=C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w
[ -e records/PLAN_DIGEST_r10.txt ] && { echo "digests of r10 already recorded"; exit 8; }
[ -e records/r10 ] && { echo "r10 already run"; exit 7; }
{ date '+%Y-%m-%d %H:%M:%S'; sha256sum ACCEPTANCE_PLAN_r10.md staged_r10.py staged_r8.py mtr_sink40.py projection39.py profile39.py endpoint40.py check_extra40.py check_records40.py KEYS33.txt SHAPES40.txt TABLE_NAMES31.txt check_statistics31.py fields31.py make_shapes40.py made30.py made31.py made35.py made38.py made40.py old_journal38.py run_acted40.py run_endpoint40.py run_finish40.py run_joint40.py run_missing40.py run_records40.py run_refuse40.py run_seed40.py check_code40.py drive40.py run_big40.py drive_big40.py; } > records/PLAN_DIGEST_r10.txt
wc -l records/PLAN_DIGEST_r10.txt
WORKERS=6 $P -B -X utf8 drive40.py $W/ff10 $W/ff8 > $W/ff10.txt 2>&1 </dev/null
grep "^!!" $W/ff10.txt; grep -c "exit" $W/ff10.txt; head -n 1 $W/ff10.txt; tail -n 1 $W/ff10.txt
$P -B -X utf8 drive_big40.py $W/ff10_big $W/ff10 records/r10 > $W/ff10_big.txt 2>&1 </dev/null; cat $W/ff10_big.txt
tail -n +2 records/PLAN_DIGEST_r10.txt | sha256sum -c --quiet && echo "all digests as before the run"
