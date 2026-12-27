nvidia-smi -L >/dev/null
S=/home/thsxw/cl464/venv310/lib/python3.10/site-packages
q=$(pgrep -u thsxw -f 'walk_02/service/phase142.py s2026100' | tail -n 1)
ps -o pid,stat,etimes,time,rss,wchan:30 -p $q
awk '{print $6}' /proc/$q/maps | grep '\.so' | awk '!s[$0]++' | tail -n 6
awk '{print $6}' /proc/$q/maps | grep "$S" | awk '!s[$0]++' > /tmp3/thsxw_wf/wf1206_walk_02/service/ex/maps.txt; wc -l < /tmp3/thsxw_wf/wf1206_walk_02/service/ex/maps.txt
fincore -b $S/torch/lib/libtorch_cuda.so $S/torch/lib/libtorch_cpu.so $S/torch/lib/libtorch_python.so $(ls -S $S/nvidia/*/lib/*.so* | head -12) | awk '{print $1,$3,$4}' | sed "s#$S/##"
tmux new-session -d -s walk02_warm "for f in $S/torch/lib/libtorch_cuda.so $S/torch/lib/libtorch_cpu.so $S/torch/lib/libtorch_python.so \$(ls -S $S/nvidia/*/lib/*.so*); do cat \$f | tail -c 1 | wc -c; done"
ps -eo user:16,comm,etimes,stat --sort=etimes | awk '$1=="aeon"' | head -5; ps -eo user:16 | sort | uniq -c | sort -rn | head -5
iostat -dx sda 3 2 | grep sda