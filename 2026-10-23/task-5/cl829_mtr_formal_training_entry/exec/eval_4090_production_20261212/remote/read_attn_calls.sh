nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
D=/home/thsxw/cl820/cl823/src/unitraj/models/mtr
grep -rn "attention_weight_computation\|attention_value_computation\|attention_utils" $D/transformer/*.py $D/ops/attention/__init__.py | cut -c1-220
grep -n "def forward\|FloatTensor\|^attention\|contiguous()" -A 8 $D/ops/attention/attention_utils_v2.py | sed -n 1,60p
grep -n "softmax\|scatter\|index_pair\b.*== -1\|masked_fill" $D/transformer/multi_head_attention_local.py | cut -c1-200
