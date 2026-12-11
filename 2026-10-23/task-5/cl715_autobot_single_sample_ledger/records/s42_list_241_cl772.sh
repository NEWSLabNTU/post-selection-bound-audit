# CL772 s42 (read-only, writes nothing): what CL772 added in this task's dir on 241 (sizes and file counts), the task dir total,
# and whether any process of this task is left (GPU0 and anywhere under thsxw). Lists only this task's dir.
date -Iseconds
D=/home/thsxw/cl131/cl715_batch_shape
du -sb $D
echo "files $(find $D -type f | wc -l)  dirs $(find $D -type d | wc -l)"
for p in $D/code_s02 $D/code_s02.tar $D/out_s02 $D/r_list $D/b/rebuild_s02_a1 $D/b/rebuild_s02_a1/ledger $D/b/rebuild_s02_a1/out $D/m_days; do
  echo "$(du -sb $p | cut -f1) $(find $p -type f | wc -l) $p"
done
find $D/code_s02 $D/out_s02 $D/r_list $D/m_days $D/b/rebuild_s02_a1 -maxdepth 1 -type f -printf '%s %p\n' | sort -k2
echo "==== GPU compute processes and owners"
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do ps -o pid=,user=,etime=,args= -p $p | cut -c1-140; done
echo "==== this task's processes"
ps -u thsxw -o pid=,etime=,args= | awk '/cl715_batch_shape|cl715_s02|rebuild_s02/ && !/awk/' | cut -c1-200
date -Iseconds
echo "=== end"
