nvidia-smi --query-gpu=index,memory.free,utilization.gpu --format=csv,noheader
# read only: load, cores and where the 118 copy of the dev inputs is
nproc; uptime; free -g | sed -n 2p
/home/thsxw/cl820/cl823/venv/bin/python -B - <<'PY'
import json, glob
j = json.load(open('/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2/local_r1/job_s07.json')) if glob.glob('/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2/local_r1/job_s07.json') else {}
print({k: j.get(k) for k in ('inputs_root', 'windows_jsonl', 'windows_jsonl_sha256', 'r4_dir')})
PY
ls /home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2 | tr '\n' ' '
echo; ps -u $USER -o pid,ni,psr,pcpu,etime,args --sort=-pcpu | head -8 | cut -c1-170
echo CPU_END
