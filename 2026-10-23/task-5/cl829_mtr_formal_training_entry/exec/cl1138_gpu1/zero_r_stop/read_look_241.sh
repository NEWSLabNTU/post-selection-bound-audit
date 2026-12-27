# read-only, 241: the diagnosis, the three queues, the certificate check, both cards
date -Iseconds; R=/home/thsxw/mtr_formal_241/cl1138_gpu1; F=$R/zero_r_look_01; cat $F/run.log; sha256sum $F/LOOK.txt; grep -E '^(LOOK|WINDOW|TAIL)' $F/LOOK.txt
for w in run_s06 run_s06_gpu0 run_s06_gpu1b; do echo "== $w"; tail -n 2 $R/$w/queue.log | cut -c1-330; done
L=$(ls -t $R/run_s06/logs/06_cert32_*.log | head -n 1); echo "CERT32 windows $(grep -c '^CERT32_WINDOW' $L) pass $(grep -c '^CERT32_WINDOW.*"pass": true' $L)"
/usr/bin/python3 -I -B - "$L" <<'P'
import json, sys
w = [json.loads(x.split(" ", 1)[1]) for x in open(sys.argv[1]) if x.startswith("CERT32_WINDOW ")]
a, s = sum(x["n_actions"] for x in w), sum(x["seconds"] for x in w)
print("CERT32_RATE actions", a, "of 11603 seconds", round(s, 1), "actions_per_s", round(a / s, 2))
P
nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader; cat $R/run_s06/claims/STOP_ALL; echo; echo READ_END
