# waits for the end of the write-back (both runs), then sends the K7 cause script of seed 08 once; the script itself refuses when memory is short
cd /d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/score_gates
S="D:/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/s08_seed/launch_k7cause08.sh"
[ "$(sha256sum "$S" | tr -d '\\' | cut -c1-64)" = 324b96766f4811a078819bae3a7a8a2383243a814bcc98a08ec8b16bd67d90a3 ] || { echo DIGEST; exit 1; }
for i in $(seq 1 40); do
  o=$("/c/Program Files/Git/bin/bash.exe" look.sh wbk7_$(printf %02d $i) wb_progress.sh 2>&1)
  free=$(echo "$o" | sed -n 's/^1, \([0-9]*\) MiB.*/\1/p' | head -1)
  ended=$(echo "$o" | sed -n '/== r2/,/^set -u/p' | grep -c "^WRITEBACK_END")
  echo "$(date '+%H:%M:%S') look $i free $free r2_ended $ended $(echo "$o" | grep '"windows"' | tail -1)"
  if [ "$ended" -ge 1 ] && [ "${free:-0}" -ge 14336 ]; then
    cd /d/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212
    "/c/Users/12254/AppData/Local/Programs/Python/Python39/python.exe" -B tools/run118.py "$S" "k7cause08_launch_01.txt" --timeout 300 | grep -v "^PC_\|^SCRIPT" | cut -c1-260
    echo SENT; exit 0
  fi
  sleep 120
done
echo GAVE_UP
