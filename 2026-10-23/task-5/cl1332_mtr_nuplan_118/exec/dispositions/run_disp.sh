cd /d/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212
"/c/Users/12254/AppData/Local/Programs/Python/Python39/python.exe" -B tools/run118.py "D:/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/score_gates/remote/START_DISPOSITIONS_r1.sh" "score_gates_dispositions_01.txt" --timeout 110 2>&1 | grep -v "PC_\|SCRIPT\|^--- \|^HEX" | cut -c1-600
