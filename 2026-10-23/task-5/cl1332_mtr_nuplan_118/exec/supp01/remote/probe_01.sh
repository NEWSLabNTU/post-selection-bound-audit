nvidia-smi --query-gpu=index,uuid,memory.free,memory.used,utilization.gpu --format=csv,noheader
# read only: files the cause run over the full comparison will use
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
date -Is
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
uptime; nproc; free -g | head -2; df -h / /home/thsxw/labdrive_home | tail -2
ls $P $P/tools $P/release $P/payload
ls $P/diag_64_s07_w2 $P/diag_64k7
sha256sum $P/tools/*.py $P/payload/*.json $P/release/prod_*_s0[67].json $P/diag_64_s07_w2/*.py $P/diag_64k7/*.py $P/full_compare_s0?/FULL_*.json
find $P/jobs $P/chain_r* -name '*prod_*s0[67]*.json' -o -name 'gpu0_*_s06.json' -o -name 'gpu1_formal_off_s07.json' | sort | xargs sha256sum
grep -h '"event"' $P/diag_64_s07_w2/DIAG_K6b.*.out
ps -u thsxw -o pid,etime,pcpu,rss,args --sort=-pcpu | head -15 | cut -c1-200
echo PROBE_END
