# Read-only preflight for the N0 CPU stand-in on 133: writes nothing, sends no signal, leaves no process.
nvidia-smi
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
echo "DATE $(date -Is)"
uptime
echo "NPROC $(nproc)"
free -g
df -B1 /mnt/p5plus
ps -eo pid,ni,pcpu,pmem,etimes,user,args --sort=-pcpu | head -15
for d in "$W"/n0_*; do echo "N0_DIR $d"; done
ls -la "$W/runtime/dense06_np1264" | head -5
"$W/venv/bin/python" -V
cat "$W/runtime/full_densetnt_20261007/launch.json"
ls -la "$W/runtime/full_densetnt_20261007"
ls "$W/sources" "$W/sources/ndpnet/formal" "$W/sources/densetnt/formal" "$W/entry"
sha256sum "$W/native_v1/windows.jsonl" "$W/entry/shared_actions.py" "$W/entry/registered_pool.py" "$W/sources/ndpnet/formal/womd_data.py" "$W/sources/densetnt/formal/scenario_to_m2i.py"
