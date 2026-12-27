# usage: bash look.sh RECORD_SUFFIX     (one read-only look at 118; record name must be new)
cd /d/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212
timeout 70 "/c/Users/12254/AppData/Local/Programs/Python/Python39/python.exe" -B tools/run118.py "D:/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/score_gates/remote/${2:-look_c.sh}" "score_gates_lookc_$1.txt" --timeout 60 2>&1 | grep -v "PC_\|SCRIPT\|^--- " | cut -c1-3000
