# usage: bash wait241.sh NAME REMOTE_FILE REGEX MAX_LOOKS   one short read-only look every 5 minutes until the line is there
cd /d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/site241
cat > remote/w_$1.sh <<EOF_R
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
grep -E "$3" $2 | tail -n 3 | cut -c1-300
tail -n 1 $2 | cut -c1-200
echo W_END
EOF_R
for i in $(seq 1 $4); do
  o=$(timeout 90 "/c/Program Files/Git/bin/bash.exe" go241.sh w_$1.sh 2>&1)
  echo "$(date '+%H:%M:%S') look $i $(echo "$o" | grep -v "MiB\|ssh_log\|W_END\|^$" | tr '\n' ' ' | cut -c1-500)"
  echo "$o" | sed '$d' | grep -v "^20" | grep -qE "$3" && { echo FOUND; exit 0; }
  sleep 300
done
echo GAVE_UP
