"""CL1172 section 1 items 1 to 3: zero_share.py and verify_zero_seg.py with another stop rule and more output fields; comparison arithmetic, limits and batches stay byte for byte.
Writes both new files here (they must not exist) and their differences to the installed ones.   usage: python -I -B make_r2.py"""
import difflib
import hashlib
from pathlib import Path

OLD = Path("../cl1123_zero")
WANT = {"zero_share.py": "a757cb5a6958450a49394d3ed6d107239ba22c929ebe256a7c548758c903ce0a", "verify_zero_seg.py": "a9e6c7abb39ed847c01aa3e8f74ba125529123d0eaedee11da5c2b16249740a4"}


def change(name, pairs):
    raw = (OLD / name).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == WANT[name]
    old = new = raw.decode("utf-8")
    for a, b in pairs:
        assert new.count(a) == 1, (name, new.count(a), a)
        new = new.replace(a, b)
    with open(name, "xb") as f:
        f.write(new.encode("utf-8"))
    with open("DIFF_" + name.replace(".py", ".txt"), "xb") as f:
        f.write("".join(difflib.unified_diff(old.splitlines(True), new.splitlines(True), "installed/" + name, "cl1172/" + name, n=0)).encode("utf-8"))
    print(hashlib.sha256(new.encode()).hexdigest(), name)


change("zero_share.py", [
    ("A window that fails V, or R (Top-1 differs or a difference above 1e-3 m), is written and then the program ends with exit 4.\n",
     "A window that fails V, or whose Top-1 differs in R, is written and then the program ends with exit 4 (CL1172). Every other result of R is recorded for\n"
     "each window and the program goes on: R passes a window when Top-1 is the same and the six returned modes differ by <= 1e-3 m (registration addendum 01);\n"
     "the 64 queries are recorded only.\n"),
    ("import os\nimport queue\n", "import os\nimport platform\nimport queue\n"),
    ("    res[\"pass\"] = res[\"top1_differs\"] == 0 and res[\"max_six_m\"] <= LIMIT_M and res[\"max_64_m\"] <= LIMIT_M\n",
     "    res.update({\"last_batch_rows\": res[\"rows\"] % 128 or 128, \"above_1e-4\": res[\"max_six_m\"] > CAUSE_M, \"above_1e-3\": res[\"max_six_m\"] > LIMIT_M, \"top1_same\": res[\"top1_differs\"] == 0})\n"
     "    res[\"pass\"] = res[\"top1_same\"] and not res[\"above_1e-3\"]\n"),
    ("            failed = [q for q in \"VR\" if not check.get(q, {\"pass\": True})[\"pass\"]]\n",
     "            failed = [\"V\"] * (not check.get(\"V\", {\"pass\": True})[\"pass\"]) + [\"R Top-1\"] * (not check.get(\"R\", {\"top1_same\": True})[\"top1_same\"])\n"
     "            stats[\"r_not_passed\"] += not check.get(\"R\", {\"pass\": True})[\"pass\"]\n"),
    ("\"bytes\": 0, \"forward_s\": 0.0}\n", "\"bytes\": 0, \"forward_s\": 0.0, \"r_not_passed\": 0}\n"),
    ("started_utc=b.utc(), pid=os.getpid(),", "started_utc=b.utc(), pid=os.getpid(), host=platform.node(), card=os.environ.get(\"CUDA_VISIBLE_DEVICES\"),"),
    ("range_complete=n_done == len(first), rows=stats[\"rows\"],", "range_complete=n_done == len(first), r_windows_not_passed_this_process=stats[\"r_not_passed\"], rows=stats[\"rows\"],"),
])
change("verify_zero_seg.py", [
    ("queries <= 1e-3 m, same full-64 Top-1; largest differences reported; above 1e-4 m counted\n",
     "queries; full-64 Top-1. CL1172: a Top-1 that differs fails the segment. R passes a window when the six modes differ by <= 1e-3 m; a window above it does\n"
     "       not stop the check, it is counted and stands in R_WINDOWS.jsonl (one line per window: rows of the last batch, differences, flags, differences of the full batches)\n"),
    ("Writes SHA256SUMS.txt and SEG_VERIFIED.json;", "Writes R_WINDOWS.jsonl, SHA256SUMS.txt and SEG_VERIFIED.json;"),
    ("def r_passes(r):\n    return r[\"top1_differs\"] == 0 and r[\"max_six_m\"] <= 1e-3 and r[\"max_64_m\"] <= 1e-3\n",
     "def r_line(k, meta, a, s0, r):\n    \"\"\"The line of one window in R_WINDOWS.jsonl.\"\"\"\n    last = r[\"rows\"] % 128 or 128\n    full = compare_rows({q: a[q][:r[\"rows\"] - last] for q in (\"traj\", \"probs\", \"kept_ids\", \"top1\")}, s0)\n"
     "    return {\"ordinal\": k, \"window_id\": meta[\"window_id\"], \"rows\": r[\"rows\"], \"last_batch_rows\": last, \"max_six_m\": r[\"max_six_m\"], \"above_1e-4\": r[\"max_six_m\"] > 1e-4, \"above_1e-3\": r[\"max_six_m\"] > 1e-3,\n"
     "            \"top1_same\": r[\"top1_differs\"] == 0, \"max_prob\": r[\"max_prob\"], \"max_64_m\": r[\"max_64_m\"], \"kept_ids_or_order_differ\": r[\"kept_ids_or_order_differ\"], \"full_batches_max_six_m\": full[\"max_six_m\"],\n"
     "            \"full_batches_max_64_m\": full[\"max_64_m\"], \"pass\": r[\"top1_differs\"] == 0 and r[\"max_six_m\"] <= 1e-3}\n"),
    ("    for p in sorted(seg.glob(\"START_*.json\")):\n        got = json.loads(p.read_text())[\"code\"]\n", "    hosts = set()\n    for p in sorted(seg.glob(\"START_*.json\")):\n        hosts.add(json.loads(p.read_text()).get(\"host\"))\n        got = json.loads(p.read_text())[\"code\"]\n"),
    ("    for k in range(lo, hi):\n        item, meta = items[k], items[k][\"meta\"]\n", "    r_lines = []\n    for k in range(lo, hi):\n        item, meta = items[k], items[k][\"meta\"]\n"),
    ("        if not r_passes(r):\n            raise Bad(\"R: window %s (ordinal %d) %s\" % (meta[\"window_id\"], k, json.dumps(r, sort_keys=True)))\n",
     "        if r[\"top1_differs\"]:\n            raise Bad(\"R: Top-1 of window %s (ordinal %d) %s\" % (meta[\"window_id\"], k, json.dumps(r, sort_keys=True)))\n        r_lines.append(r_line(k, meta, a1, s0, r))\n"
     "    atomic(seg / \"R_WINDOWS.jsonl\", \"\".join(json.dumps(x, sort_keys=True) + \"\\n\" for x in r_lines))\n"
     "    worst.update({\"windows_not_passed\": sum(not x[\"pass\"] for x in r_lines), \"windows_above_1e-4\": sum(x[\"above_1e-4\"] for x in r_lines), \"last_batch_rows_not_passed\": sum(x[\"last_batch_rows\"] for x in r_lines if not x[\"pass\"]),\n"
     "                  \"max_full_batches_six_m\": max([x[\"full_batches_max_six_m\"] for x in r_lines], default=0.0)})\n"),
    ("\"checkpoint_sha256\": refs, \"totals\": tot, \"R\": worst,\n", "\"checkpoint_sha256\": refs, \"hosts\": sorted(map(str, hosts)), \"totals\": tot, \"R\": worst, \"R_registered\": \"PASS\" if not worst[\"windows_not_passed\"] else \"NOT_PASSED\",\n"),
])
