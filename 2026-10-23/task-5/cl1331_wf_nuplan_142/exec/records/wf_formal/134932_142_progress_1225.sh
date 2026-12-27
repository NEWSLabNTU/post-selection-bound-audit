nvidia-smi -L >/dev/null
date '+NOW %F %T'
tail -n 5 $(ls -t /tmp3/thsxw_wf/wf1206_walk_02/service/ex/chain.*.log | head -1)
nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader
for d in /home/thsxw/labdrive_home/CL1331_WF_formal01_*; do echo "$(basename $d | cut -c1-30) $(find $d -name '*.ok' 2>/dev/null | wc -l) frames"; done
sleep 30
for d in /home/thsxw/labdrive_home/CL1331_WF_formal01_*; do echo "$(basename $d | cut -c1-30) $(find $d -name '*.ok' 2>/dev/null | wc -l) frames"; done
date '+NOW %F %T'
