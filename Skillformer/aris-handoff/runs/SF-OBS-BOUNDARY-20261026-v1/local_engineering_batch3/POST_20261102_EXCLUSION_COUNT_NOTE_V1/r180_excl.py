# Reviewer-only: exclusion counts from saved receipts located through the role ledgers. No exclusion files, no arrays, no server.
import hashlib, json, re, statistics as st
from pathlib import Path
H = Path(r"D:\Codex\Skillformer\aris-handoff"); L = H/r"runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3"; S = L/"SCALEOUT_BATCHES_20261031"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
src = json.loads((S/"batch_sources_v3.json").read_bytes()); stat = json.loads(Path(src["stat_report"]["path"]).read_bytes()); sr = {r["parent_log"]: r for r in stat["parents"]}
rows = []; missing = []
for role in ("D0", "V0", "A"):
    head = sorted((S/"ledgers"/role).glob("ledger_revision_*.json"))[-1]; led = json.loads(head.read_bytes())
    for e in led["entries"]:
        if e["state"] != "ENGINEERING_ACCEPTED":
            continue
        t = e["attempt_history"][-1]["terminal_record"]; p = Path(t["path"])
        if not p.is_file() or sha(p) != t["sha256"]:
            missing.append((role, e["parent_log"])); continue
        r = json.loads(p.read_bytes()); par = e["parent_log"]; m = re.fullmatch(r"(\d{4})\.(\d{2})\.(\d{2})\.(\d{2})\.\d{2}\.\d{2}_veh-(\d+)", par)
        s = sr.get(par, {})
        rows.append(dict(role=role, par=par, city=s.get("city"), veh=m.group(5), month=m.group(1)+"-"+m.group(2), hour=int(m.group(4)), rec=r["records"], ex=r["exclusions"]["count"], excount=r["exclusion_count"], gb=s.get("total_size_bytes", 0)/2**30, shards=s.get("shard_count"), batch=p.parts[-3] if False else p.parent.parent.parent.name))
print("accepted", {x: sum(1 for r in rows if r["role"] == x) for x in ("D0", "V0", "A")}, "missing", missing, "| exclusions.count==exclusion_count", all(r["ex"] == r["excount"] for r in rows))
def ratio(rs):
    a = sum(r["ex"] for r in rs); b = sum(r["ex"]+r["rec"] for r in rs); return a/b if b else float("nan")
def group(rs, key, title):
    print(" ", title)
    gs = {}
    for r in rs:
        gs.setdefault(r[key], []).append(r)
    for k in sorted(gs, key=lambda x: str(x)):
        v = gs[k]; rr = [x["ex"]/(x["ex"]+x["rec"]) for x in v]
        print("    %-12s n=%2d grid=%6d pooled=%5.1f%% median=%5.1f%% min=%5.1f%% max=%5.1f%%" % (k, len(v), sum(x["ex"]+x["rec"] for x in v), 100*ratio(v), 100*st.median(rr), 100*min(rr), 100*max(rr)))
def pearson(x, y):
    mx, my = st.mean(x), st.mean(y); a = sum((p-mx)*(q-my) for p, q in zip(x, y)); b = (sum((p-mx)**2 for p in x)*sum((q-my)**2 for q in y))**.5; return a/b if b else float("nan")
for role in ("D0", "V0", "A"):
    rs = [r for r in rows if r["role"] == role]; print("==", role, "n", len(rs), "pooled %.1f%%" % (100*ratio(rs)))
    if len(rs) < 3:
        continue
    group(rs, "city", "city"); group(rs, "month", "month"); group(rs, "veh", "vehicle")
    rr = [x["ex"]/(x["ex"]+x["rec"]) for x in rs]; gr = [x["ex"]+x["rec"] for x in rs]
    print("  corr ratio~grid %.2f | ratio~GiB %.2f | ratio~GiB/grid %.2f" % (pearson(rr, gr), pearson(rr, [x["gb"] for x in rs]), pearson(rr, [x["gb"]/(x["ex"]+x["rec"]) for x in rs])))
    print("  top5", [(x["par"], x["city"], "%.0f%%" % (100*x["ex"]/(x["ex"]+x["rec"])), x["ex"]+x["rec"]) for x in sorted(rs, key=lambda x: -x["ex"]/(x["ex"]+x["rec"]))[:5]])
    print("  low5", [(x["par"], x["city"], "%.0f%%" % (100*x["ex"]/(x["ex"]+x["rec"])), x["ex"]+x["rec"]) for x in sorted(rs, key=lambda x: x["ex"]/(x["ex"]+x["rec"]))[:5]])
print("shards/keys check", sorted(json.loads(Path(r"C:\Users\12254\AppData\Local\Temp").joinpath("nonexistent").read_bytes()) if False else []))
