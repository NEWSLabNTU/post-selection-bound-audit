nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Is
F=/home/thsxw/ndpnet_densetnt_dense_linux_20261202/formal_20261008_gpu0/formal_20261008/1
file $F; wc -lc $F
echo "== first lines"; head -c 600 $F; echo
echo "== last lines"; tail -n 4 $F | cut -c1-400
grep -a -i -c "error\|traceback\|nan\|out of memory" $F
grep -a -n -i "error\|traceback\|out of memory" $F | tail -3 | cut -c1-200
echo READ_DENSE2_DONE
