nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only: every neighbour search of the NDPNet source with its cap
date -Is; M=/home/thsxw/ndpnet_womd_prep_20261202/ndpnet/executor/native/modules
grep -nE -A8 "= radius(_graph)?\($" $M/*.py | cut -c1-200
sed -n 78,84p /home/thsxw/ndpnet_womd_prep_20261202/ndpnet/formal/train_womd.py | cut -c1-400
tail -3 /home/thsxw/cl1148_ctrain/full.log; date -Is
