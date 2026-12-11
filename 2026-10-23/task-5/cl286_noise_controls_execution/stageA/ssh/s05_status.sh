date -Iseconds; uptime
W=/home/thsxw/cl131/cl286_noise_controls_execution; D=/mnt/evo/thsxw/cl286_noise_controls_execution
cat $W/gates/stage.rc; tail -n 3 $W/logs/ptu.log $W/logs/k.log $W/logs/pseudo.log 2>&1 | cut -c1-200
ls $W/gates; du -sh $D/k_test 2>/dev/null; df -B1 /mnt/evo/thsxw | tail -1
ps -eo pid,ni,pcpu,etime,args | grep cl286_gates | grep -v grep | wc -l
echo === end
