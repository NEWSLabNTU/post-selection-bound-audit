nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
# read only: the zero N2 job after arming, the all-window checks, the main ledger
date -Is; echo "== n2"; cut -c1-420 /home/thsxw/dense_n2zero118_20261214/job.log; echo "== checks"; tail -6 /home/thsxw/dense_checks118_20261214/round03/job.log | cut -c1-260; ls /home/thsxw/dense_checks118_20261214/round03/MISMATCH 2>&1 | cut -c1-120; echo "== main"; grep -c "SHARD_CHECK .* rc=0" /home/thsxw/dense_main118_20261214/job.log; tail -2 /home/thsxw/dense_main118_20261214/job.log | cut -c1-200; df -B1 --output=avail / | tail -1; tmux ls
python3 - <<'PY'
import glob, json
for p in sorted(glob.glob('/home/thsxw/dense_main118_20261214/runs/20261006_s0[0-3]_*/receipt.json')): print(p[-40:], {k: v for k, v in json.load(open(p)).items() if 'mem' in k.lower() or 'peak' in k.lower()})
PY
