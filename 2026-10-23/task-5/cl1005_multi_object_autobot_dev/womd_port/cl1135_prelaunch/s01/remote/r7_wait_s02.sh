D=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s02
for i in $(seq 1 54); do [ -e $D/CHAIN_DONE ] && break; sleep 10; done
date -Iseconds; cut -c1-500 $D/chain.log | tail -190
