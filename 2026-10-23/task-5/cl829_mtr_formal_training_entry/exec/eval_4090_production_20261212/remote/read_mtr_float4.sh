nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
D=/home/thsxw/cl820/cl823/src/unitraj/models/mtr
ls $D $D/ops $D/ops/knn
grep -n "float()\|float32\|\.cuda()\|knn_batch_mlogn\|knn_utils\|autocast\|double\|torch.zeros\|torch.ones\|torch.arange\|new_zeros\|from_numpy\|type_as" $D/MTR.py | cut -c1-170 | head -90
grep -n "float\|def \|apply\|assert\|type" $D/ops/knn/knn_utils.py | head -40
