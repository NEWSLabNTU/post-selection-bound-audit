# usage: bash finish.sh a|b FINAL_RECORD_NAME [REPORT_NAME]     a: M3, M4, scan, print the FULL lines (then write CONCLUSION.txt by hand)   b: build the report in exec\ and pass the gate
T5=D:/Codex/2026-10-23/task-5; X=$T5/cl1332_mtr_nuplan_118/exec; PY=/c/Users/12254/AppData/Local/Programs/Python/Python39/python.exe
REC=$T5/cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/$2
cd $X/records/report_draft || exit 2
if [ "$1" = a ]; then
  test -e $X/records/CHECK_M3_s07.txt && exit 3
  $PY -B $X/kit/check_m.py M3 "$REC" > $X/records/CHECK_M3_s07.txt; echo "M3 rc $?"; cat $X/records/CHECK_M3_s07.txt | cut -c1-400
  bash run_m4.sh "$REC" $X/records/CHECK_M4_s07.txt; tail -n 1 $X/records/CHECK_M4_s07.txt; grep -v '^PASS' $X/records/CHECK_M4_s07.txt | cut -c1-300
  $PY -B $T5/cl637_reviewer_tools_v4/scan_session.py --transcript C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/a7571022-eef8-4bab-a0af-38d593648607.jsonl --start-marker DISPATCH_MTR_NUPLAN_118_20261222.md --out $X/records/SCAN_s07.txt | tail -n 1
  grep '^FULL \|^NAMED_VALUES\|FULL_EXIT\|^READBACK\|CHAIN\| end prod' "$REC" | cut -c1-2300
else
  export PYTHONIOENCODING=utf-8 PYTHONUTF8=1
  $PY -B build_report.py "$REC" $X/records/CHECK_M3_s07.txt $X/records/CHECK_M4_s07.txt $X/records/SCAN_s07.txt SCAN_TEXT.txt CONCLUSION.txt "$X/$3" || exit 4
  $PY -B $T5/cl958_reviewer_tools_v6/r3/gate_all.py "$X/$3" --t5 $T5 --expect-sha "$(sha256sum "$X/$3" | cut -c1-64)" > "$X/records/GATE_${3%.md}_$(date +%H%M%S).txt" 2>&1; echo "gate rc $?"
  grep -v '| MATCH$\|NOCODE' "$(ls -t $X/records/GATE_*.txt | head -1)" | cut -c1-300 | tail -30
fi
