# CL772 step 1 (supplement 02 section 2, read-only, writes nothing): first command nvidia-smi; compute processes per card with
# owners; the formal seed 20261008 ledger header digest; the city mapping file named in section 6 (digest, header, row count,
# column count); this task's relaunch script digest; df. Reads only this task's dir and the files named in section 6.
nvidia-smi
date -Iseconds
echo "==== cards"
nvidia-smi --query-gpu=index,pci.bus_id,utilization.gpu,memory.used,memory.total --format=csv,noheader
echo "==== compute processes (bus, pid, MiB) and owners"
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do ps -o pid=,user=,etime=,args= -p $p | cut -c1-200; done
B=/home/thsxw/cl131
D=$B/cl715_batch_shape
echo "==== formal seed 20261008 ledger header"
sha256sum $B/formal_s20261008/ledger/HEADER.json
grep -o '"batch_size":[0-9]*\|"store":"[a-z0-9]*"\|"checkpoint_sha256":"[0-9a-f]*"' $B/formal_s20261008/ledger/HEADER.json | head -5
echo "==== city mapping (section 6)"
C=$B/cl152_desc/inputs/development_v2_full_recordings.csv
sha256sum $C
head -3 $C | cut -c1-300
echo "rows $(wc -l < $C)  columns in header $(head -1 $C | awk -F, '{print NF}')"
echo "==== this task"
sha256sum $D/b/run_b_resume_s20261008.sh $D/b/s20261008/ledger/HEADER.json $D/b/s20261008/ledger/LEDGER.jsonl
ls $D
df -B1 /home | tail -1
date -Iseconds
echo "=== end"
