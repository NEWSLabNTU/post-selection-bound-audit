# read-only, 241: both queues of seed 06 after the resume, speeds measured so far on GPU1, both cards
date -Iseconds; R=/home/thsxw/mtr_formal_241/cl1138_gpu1
echo "== gpu1"; tail -n 6 $R/run_s06/queue.log | cut -c1-420; echo "== gpu0"; tail -n 4 $R/run_s06_gpu0/queue.log | cut -c1-300
echo "== cert32"; L=$(ls -t $R/run_s06/logs/06_cert32_*.log | head -n 1); grep -E '^CERT32' $L | tail -n 3 | cut -c1-330; grep -c '^CERT32_WINDOW' $L
echo "== zero32 of 06:34"; grep -E 'ZERO_N2_WINDOW|ZERO32|COMPLETE' $R/run_s06/logs/06_zero32_01.log | tail -n 2 | cut -c1-700
/usr/bin/python3 -I -B - <<'P'
import json
r = json.load(open("/home/thsxw/mtr_formal_241/cl1138_gpu1/out/s06_order/zero32_241_01/ZERO32_RESULT.json"))
print("ZERO32_KEYS", sorted(r["windows"][0]), {k: r["summary"].get(k) for k in ("actions", "seconds", "actions_per_s", "forward_s")})
w = r["windows"]; s = [x.get("seconds") for x in w]
if all(isinstance(x, (int, float)) for x in s): print("ZERO32_RATE actions", sum(x["n_actions"] for x in w), "seconds", round(sum(s), 1), "rows_per_s", round(sum(x["n_actions"] for x in w) / sum(s), 1))
P
for t in ORDER_PROGRESS; do grep $t $R/run_s06/logs/06_order_formal_01.log | tail -n 2 | cut -c1-200; done
ls $R/run_s06/logs $R/s08 $R/s08/pkg/tools08; ls $R/s08/rt08 $R/rt06 | head -n 40
nvidia-smi --query-gpu=index,name,memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader | while IFS=, read -r g p m; do echo "CARD ${g:0:12} $p $m $(stat -c %U /proc/$p 2>/dev/null) $(ps -o etime=,comm= -p $p | cut -c1-50)"; done
pgrep -u thsxw -f 'cl1005_multiobj/[w]omd' | wc -l; df -B1 --output=avail,target /home | tail -n 1; timeout 20 df -B1 --output=avail,target /home/thsxw/labdrive_home | tail -n 1; echo READ_END
