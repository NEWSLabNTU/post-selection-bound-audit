# usage: watch_rebuild.sh LOOKS     one look every 100 s until REBUILD_END
cd /d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/site241
for i in $(seq 1 "$1"); do
  t=$("/c/Program Files/Git/bin/bash.exe" go241.sh c48_rebuild.sh 2>&1)
  echo "$(date +%T) $(grep 'WINDOWS.jsonl$' <<<"$t" | tail -1) | $(grep -c '^PASS' <<<"$t") pass $(grep -c '^FAIL' <<<"$t") fail"
  if grep -q '^REBUILD_END' <<<"$t"; then echo "$t"; exit 0; fi
  sleep 100
done
echo GAVE_UP
