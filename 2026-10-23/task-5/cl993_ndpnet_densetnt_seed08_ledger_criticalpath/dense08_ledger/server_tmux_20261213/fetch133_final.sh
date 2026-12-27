nvidia-smi --query-gpu=index,name,memory.used,utilization.gpu --format=csv,noheader
# Read-only on 133: how the 08 ledger ended (run folder, follow log, final readback, sizes, disks). Writes nothing.
N=/var/tmp/thsxw_dense08_root_20261211
R=$N/runtime/full_densetnt_20261008
F=$N/follow_tmux_20261213
echo "NOW $(date -Is) HOST $(hostname)"
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
echo "== run folder"; ls -l --time-style=full-iso "$R"
for f in exit_code.txt finished_at.txt; do echo "$f: $(cat "$R/$f" 2>&1)"; done
echo "launch.json: $(tr -d '\n' < "$R/launch.json" | cut -c1-1500)"
echo "== run.log tail"; tail -c 1500 "$R/run.log"; echo
echo "== sqlite"; find "$N" -maxdepth 4 -name 'predictions.sqlite*' -printf '%s %TY-%Tm-%TdT%TH:%TM:%TS %p\n'
echo "== follow log since the hourly reading 009"; grep -nE ' (READING|READ_FAILED|READBACK|LEDGER_EXIT|RUN_LOG_TAIL|TRACEBACK|EXIT) ' "$F/follow133_real.log" | tail -n 6 | cut -c1-1800
echo "== readings"; ls -l --time-style=full-iso "$F/readings"
echo "== sessions"; tmux ls 2>&1
echo "== df"; df -B1 --output=target,size,used,avail / /var/tmp /mnt/p5plus
