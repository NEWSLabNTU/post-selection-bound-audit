nvidia-smi -L >/dev/null
S=/home/thsxw/cl464/venv310/lib/python3.10/site-packages
q=$(pgrep -u thsxw -f 'walk_02/service/phase142.py s2026100' | tail -n 1)
grep -o "$S.*\.so[^ ]*" /proc/$q/maps | awk '!s[$0]++' > /dev/shm/wf_maps_$$; wc -l < /dev/shm/wf_maps_$$; tail -n 3 /dev/shm/wf_maps_$$ | sed "s#$S/##"
f=$(ls -S $S/nvidia/*/lib/*.so* | head -14)
timeout 30 fincore -b $f | awk 'NR>1{r+=$1; s+=$3} {print $1,$3,$4} END {print "resident",r,"of",s}' | sed "s#$S/nvidia/##"
timeout 20 fincore -b $S/torch/lib/libtorch_cuda.so $S/torch/lib/libtorch_cpu.so | sed "s#$S/##"