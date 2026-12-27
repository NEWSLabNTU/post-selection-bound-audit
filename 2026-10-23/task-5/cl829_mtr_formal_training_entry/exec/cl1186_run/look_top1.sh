# read-only, 241: window 1078 of the stopped zero row: which Top-1, how close the two modes are, full batches against the last one; the check lines of all windows done so far
X=/home/thsxw/mtr_formal_241/cl1138_gpu1; echo "READ $(date -Iseconds)"; cd /tmp; $X/rt06/runtime/bin/python -I -B - $X <<'P'
import glob, json, os, sys
import numpy as np
X = sys.argv[1]; S = X + "/out/s06_zero/zero/writing_241g1/seg_0750_1500/"
led = [json.loads(x) for x in open(X + "/run_s06_gpu1b/ledgers/zero_06_seg_0750_1500/n1/LEDGER.jsonl")]
r = [x for x in led if x["window_id"] == "d883842ee6ef17c6"][0]
z = np.load(S + "n1/" + r["file"], allow_pickle=False)
print("FIELDS", {k: (z[k].shape, str(z[k].dtype)) for k in z.files})
p, t, kept = z["probs"], z["top1"], z["kept_ids"]
n = len(t); last = n - n % 128
print("TOP1 full batches", np.unique(t[:last]).tolist(), "last batch", np.unique(t[last:]).tolist())
a, c = p[0].astype(np.float64), p[last].astype(np.float64)
for name, q, i in (("full", a, 0), ("last", c, last)):
    o = np.argsort(-q)[:4]
    print("MODES", name, [(int(j), float(q[j])) for j in o], "gap %.3e" % (q[o[0]] - q[o[1]]), "kept", kept[i].tolist())
tr = z["traj"].astype(np.float64)
e = lambda i, j: tr[i, j].reshape(-1, tr.shape[-1])[:, :2]
ta, tc = int(t[0]), int(t[last])
print("DIST between the two Top-1 trajectories, same batch: max %.3f m, end %.3f m ; same mode in the two batches: max %.6f m" % (np.abs(e(0, ta) - e(0, tc)).max(), np.linalg.norm(e(0, ta)[-1] - e(0, tc)[-1]), np.abs(e(0, ta) - e(last, ta)).max()))
P
echo CHECK_B64; xz -9 -c $X/run_s06_gpu1b/ledgers/zero_06_seg_0750_1500/CHECK.jsonl | base32 -w 120; echo CHECK_B64_END; sha256sum $X/run_s06_gpu1b/ledgers/zero_06_seg_0750_1500/CHECK.jsonl; echo READ_END
