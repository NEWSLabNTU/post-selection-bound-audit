set -u
# Read-only on 241, one connection (supplement CL1017-23, last item): waits at most 50 min for the seed-08 a0004 training
# process to exit (f08a0004/s20261008/exit.json, else the serial_exit.json of the driver), then prints both receipts, the
# terminal checkpoint's name and 4 readings of GPU1 from nvidia-smi 5 s apart. No writes, no signals, no labels.
R=/home/thsxw/mtr_formal_241; W=$R/f08a0004; C=$R/runs/cl829-mtr-womd-s20261008-a0004/checkpoints
for i in $(seq 1 300); do [ -s "$W/s20261008/exit.json" ] || [ -s "$W/serial_exit.json" ] && break; sleep 10; done
echo "NOW $(date -Iseconds)"
for k in 1 2 3 4; do echo "GPU_READ $(date -Iseconds)"; nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader; nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader; sleep 5; done
for f in s20261008/exit.json serial_exit.json; do echo "FILE $f $(stat -c %y "$W/$f" 2>/dev/null)"; tr '\n' ' ' < "$W/$f" 2>/dev/null | cut -c1-600; echo; done
ls -l --time-style=full-iso "$C" | awk '{print $5,$6,$7,$9}' | tail -n 3
ls -l --time-style=full-iso /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/20261008 2>/dev/null | grep 'epoch=040' | awk '{print $5,$6,$7,$9}'
pgrep -u thsxw -af 'S20261008_NAS|mtr_formal_241' | cut -c1-150 | head -n 5
echo WAIT241_END
