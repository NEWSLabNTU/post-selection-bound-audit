D=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135
for i in $(seq 1 54); do [ -e $D/CHAIN_DONE ] && break; sleep 10; done
date -Iseconds; nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader
cut -c1-420 $D/chain.log | tail -60
echo "== pre_b"; tail -14 $D/pre_b.log | cut -c1-900
[ -e $D/reh/formal_launch/stdout.log ] && { echo "== rehearsal"; tail -3 $D/reh/formal_launch/stdout.log | cut -c1-300; }
