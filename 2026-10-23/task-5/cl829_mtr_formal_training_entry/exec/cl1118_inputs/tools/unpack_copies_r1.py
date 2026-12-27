"""Unpacks the COPY lines (gzip+base64 of my own ledgers' headers, run identities and receipts) into copies/, each checked against the digest measured on the server.
Then compares the headers of the three formal ledgers and of the two certificate parts field by field. usage: python -B unpack_copies_r1.py OUT.txt"""
import base64, gzip, hashlib, json, sys
from pathlib import Path
I = Path(__file__).resolve().parent.parent; out = []; D = {}; say = lambda s: (out.append(s), print(s))
(I / "copies").mkdir(exist_ok=True)
for h in ("241", "139", "133"):
    for l in (I / "records" / ("ssh%s_02_facts.txt" % h)).read_text(encoding="utf-8").splitlines():
        if not l.startswith("COPY "): continue
        _, tag, sha, z = l.split(" "); raw = gzip.decompress(base64.b64decode(z)); assert hashlib.sha256(raw).hexdigest() == sha, tag
        p = I / "copies" / (h + "__" + tag)
        if p.exists(): assert p.read_bytes() == raw
        else: p.write_bytes(raw)
        D[tag] = json.loads(raw); say("COPIED %s %s %d bytes" % (p.name, sha, len(raw)))
def flat(o, k=""):
    if isinstance(o, dict): return {a: b for x, y in o.items() for a, b in flat(y, k + "." + x if k else x).items()}
    return {k: o}
def diff(a, b, name):
    x, y = flat(D[a]), flat(D[b]); ks = [k for k in sorted(set(x) | set(y)) if x.get(k, "ABSENT") != y.get(k, "ABSENT")]; say("DIFF %s: %d of %d fields differ: %s" % (name, len(ks), len(set(x) | set(y)), ", ".join(ks)))
    for k in ks: say("  %s | %s | %s" % (k, json.dumps(x.get(k, "ABSENT"), ensure_ascii=False)[:170], json.dumps(y.get(k, "ABSENT"), ensure_ascii=False)[:170]))
for t in ("s06_formal", "s07_formal", "s08_formal"):
    h, r = D[t + "__HEADER.json"], D[t + "__RUN_IDENTITY.json"]; order = hashlib.sha256("\n".join(h["window_order"]).encode()).hexdigest()
    say("HEADER %s version %s packing %s batch %s windows %d order %s cache_header %s" % (t, h["version"], h["packing"], h["batch_size"], len(h["window_order"]), order, h["cache_header_sha256"])); say("HEADER_KEYS %s %s" % (t, sorted(h)))
    say("IDENTITY %s input %s selection %s checkpoint %s epoch %s run %s keys %s" % (t, r["input_sha256"], r["selection_sha256"], r["model"]["checkpoint_sha256"], r["model"]["epoch"], r["model"]["run_identity"], sorted(r)))
    say("CODE %s %s" % (t, json.dumps(h["code"], sort_keys=True)))
diff("s06_formal__HEADER.json", "s07_formal__HEADER.json", "formal header 06 and 07"); diff("s07_formal__HEADER.json", "s08_formal__HEADER.json", "formal header 07 and 08")
diff("s08_certificate_A__HEADER.json", "s08_certificate_B__HEADER.json", "seed-08 certificate header A and B"); diff("s08_certificate_A__RUN_IDENTITY.json", "s08_certificate_B__RUN_IDENTITY.json", "seed-08 certificate run identity A and B")
diff("s06_inputs__BUILD_RECEIPT.json", "s0708_inputs_139__BUILD_RECEIPT.json", "build receipt 241 and 139")
say("BUILD_RECEIPT " + json.dumps(D["s06_inputs__BUILD_RECEIPT.json"], sort_keys=True)); say("MERGE_06 " + json.dumps({k: (v if not isinstance(v, (list, dict)) or len(json.dumps(v)) < 700 else type(v).__name__ + " %d" % len(v)) for k, v in D["s06_certificate__MERGE.json"].items()}, sort_keys=True))
with open(sys.argv[1], "x", encoding="utf-8", newline="\n") as f: f.write("\n".join(out) + "\n")
