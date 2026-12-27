# 243, READ-ONLY, research 11: progress of the ten-window strict check (section 3 of 6f176f41). Own folder only.
D=/mnt/disk1/thsxw/k11_ndp_tables2_20261220
cd $D
date -Is
nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
cut -c1-330 s3.log | tail -n 9
echo "S3_LAST $(tail -n 1 s3.log | cut -c1-160)"
