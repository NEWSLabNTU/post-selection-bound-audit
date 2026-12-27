nvidia-smi --query-gpu=index,uuid,name,memory.used,memory.total --format=csv,noheader
# read only, all paths inside the task roots of CL829 MTR nuPlan on 142: memory peak row of the seed-06 run, replica times, size of the training inputs
R=/tmp3/thsxw_mtr_formal
A=$R/runs/cl829-mtr-nuplan-s20261006-a0002
N=/home/thsxw/labdrive_home/mtr_formal/nuplan/20261006
date -Is
uname -m
echo "== events of the seed-06 run"
for f in $A/runs/*/run_events.jsonl; do ls -l $f; grep -h 'gpu_memory_peak\|gpu_bus_checked' $f | cut -c1-600; done
echo "== process environment lines about the allocator"
for f in $A/runs/*/run_events.jsonl; do grep -h -o 'PYTORCH_CUDA_ALLOC_CONF[^,}]*' $f | sort | uniq -c | head -n 5; done
echo "== replica times: epoch, bytes, checkpoint mtime, replica mtime"
for e in 001 002 010 020 030 038 039 040; do
  for c in $A/checkpoints/epoch=$e-*.ckpt; do
    b=$(basename $c)
    echo "EPOCH $e $(stat -c '%s %Y' $c) $(stat -c '%s %Y' $N/$b.replica)"
  done
done
echo "== training inputs"
I=$R/nuplan_142_inputs
ls $I | wc -l
du -sLb $I
find -L $I -type f | wc -l
ls -lL $I/train-s02-batch-0001
readlink -f $I/train-s02-batch-0001/* | head -n 3
echo "== this seed's other inputs"
ls -l $R/frozen/nuplan $R/artifacts $R/nuplan_short_20261202_a/bindings
df -B1G --output=avail,target /tmp3 /home/thsxw/labdrive_home
date -Is
echo READ_142_DONE
