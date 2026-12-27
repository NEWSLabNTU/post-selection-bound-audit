nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
R=/tmp3/thsxw_mtr_formal
J=$R/control/cl829-mtr-nuplan-s20261008/runner-cl829-mtr-nuplan-s20261008-a0001
date -Is
P=$(/usr/bin/python3 -I -S -c "import json,sys; d=json.load(open(sys.argv[1])); print(d.get('pid') or d.get('training_pid') or '')" $J/training.json); echo "training pid $P"; cat $J/training.json; echo; cat $J/stderr.log; echo
ps -o pid,ppid,stat,etime,time,pcpu,rss,wchan:30,cmd -p $P | cut -c1-200
ps --ppid $P -o pid,stat,etime,time,pcpu,cmd | cut -c1-160
for k in 1 2; do date +%T.%N; cat /proc/$P/io | tr '\n' ' '; echo; ls -l /proc/$P/fd | grep -E "h5|tmp3|labdrive" | tail -5; sleep 8; done
echo "== seed 06: launch to first step"
for a in a0001 a0002; do O=$R/runs/cl829-mtr-nuplan-s20261006-$a; K=$(ls -d $R/control/*s20261006*/runner-*-$a $R/*/runner-cl829-mtr-nuplan-s20261006-$a 2>/dev/null | sort -u); echo "-- $a"; for k in $K; do ls -l --time-style=full-iso $k/training.json; done; stat -c '%w %y %n' $O; for s in $O/runs/*; do stat -c '%w %y %n' $s; ls -l --time-style=full-iso $s | grep -E "step_log|timing|manifest|parameter_names" | cut -c1-160; head -n 1 $s/step_log_rank0.jsonl | cut -c1-300; done; done
date -Is
