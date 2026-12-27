nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148 on 118, read only: the NDPNet data and model entry code, as used by the ledgers.
N=/home/thsxw/ndpnet_womd_prep_20261202; sha256sum $N/ndpnet/formal/womd_data.py $N/ndpnet/formal/train_womd.py
echo "##### womd_data.py"; cat $N/ndpnet/formal/womd_data.py; echo "##### train_womd.py"; cat $N/ndpnet/formal/train_womd.py; echo "##### END"; ls -la $N $N/formal_06_07/20261006 | head -40; cat $N/formal_06_07/20261006/training_config.json
