# usage: bash wait241b.sh NAME REMOTE_FILE REGEX MAX_LOOKS   one short read-only look every 5 minutes; only the remote answer between the marks counts
cd /d/Codex/2026-10-23/task-5/cl1332_mtr_nuplan_118/exec/site241
cat > remote/wb_$1.sh <<EOF_R
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo W_BEGIN
grep -E "$3" $2 | tail -n 3 | cut -c1-300
echo W_MARK
tail -n 1 $2 | cut -c1-200
echo W_END
EOF_R
for i in $(seq 1 $4); do
  o=$(timeout 90 "/c/Program Files/Git/bin/bash.exe" go241.sh wb_$1.sh 2>/dev/null)
  hit=$(echo "$o" | sed -n '/^W_BEGIN/,/^W_MARK/p' | sed '1d;$d')
  echo "$(date '+%H:%M:%S') look $i hit [$hit] last [$(echo "$o" | sed -n '/^W_MARK/,/^W_END/p' | sed '1d;$d' | cut -c1-200)]"
  [ -n "$hit" ] && { echo FOUND; exit 0; }
  sleep $((290 + RANDOM % 25))
done
echo GAVE_UP
