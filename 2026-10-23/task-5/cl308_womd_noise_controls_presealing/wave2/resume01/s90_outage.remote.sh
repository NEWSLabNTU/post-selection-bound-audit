nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL539 ruling 4: after a connection outage, what the unattended guards recorded meanwhile.  Read-only; counts and times.
T=/home/thsxw/cl131/cl308_womd_noise_w1; S=$T/work/status; A=$T/ctl/w2_launcher/armed
echo "NOW $(date -Ins)"
echo "BOOT $(cut -d' ' -f1 /proc/uptime)"
echo "GUARD_GZ $(grep '"event": "guard' "$A/CHECKS.jsonl" | gzip -c | base64 -w0)"
grep -F '"stage": "pos_20261008_N1_1"' "$S/monitor.jsonl" | sed -nE 's/.*"reasons": (\[[^]]*\]).*"time": "([^"]+)".*/MONITOR \2 \1/p' | sed -E 's/\[.+\]/reasons-present/'
grep -E " (pos_20261008_[A-Za-z0-9_]+|seal_20261008|accept_20261008) " "$S/stages.log" | sed 's/^/STAGE /'
echo "H5_ALL $(wc -l < "$S/H5GUARD.jsonl") $(grep -v -c '"h5_open_refused": 0, "h5py_file_calls": 0' "$S/H5GUARD.jsonl")"
echo "CHAIN_OUT $(stat -c %s "$S/chain_W2B.out")"
echo "STOPS $(ls "$S" | grep -cE '^STOP|^YIELD')"
if [ -e "$A/CHAIN_ENDED.json" ]; then echo "ENDED present"; else echo "ENDED absent"; fi
echo "=== end"
