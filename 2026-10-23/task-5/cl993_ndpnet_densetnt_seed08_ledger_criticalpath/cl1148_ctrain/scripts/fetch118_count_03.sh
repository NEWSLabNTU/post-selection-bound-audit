nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148 on 118, read only: the count document (counts only).
cat /home/thsxw/cl1148_ctrain/COUNT_03.json; sha256sum /home/thsxw/cl1148_ctrain/COUNT_03.json; cat /home/thsxw/cl1148_ctrain/trial_03.log
