nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Ins; uptime; nproc; free -g | head -2
df -BG /home/thsxw /mnt/evo | tail -2
echo "== cl436 dirs (expect none)"; ls -d /home/thsxw/cl436* /home/thsxw/cl131/cl436* 2>/dev/null; echo "(end)"
echo "== CL429 out (names/sizes only)"; ls -la /home/thsxw/cl429_womd_train_tables/out/ 2>&1 | head -40
echo "== CL429 TABLES_SHA256SUMS (hash lines)"; sha256sum /home/thsxw/cl429_womd_train_tables/out/TABLES_SHA256SUMS.txt; cat /home/thsxw/cl429_womd_train_tables/out/TABLES_SHA256SUMS.txt
W=/mnt/evo/thsxw/womd_eval/formal_v1
echo "== cl279_port"; ls -la $W/cl279_port/
echo "== seed-3 ledger dir (head)"; ls $W/phase_b_s3/ledger_20261008/ | head -8; ls $W/phase_b_s3/ledger_20261008/ | wc -l
sha256sum $W/phase_b_s3/ledger_20261008/HEADER.json $W/phase_b_s3/ledger_20261008/INDEX.json $W/phase_b_s3/ledger_20261008/ACTION_IDENTITIES.jsonl 2>&1
echo "== header"; cat $W/phase_b_s3/ledger_20261008/HEADER.json | head -c 1500; echo
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
nice -n 19 $PY -c "import sys, numpy, scipy; print(sys.version.split()[0], numpy.__version__, scipy.__version__)" 2>&1
echo "== CL298 v3 dir"; ls /home/thsxw/cl131/cl298_womd_port/v3 | head -40
echo "== cl131 formal dirs"; ls -d /home/thsxw/cl131/formal_s2026100* /home/thsxw/cl131/cl279* 2>/dev/null
ps -eo user,pid,ni,pcpu,rss,etime,args --sort=-pcpu | head -12 | cut -c1-170
