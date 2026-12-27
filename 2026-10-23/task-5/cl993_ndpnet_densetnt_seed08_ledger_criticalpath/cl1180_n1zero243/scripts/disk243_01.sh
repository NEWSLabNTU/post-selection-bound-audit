nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# read only: how far the extraction is, what the disk does
echo "NOW $(date -Is)"; p=$(pgrep -f 'extract_s0.py 20261006' | tail -1); cat /proc/$p/io | head -5; sleep 20; cat /proc/$p/io | sed -n 5p; ps -o pid=,stat=,etimes=,time= -p $p
q=$(pgrep -f 'venv/bin/python -B -u code/run.py' | tail -1); sed -n 5p /proc/$q/io; sleep 10; sed -n 5p /proc/$q/io; iostat -dx sda 5 2 2>/dev/null | tail -4; wc -l /mnt/disk1/thsxw/cl1167_ndpnet_repeat243/runs/a_20261007_p1_t1/timing.jsonl
