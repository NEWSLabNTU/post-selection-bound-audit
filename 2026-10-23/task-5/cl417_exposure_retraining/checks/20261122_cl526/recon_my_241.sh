# Step 4 recon before the M_Y byte check is written: which M_Y files exist under this task's own directory on 241.
# Names, types and sizes only: no SHA, no comparison, so the check's expected values can come only from the local pinned bytes.
# Scope: /home/thsxw/cl417_exposure only.  Read-only.
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader || { echo "QUERY_ERROR nvidia-smi"; exit 20; }
export LC_ALL=C
H=/home/thsxw/cl417_exposure
echo "QUERY_START|$(date -Iseconds)|python3=$(python3 --version 2>&1)|bash=$BASH_VERSION"
echo "== top"
ls -1p "$H"
echo "== ctl"
ls -1p "$H/ctl"
for d in "$H"/my "$H"/my_* "$H"/smoke/my*; do
  [ -d "$d" ] || continue
  echo "== tree ${d#$H/}"
  find "$d" -maxdepth 3 -printf '%y|%s|%P\n' | sort -t '|' -k3 | head -n 120
  echo "entries=$(find "$d" -mindepth 1 | wc -l)"
done
echo "== M_Y start scripts under ctl"
find "$H/ctl" -type f -path '*cl417-my-*' -printf '%s|%P\n' | sort -t '|' -k2
echo "== watcher dirs"
for w in watch watch2 watch3; do find "$H/ctl/$w" -maxdepth 1 -printf "$w|%y|%s|%f\n" | sort; done
echo "QUERY_END|$(date -Iseconds)"
