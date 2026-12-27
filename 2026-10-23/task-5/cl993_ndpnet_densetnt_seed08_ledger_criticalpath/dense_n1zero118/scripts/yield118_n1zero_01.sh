nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1077 on 118: ask the shard job to stop at the next shard boundary (writes one empty file in its newest session folder).
S=$(ls -d /home/thsxw/dense_n1zero118_20261213/sessions/*/ | tail -1); echo "NOW $(date -Is) $S"; date -Is > "$S/YIELD"; ls "$S"
