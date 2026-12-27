nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
D=/home/thsxw/cl820/cl823/src/unitraj/models/mtr/ops/attention
ls $D; sed -n 1,400p $D/attention_utils.py
echo ==== REF
cat /home/thsxw/mtr_formal_118/smoke_v1/entry/attention_reference.py
