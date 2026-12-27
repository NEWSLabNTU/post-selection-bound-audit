for a in "$@"; do case $a in diag_full_*) shift 2; exec "/c/Users/12254/AppData/Local/Programs/Python/Python39/python.exe" -B -u "D:/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/supp01/tools/toy_cause.py" "D:/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/supp01/scratch/toy2" diag residual "$@";; esac; done
exec "/c/Users/12254/AppData/Local/Programs/Python/Python39/python.exe" "$@"
