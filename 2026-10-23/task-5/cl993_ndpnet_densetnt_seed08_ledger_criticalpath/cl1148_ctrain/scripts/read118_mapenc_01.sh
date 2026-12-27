nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only: the map search of the model as written; processors; the last root of the list
sed -n 95,160p /home/thsxw/ndpnet_womd_prep_20261202/ndpnet/executor/native/modules/NDPNet_map_encoder.py
cmp /home/thsxw/ndpnet_womd_prep_20261202/ndpnet/executor/native/modules/NDPNet_map_encoder.py /home/thsxw/ndp_hours118_20261211/sources/ndpnet/executor/native/modules/NDPNet_map_encoder.py && echo SAME_MAP_ENCODER
nproc; cat /proc/loadavg; free -g | head -2; ls /mnt/renegade/thsxw/cl1148_ctrain/full_v1/common/*.npz | tail -1; ls -la /home/thsxw/ndp_hours118_20261211 /home/thsxw/ndp_hours118_20261211/smoke | head -30
tail -3 /home/thsxw/cl1148_ctrain/logs_full/forward_ndpnet.1.log | cut -c1-160; tail -2 /home/thsxw/dense_main118_20261214/job.log | cut -c1-200
