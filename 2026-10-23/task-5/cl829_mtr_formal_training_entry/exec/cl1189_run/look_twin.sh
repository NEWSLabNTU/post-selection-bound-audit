# read-only, 241: the twin's speed in blocks of 5 min with the kind of its windows, the zero row's speed, processes of both cards
X=/home/thsxw/mtr_formal_241/cl1138_gpu1; echo "READ $(date -Iseconds)"; /usr/bin/python3 -I -B - $X/run_s06/ledgers/06_order_certificate/LEDGER.jsonl $X/out/s06_ordercert/ledger/w <<'P'
import json, os, sys, time
t = [(os.stat(os.path.join(sys.argv[2], os.path.basename(r["file"]))).st_mtime, r["n_actions"]) for r in (json.loads(x) for x in open(sys.argv[1]) if x.endswith("}\n"))]
now, done = time.time(), sum(a for _, a in t); at = lambda s: time.mktime(time.strptime("2026-12-14 " + s, "%Y-%m-%d %H:%M"))
k = at("13:05")
while k < now:
    e = min(now, k + 300); q = [a for m, a in t if k < m <= e]; print("BLOCK %s windows %d actions %d rate %.2f" % (time.strftime("%H:%M", time.localtime(k)), len(q), sum(q), sum(q) / (e - k))); k += 300
s = at("14:20"); r = sum(a for m, a in t if m > s) / (now - s); print("SINCE_1420 minutes %.1f rate %.2f end %s left %d" % ((now - s) / 60, r, time.strftime("%m-%d %H:%M", time.localtime(now + (148468 - done) / r)), 148468 - done))
P
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory,process_name --format=csv,noheader | cut -c1-160; for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do ps -o pid=,user=,lstart=,pcpu= -p $p; done; uptime
L=$X/run_s06_gpu1b/ledgers/zero_06_seg_0750_1500; tail -n 2 $X/run_s06_gpu1b/logs/06_seg_0750_1500_03.log | cut -c1-300; wc -l $L/CHECK.jsonl; echo READ_END
