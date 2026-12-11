# CL715 s30 (read-only, writes nothing): final listing of everything this task has left on 241 (only this task's dir) for the final
# report, and the check that no process of this task is left on GPU0 (or anywhere under user thsxw running this task's tools).
date -Iseconds
D=/home/thsxw/cl131/cl715_batch_shape
du -sb $D
echo "files $(find $D -type f | wc -l)  dirs $(find $D -type d | wc -l)"
echo "==== directory totals to depth 3 (bytes, files)"
find $D -mindepth 1 -maxdepth 3 -type d | sort | while read d; do
  echo "$(du -sb "$d" | cut -f1) $(find "$d" -type f | wc -l) $d"
done
echo "==== top-level files and files directly under b/"
find $D -maxdepth 2 -type f -printf '%s %p\n' | sort -k2
echo "==== GPU compute processes and owners"
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do ps -o pid=,user=,etime=,args= -p $p | cut -c1-160; done
echo "==== this task's processes (cl715 / cl131.ledger under thsxw)"
ps -u thsxw -o pid=,etime=,args= | awk '/cl715_batch_shape|cl131[.]ledger|cl715_/ && !/awk/' | cut -c1-200
date -Iseconds
echo "=== end"
