# read-only, 241: how far the certificate twin of seed 06 is, in actions, and its rate in the last 5, 8 and 30 minutes and while the padding measurement ran (12:14:40 to 12:56:45)
echo "READ $(date -Iseconds)"; /usr/bin/python3 -I -B - /home/thsxw/mtr_formal_241/cl1138_gpu1/run_s06/ledgers/06_order_certificate/LEDGER.jsonl /home/thsxw/mtr_formal_241/cl1138_gpu1/out/s06_ordercert/ledger/w <<'P'
import json, os, sys, time
rows = [json.loads(x) for x in open(sys.argv[1]) if x.endswith("}\n")]
t = [(os.stat(os.path.join(sys.argv[2], os.path.basename(r["file"]))).st_mtime, r["n_actions"]) for r in rows if os.path.exists(os.path.join(sys.argv[2], os.path.basename(r["file"])))]
now, done = time.time(), sum(a for _, a in t)
start = time.mktime(time.strptime("2026-12-14 11:59:44", "%Y-%m-%d %H:%M:%S"))
print("TWIN windows %d of 5858, actions %d of 148468, %.1f min" % (len(t), done, (now - start) / 60))
for name, lo, hi in (("since start", start, now), ("before 12:14:40", start, start + 896), ("during the padding measurement", start + 896, start + 3421), ("last 8 min", now - 480, now)):
    n = sum(a for m, a in t if lo < m <= hi)
    print("TWIN_RATE %s: %d actions, %.2f per s" % (name, n, n / (hi - lo)))
r = sum(a for m, a in t if m > now - 480) / 480
print("TWIN_END at the rate of the last 8 min: %s" % time.strftime("%m-%d %H:%M", time.localtime(now + (148468 - done) / r)))
P
grep -E "ZQ_STEP 06_order_certificate|ZQ_STEP_END 06_cert32" /home/thsxw/mtr_formal_241/cl1138_gpu1/run_s06/queue.log | tail -n 2 | cut -c1-200; ls /home/thsxw/mtr_formal_241/cl1138_gpu1/run_s06/ledgers | head; echo "READ_END $(date -Iseconds)"
