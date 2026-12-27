nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# Start the S7 waiter on 118 (12-11): s7_job.sh waits for NDPNet 08's SEED_COMPLETE, then runs on GPU1 (see its header).
# Wait cap 2026-12-12 12:00 +08:00: the 08 ETA was about 20:05 on 12-11 (367,000 -> 371,000 updates from 14:59:47 to
# 15:57:46, 16,904 left); at half that rate it would end near 12-12 00:00; the cap leaves 12 h beyond that.
set -eu
J=/home/thsxw/ndp_hours118_20261211
test -d "$J" && test -f "$J/code/s7_job.sh"
if test -e "$J/job.log"; then echo "REFUSED: $J/job.log exists"; exit 1; fi
if pgrep -u thsxw -f "$J/code/s7_job.sh" > /dev/null; then echo "REFUSED: a waiter already runs"; exit 1; fi
echo "c32344bb2d838b32c0438ffe33cb1f39ad79cac9c2b2889860c663525b0512c7  $J/code/s7_job.sh" | sha256sum -c
CAP=$(date -d '2026-12-12T12:00:00+08:00' +%s)
df -B1 /home /mnt/renegade
setsid nohup bash "$J/code/s7_job.sh" "$J" "$CAP" > "$J/job.log" 2>&1 < /dev/null &
echo "LAUNCHED pid $! at $(date -Is) cap $CAP"
sleep 3
cat "$J/job.log"
ps -o pid,ppid,etime,args -u thsxw | grep -E "s7_job|PID" | grep -v grep
