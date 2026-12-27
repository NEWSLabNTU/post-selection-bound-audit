set -u
# CL1017-17: read-only look at the trigger install job on 139 (rehearsal verdicts, tmux sessions, trigger log).
X=/var/tmp/thsxw_mtr_womd07_139_noise_20261212
date -Iseconds
cut -c1-260 "$X/trig/install_job.log" | tail -n 40
tmux ls 2>&1 | head -3
[ -e "$X/trig/noise.log" ] && tail -n 5 "$X/trig/noise.log" | cut -c1-260
[ -e "$X/waiter.log" ] && tail -n 4 "$X/waiter.log" | cut -c1-260
ls -d "$X"/locks/* "$X"/noise/HOLD* 2>/dev/null
echo CL1017_17_READ_INSTALL_END
