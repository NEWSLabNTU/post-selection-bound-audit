# On 241: 1 pauses my own waiting instance on GPU0 with its documented file HOLD (no signal, nothing deleted); 2 reads the 11 windows of the stopped zero segment of seed 06 (own output, no labels), CPU only
date -Iseconds; R=/home/thsxw/mtr_formal_241/cl1138_gpu1; tail -n 1 $R/run_s06_gpu0/queue.log
[ -e $R/run_s06_gpu0/HOLD ] || echo "zero check R of seed 06 failed at 11:32 on GPU1: no zero segment until the ruling" > $R/run_s06_gpu0/HOLD; ls -la $R/run_s06_gpu0/HOLD
D=$R/out/s06_zero/zero/writing_241g1/seg_0750_1500; L=$R/run_s06_gpu1b/ledgers/zero_06_seg_0750_1500; ls $L; cut -c1-900 $L/CHECK.jsonl
CUDA_VISIBLE_DEVICES= nice -n 10 $R/rt06/runtime/bin/python -I -B - $D <<'P'
import json, sys
from pathlib import Path
import numpy as np
D = Path(sys.argv[1])
rows = [json.loads(x) for x in (Path("/home/thsxw/mtr_formal_241/cl1138_gpu1/run_s06_gpu1b/ledgers/zero_06_seg_0750_1500") / "n1/LEDGER.jsonl").read_text().splitlines()]
for r in rows:
    a, s = np.load(D / "n1" / r["file"], allow_pickle=False), np.load(D / "n2" / r["file"], allow_pickle=False)
    t, s0 = a["traj"], s["traj"][0]
    n = len(t)
    six = [int(v) for v in s["kept_ids"][0]]
    d = np.abs(t.astype(np.float64) - s0).reshape(n, 64, -1).max(axis=2)
    six_d, all_d = d[:, six].max(axis=1), d.max(axis=1)
    parts = []
    for lo in range(0, n, 128):
        q = slice(lo, min(n, lo + 128))
        parts.append("%d:%.2e/%.2e" % (q.stop - lo, six_d[q].max(), all_d[q].max()))
    uniq = len({x.tobytes() for x in t})
    print("WIN", r["ordinal"], "rows", n, "n2_rows", len(s["traj"]), "distinct_outputs", uniq, "batches size:max_six/max_64", " ".join(parts))
    if all_d.max() > 1e-3:
        k = np.unravel_index(np.argmax(d), d.shape)
        order = np.argsort(-s["probs"][0])
        print("WORST row", int(k[0]), "query", int(k[1]), "is one of the six", int(k[1]) in six, "rank of its probability among 64", int(np.where(order == k[1])[0][0]) + 1, "probability %.2e" % s["probs"][0][k[1]], "queries above 1e-3 m:", sorted({int(q) for q in np.argwhere(d > 1e-3)[:, 1]}), "shape", t.shape)
print("KEYS", sorted(a.files), {k: str(a[k].dtype) for k in a.files})
P
echo READ_END
