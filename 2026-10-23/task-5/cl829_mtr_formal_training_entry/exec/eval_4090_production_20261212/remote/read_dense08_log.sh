nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Is
D=/home/thsxw/ndpnet_densetnt_dense_linux_20261202/formal_20261008_gpu0
stat -c '%y %s %n' $D/formal_20261008.log $D/formal_supervisor.log
tail -c 2600 $D/formal_20261008.log; echo
echo "== supervisor"; cat $D/formal_supervisor.log; echo
echo "== output folder, names and times only"; ls -la --time-style=+%m-%dT%H:%M:%S $D/formal_20261008 | tail -12
ps -o pid,etime,time,stat -p 704281
echo READ_DENSE_DONE
