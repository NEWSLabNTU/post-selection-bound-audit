date -Ins; cat /proc/loadavg
S=/home/thsxw/cl131/cl308_womd_noise_w1/work/status; tail -4 $S/stages.log; ls $S | tr '\n' ' '; echo
tail -n 1 $S/monitor.jsonl | cut -c1-400
ls --full-time /home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/runtime/womd-s20261008-v2/checkpoints | tail -2
