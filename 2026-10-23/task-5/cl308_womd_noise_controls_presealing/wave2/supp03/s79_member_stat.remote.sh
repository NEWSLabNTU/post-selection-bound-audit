nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# CL308 wave-2 supplement 03 item 2: what the member is.  stat and ls -l only (no -L: a link would show as a link).
W=/home/thsxw/cl131/cl308_womd_noise_w1/work
date -Ins
stat "$W/gates/ACCEPT_20261006.json" "$W/gates_wave1/ACCEPT_20261006.json"
echo "stat rc $?"
ls -l --full-time "$W/gates/ACCEPT_20261006.json" "$W/gates_wave1/ACCEPT_20261006.json"
echo "ls rc $?"
echo "=== end"
