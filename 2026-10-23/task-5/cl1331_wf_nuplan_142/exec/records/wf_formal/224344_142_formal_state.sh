nvidia-smi -L >/dev/null
R=/tmp3/thsxw_wf/wf1206; B=$(ls -d /home/thsxw/labdrive_home/CL1331_WF_formal01_2b4d* | head -1)
m=$(find $B/from241 -name '*.ok' | wc -l); sleep 10; n=$(find $B/from241 -name '*.ok' | wc -l); echo "frames $m -> $n of about 1822"
ls $R; tail -n 4 $R/service/ex/chain.*.log; ls $R/service/ex | tr '\n' ' '
nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader; date +%T