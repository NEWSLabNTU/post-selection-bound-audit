nvidia-smi -L >/dev/null
S=/home/thsxw/cl464/venv310/lib/python3.10/site-packages
L=/tmp3/thsxw_wf/wf1206_walk_02/service/ex/warm.txt
tmux new-session -d -s walk02_warm "for f in $S/torch/lib/libtorch_cuda.so $S/torch/lib/libtorch_cpu.so $S/torch/lib/libtorch_python.so \$(ls -S $S/nvidia/*/lib/*.so*); do echo \$(date +%T) \$(cat \$f | wc -c) \$(basename \$f) | tee -a $L; done"
sleep 25
q=$(pgrep -u thsxw -f 'walk_02/service/phase142.py s2026100' | tail -n 1)
awk '{print $6}' /proc/$q/maps | grep '\.so' | awk '!s[$0]++' | sed 's#.*/##' | tail -n 5
cat $L