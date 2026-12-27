nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
D=/home/thsxw/cl820/cl823/src/unitraj/models/mtr
sed -n 372,425p $D/MTR.py
sed -n 170,205p $D/MTR.py
grep -n "float32\|float()\|dtype" $D/transformer/*.py $D/ops/attention/*.py $D/MTR_utils.py $D/motion_utils.py | cut -c1-200 | head -40
tail -n 30 /home/thsxw/mtr_eval_118_20261212/prod_r1/diag_03/RUN_DIAG.log
