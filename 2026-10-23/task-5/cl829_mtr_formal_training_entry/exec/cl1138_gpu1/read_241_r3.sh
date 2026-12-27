# read-only, 241: the three queues of seed 06, the certificate check, the multi-object line and both cards
date -Iseconds; R=/home/thsxw/mtr_formal_241/cl1138_gpu1
for w in run_s06 run_s06_gpu0 run_s06_gpu1b; do echo "== $w"; tail -n 5 $R/$w/queue.log | cut -c1-330; done
echo "== cert32"; L=$(ls -t $R/run_s06/logs/06_cert32_*.log | head -n 1); echo "windows $(grep -c '^CERT32_WINDOW' $L) pass $(grep -c '^CERT32_WINDOW.*"pass": true' $L)"; grep -E '^CERT32' $L | tail -n 1 | cut -c1-500
/usr/bin/python3 -I -B - "$L" <<'P'
import json, sys
w = [json.loads(x.split(" ", 1)[1]) for x in open(sys.argv[1]) if x.startswith("CERT32_WINDOW ")]
a, s = sum(x["n_actions"] for x in w), sum(x["seconds"] for x in w)
print("CERT32_RATE actions", a, "of 11603 seconds", round(s, 1), "actions_per_s", round(a / s, 2) if s else None)
P
for l in $(ls -t $R/run_s06_gpu1b/logs/*.log | head -n 2); do echo "-- $l"; grep -vE '^\s*$' $l | tail -n 2 | cut -c1-300; done
echo "== multi-object"; pgrep -u thsxw -af 'cl1005_multiobj/[w]omd' | cut -c1-150
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader | while IFS=, read -r g p m; do echo "CARD ${g:0:12} $p $m $(ps -o user=,etime=,comm= -p $p | cut -c1-60)"; done
uptime; df -B1 --output=avail,target /home | tail -n 1; echo READ_END
