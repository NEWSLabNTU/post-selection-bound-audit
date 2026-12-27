"""The table GATE CL1067 section 3 asks for, from the two read-only records. usage: python -B make_ledger_table_r1.py RECORDS OUT_TSV OUT_CHECK
Also compares the three HEADER.json (printed on the servers without window_order): which fields differ between the seeds."""
import json, re, sys
from pathlib import Path
R, rows, heads, chk = Path(sys.argv[1]), [], {}, []
for rec, host in (("ssh241_87_ledger06.txt", "241"), ("ssh139_86_ledgers.txt", "139")):
    L = (R / rec).read_text(encoding="utf-8").splitlines(); at = [i for i, l in enumerate(L) if l.startswith("== /")] + [len(L)]
    for a, z in zip(at, at[1:]):
        b = L[a:z]; f = {m.group(1): m.groups() for l in b if (m := re.match(r"FILE (\S+) (\d+) (\S+ \S+) ([0-9a-f]{64})$", l))}; assert len(f) == 4
        h = json.loads(next(l for l in b if l.startswith("HEADER "))[7:]); s = h["model"]["seed"]; heads[s] = h
        assert next(l for l in b if l.startswith("LEDGER_LINES")) == "LEDGER_LINES 5858 SHARDS 5858 SHARD_DIGESTS_IN_LEDGER 5858"
        assert f["LEDGER.jsonl"][2] < f["READBACK.json"][2]
        n, t = next(l for l in b if re.match(r"\d+:READBACK_PASS", l)).split(":", 1); assert t == "READBACK_PASS formal 5858 3150786" and '"labels_read":false' in next(l for l in b if l.startswith("READBACK {"))
        rows.append([s, host, b[0][3:], *(f[k][3] for k in ("LEDGER.jsonl", "HEADER.json", "READBACK.json", "RUN_IDENTITY.json")), h["model"]["checkpoint_sha256"], h["model"]["run_identity"], f["LEDGER.jsonl"][2][:19], f["READBACK.json"][2][:19], next(l for l in b if l.startswith("LOG "))[4:], n, t, rec])
rows.sort(); assert [r[0] for r in rows] == [20261006, 20261007, 20261008]
def flat(d, p=""): return {k2: v2 for k, v in d.items() for k2, v2 in (flat(v, p + k + ".").items() if isinstance(v, dict) else [(p + k, v)])}
F = {s: flat(h) for s, h in heads.items()}; keys = sorted(set().union(*F.values())); diff = [k for k in keys if len({json.dumps(F[s].get(k)) for s in F}) > 1]
chk.append("HEADER fields %d, equal in the three seeds %d, different: %s" % (len(keys), len(keys) - len(diff), " ".join(diff)))
for s in sorted(F): chk.append("HEADER %d packing %s batch_size %s scientific_ledger %s" % (s, F[s]["packing"], F[s]["batch_size"], F[s]["scientific_ledger"]))
chk.append("TABLE rows 3, per seed 5858 windows and 3150786 actions, LEDGER.jsonl written before READBACK.json, READBACK_PASS in the run log")
head = "seed host folder LEDGER.jsonl_sha256 HEADER.json_sha256 READBACK.json_sha256 RUN_IDENTITY.json_sha256 checkpoint_sha256 run_identity LEDGER_written READBACK_written run_log run_log_line run_log_text record".split()
open(sys.argv[2], "x", encoding="utf-8", newline="\n").write("\n".join("\t".join(map(str, r)) for r in [head] + rows) + "\n"); open(sys.argv[3], "x", encoding="utf-8", newline="\n").write("\n".join(chk) + "\n"); print("\n".join(chk))
