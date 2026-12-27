nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
E=/home/thsxw/mtr_eval_118_20261212
M=$(find $E/tree -maxdepth 8 -type d -path "*models/mtr" | head -3)
echo "$M"
D=$(echo "$M" | head -1)
ls -la $D $D/ops $D/ops/knn 2>/dev/null | head -60
grep -n "float()\|float32\|\.cuda()\|knn_batch_mlogn\|autocast\|double\|torch.zeros\|torch.ones\|torch.arange" $D/MTR.py | cut -c1-170 | head -90
