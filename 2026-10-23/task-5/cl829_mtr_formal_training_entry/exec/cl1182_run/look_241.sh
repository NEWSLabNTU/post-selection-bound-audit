# read-only, 241: the twin, the zero row on GPU1, the rows on GPU0
echo "READ $(date -Iseconds)"; X=/home/thsxw/mtr_formal_241/cl1138_gpu1; /usr/bin/python3 -I -B - $X/run_s06/ledgers/06_order_certificate/LEDGER.jsonl $X/out/s06_ordercert/ledger/w <<'P'
import json, os, sys, time
rows = [json.loads(x) for x in open(sys.argv[1]) if x.endswith("}\n")]
t = [(os.stat(os.path.join(sys.argv[2], os.path.basename(r["file"]))).st_mtime, r["n_actions"]) for r in rows]
now, done = time.time(), sum(a for _, a in t)
print("TWIN windows %d of 5858, actions %d of 148468" % (len(t), done))
at = lambda s: time.mktime(time.strptime("2026-12-14 " + s, "%Y-%m-%d %H:%M"))
for name, lo, hi in (("13:09 to 13:23, before the rows", at("13:09"), at("13:23")), ("since 13:27, rows on GPU0 and zero row on GPU1", at("13:27"), now), ("last 10 min", now - 600, now)):
    r = sum(a for m, a in t if lo < m <= hi) / (hi - lo)
    print("TWIN_RATE %s: %.2f per s, end then %s" % (name, r, time.strftime("%m-%d %H:%M", time.localtime(now + (148468 - done) / r))))
P
tail -n 4 $X/run_s06_gpu1b/queue.log | cut -c1-420 | sed 's/^/ZERO /'; grep -h '^NOISE_PROGRESS\|^NOISE_END\|^ZERO_' $X/run_s06_gpu1b/logs/06_seg_0750_1500_02.log | tail -n 2 | cut -c1-500
tail -n 4 $X/pos06/rows.log | cut -c1-420 | sed 's/^/POS /'; f=$(ls -t $X/pos06/run/logs/06__amp3* | head -n 1); grep -h '^NOISE_PROGRESS' $f | tail -n 2 | cut -c1-400
tail -n 2 $X/pos06/run/gpu_samples.jsonl | cut -c1-500; ls $X/run_s06; nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader; df -B1 --output=avail /home | tail -n 1; echo "READ_END $(date -Iseconds)"
