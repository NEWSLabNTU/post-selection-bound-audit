# usage: bash go241.sh SCRIPT.sh [timeout]      one logged call to 241; the output also stays in out\<script>_<n>.txt
cd /d/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b
S=/d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/site241
n=1; b=$(basename "$1" .sh); while [ -e "$S/out/${b}_$(printf %02d $n).txt" ]; do n=$((n+1)); done
PYTHONIOENCODING=utf-8 "/c/Users/12254/AppData/Local/Programs/Python/Python39/python.exe" -B ssh_log.py 10.4.42.241 --script "D:/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/site241/remote/$1" --timeout ${2:-100} 2>&1 | tee "$S/out/${b}_$(printf %02d $n).txt"
