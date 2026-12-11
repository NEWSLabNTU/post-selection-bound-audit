set -u
# read-only status of the P6 synthetic run after the client-side ssh_log timeout of #6351 (read only, no signal)
date "+NOW %F %T"
nvidia-smi --query-gpu=index,utilization.gpu --format=csv,noheader
D=/home/thsxw/cl1001_delta_wf_lock_01/synthetic_01
ps -u thsxw -o pid,etimes,stat,pcpu,rss,args | grep -E "delta_wf_lock\.py" | grep -v grep || echo "NO_LOCK_PROCESS"
ls -la --time-style=full-iso "$D"
echo "== lock.out"; cat "$D/lock.out" 2>/dev/null || echo "NO_LOCK_OUT"
if [ -e "$D/DELTA_WF_SYNTHETIC.json" ]; then echo "== DELTA_WF_SYNTHETIC.json"; cat "$D/DELTA_WF_SYNTHETIC.json"; echo; sha256sum "$D/DELTA_WF_SYNTHETIC.json"; else echo "NO_SYNTHETIC_JSON"; fi
sha256sum /home/thsxw/cl1001_delta_wf_lock_01/exec/delta_wf_lock.py "$D"/P6_SYNTH_CONFIG_01.json "$D"/P6_SYNTH_REFUSE_CONFIG_01.json
df -B1 --output=avail /home | tail -1
