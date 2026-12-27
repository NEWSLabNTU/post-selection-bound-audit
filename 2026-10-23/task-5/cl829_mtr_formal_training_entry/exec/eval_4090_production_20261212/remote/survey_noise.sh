nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader
date -Is
df -h /home/thsxw/labdrive_home /home/thsxw | cat
nproc
free -g | head -2
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
ls $P $P/diag_03 $P/jobs
