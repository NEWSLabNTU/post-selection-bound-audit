# usage: bash finish_r2.sh FINAL_RECORD_NAME REPORT_NAME     builds the report with build_report_r2.py (M4 and scan of the second run) and passes the gate
T5=D:/Codex/2026-10-23/task-5; X=$T5/cl1332_mtr_nuplan_118/exec; PY=/c/Users/12254/AppData/Local/Programs/Python/Python39/python.exe
REC=$T5/cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/$1
cd $X/records/report_draft || exit 2
export PYTHONIOENCODING=utf-8 PYTHONUTF8=1
$PY -B build_report_r2.py "$REC" $X/records/CHECK_M3_s07.txt $X/records/CHECK_M4_s07_02.txt $X/records/SCAN_s07_02.txt SCAN_TEXT.txt CONCLUSION.txt "$X/$2" || exit 4
G=$X/records/GATE_${2%.md}_$(date +%H%M%S).txt
$PY -B $T5/cl958_reviewer_tools_v6/r3/gate_all.py "$X/$2" --t5 $T5 --expect-sha "$(sha256sum "$X/$2" | cut -c1-64)" > "$G" 2>&1; echo "gate rc $?"
grep -v '| MATCH$\|NOCODE' "$G" | cut -c1-300 | tail -30
