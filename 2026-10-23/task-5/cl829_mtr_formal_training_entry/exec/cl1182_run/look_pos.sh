# read-only, 241: rows done in the curve row in work on GPU0, from its running ledger, and the rate in 5-minute pieces
echo "READ $(date -Iseconds)"; X=/home/thsxw/mtr_formal_241/cl1138_gpu1/pos06; grep -h 'NOISE_PROGRESS\|NOISE_END' $X/run/logs/06__amp3*seg_*.log | tail -n 3 | cut -c1-420; /usr/bin/python3 -I -B - $X/run/ledgers /home/thsxw/mtr_formal_241/cl1138_gpu1/out/s06_curves <<'P'
import json, os, sys, time
for d, _, fs in os.walk(sys.argv[1]):
    for f in fs:
        n = {}
        L = [json.loads(x) for x in open(os.path.join(d, f)) if x.endswith("}\n")]
        print("LEDGER", os.path.join(d, f)[-70:], len(L), "lines, rows", sum(x.get("n_rows", 0) for x in L))
t = {}
for d, _, fs in os.walk(sys.argv[2]):
    for f in fs:
        if f.endswith(".npz"):
            s = os.stat(os.path.join(d, f)); k = int(s.st_mtime // 300); t[k] = t.get(k, 0) + s.st_size
for k in sorted(t):
    print("BYTES", time.strftime("%H:%M", time.localtime(k * 300)), t[k], "rows_per_s about", round(t[k] / 15801.5 / 300, 1))
P
ps -o pid,etime,time,pcpu,args -u thsxw | grep '[n]oise_share' | cut -c1-120; uptime; nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader; echo READ_END
