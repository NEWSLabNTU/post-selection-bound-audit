nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read-only: what my B10 workers have open and how they wait
date -Is
for p in $(pgrep -u "$(id -u)" -f "gate_evidence_mtr.py b10-worker"); do
  echo "$p $(ps -o stat=,etime=,time=,rss= -p $p) $(cat /proc/$p/wchan 2>/dev/null) rchar $(awk '/rchar/{print $2}' /proc/$p/io) $(ls -l /proc/$p/fd 2>/dev/null | grep -o '/home/.*' | grep -v '/dev/\|worker_' | sort | uniq -c | tr '\n' ' ' | cut -c1-260)"
done
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
grep -o '"checkpoint[^,]*' $P/jobs/checks_gpu1/gpu1_cert_off_s06.json | cut -c1-240
ls -laL $(grep -o '/[^"]*\.ckpt[^"]*' $P/jobs/checks_gpu1/gpu1_cert_off_s06.json | sort -u) 2>/dev/null | cut -c1-240
echo LOOK_DONE
