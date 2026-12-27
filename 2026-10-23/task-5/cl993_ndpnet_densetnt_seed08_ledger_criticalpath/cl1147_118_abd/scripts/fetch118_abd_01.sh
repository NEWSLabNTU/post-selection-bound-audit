nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1147 on 118, read only: the summary, every result file, the job log.
J=/home/thsxw/cl1147_118_abd
echo "NOW $(date -Is) FREE $(df -B1 --output=avail / | tail -1)"; tmux ls; nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader
ls -l "$J/results" "$J/checks" "$J/runs"; du -sb "$J/runs"
echo "== SUMMARY.txt $(sha256sum < "$J/SUMMARY.txt")"; cat "$J/SUMMARY.txt"
for f in "$J"/results/* "$J"/checks/*; do test -f "$f" || continue; echo "== $f $(stat -c %s "$f") $(sha256sum < "$f" | cut -c1-64)"; head -c 60000 "$f"; echo; done
echo "== job.log $(sha256sum < "$J/job.log" | cut -c1-64)"; cat "$J/job.log"
