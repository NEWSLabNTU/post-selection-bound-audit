nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
E=/home/thsxw/mtr_eval_118_20261212
find $E/tree $E/unitraj $E/src -maxdepth 9 -name "MTR.py" 2>/dev/null | head -4
D=$(dirname $(find $E -maxdepth 10 -name "MTR.py" 2>/dev/null | head -1))
echo "DIR $D"
ls $D $D/ops $D/ops/knn
grep -n "float()\|float32\|\.cuda()\|knn_batch_mlogn\|knn_utils\|autocast\|double\|torch.zeros\|torch.ones\|torch.arange\|new_zeros\|from_numpy" $D/MTR.py | cut -c1-170 | head -90
grep -n "float\|def \|apply" $D/ops/knn/knn_utils.py | head -40
