nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
date -Iseconds; uptime; nproc
df -BG /mnt/evo /home/thsxw | tail -2
free -g | head -2
N=/home/thsxw/cl131/cl290_ownswap
test -e $N && echo TARGET_EXISTS || echo target_absent_ok
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
nice -n 19 $PY -c "import numpy, sys; print('numpy', numpy.__version__, 'python', sys.version.split()[0])"
ls -la /home/thsxw/cl131/cl259_dirprior/real/out
nice -n 19 sha256sum /home/thsxw/cl131/cl259_dirprior/real/out/PER_WINDOW_s2026100*.csv /home/thsxw/cl131/cl259_dirprior/real/out/SUMMARY.json
nice -n 19 sha256sum /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/cl162/core.py /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/cl162/report.py /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/cl162/features_v1.py /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/inputs/stat_inference.py
ls -d /home/thsxw/cl131/formal_s20261007/code/cl131 && ls /home/thsxw/cl131/formal_s20261007/code/cl131 | head -20
ps -u thsxw -o pid,nlwp,pcpu,rss,etime,args --sort=-pcpu | grep -E "python" | grep -v grep | cut -c1-170 | head -12
