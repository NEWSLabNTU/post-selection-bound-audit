"""CL1118 M-1 to M-5: rebuilds every fact of the delivery from the raw outputs records/ssh{241,139,133}_02_facts.txt and ssh241_03_inputs_rest.txt, compares them with
the list I delivered (MTR_WOMD_FORMAL_LEDGERS_20261213.tsv), and writes the fact table, the shard headers and a check output. usage: python -B m1_m5_check_r1.py FACTS.tsv HEADERS.json OUT.txt"""
import csv, hashlib, json, re, sys
from pathlib import Path
I = Path(__file__).resolve().parent.parent; E = I.parent; R = I / "records"; out = []; tsv = []
def say(s): out.append(s); print(s)
def ok(c, s): say(("SAME " if c else "DIFFERENT ") + s); return c
rec = {"241": "ssh241_02_facts.txt", "139": "ssh139_02_facts.txt", "133": "ssh133_02_facts.txt"}
F, S, L, O, H, FO, IN, ROW, SUM, SHAF = {}, {}, {}, {}, {}, {}, {}, {}, {}, {}
for h, n in rec.items():
    T = (R / n).read_text(encoding="utf-8").splitlines(); assert "FACTS_RC 0" in T
    for l in T:
        w = l.split(" ")
        if w[0] == "FILE": F[w[1], w[2]] = None if w[3] == "ABSENT" else json.loads(" ".join(w[3:])); tsv.append((h, w[1], w[2], "" if w[3] == "ABSENT" else F[w[1], w[2]]["bytes"], w[3] if w[3] == "ABSENT" else F[w[1], w[2]]["sha256"], n))
        if w[0] == "FOLDER" or w[0] == "INPUT_FOLDER": FO[w[1]] = (h, w[2])
        if w[0] in ("SHARDS", "INPUT_W"): S[w[1]] = json.loads(l.split(" ", 2)[2].split("} ")[0].rstrip("}") + "}")
        if w[0] == "LEDGER": L[w[1]] = json.loads(" ".join(w[3:]))
        if w[0] == "WINDOW_ORDER": O[w[1]] = w[2]
        if w[0] == "SHARD_HEAD": H[w[1]] = json.loads(" ".join(w[2:]))
        if w[0] == "SHARD_ROW": ROW[w[1]] = json.loads(" ".join(w[2:]))
        if w[0] == "INPUT_LIST": IN[w[1]] = json.loads(" ".join(w[2:]))
        if w[0] == "INPUT_SHA": m = re.match(r"INPUT_SHA \S+ (\{.*?\}) from (\S+) to (\S+)", l); SUM[w[1]] = (json.loads(m.group(1)), m.group(2), m.group(3))
        if w[0] == "SHA": SHAF[h, w[1].split("/")[-1]] = json.loads(" ".join(w[2:]))["sha256"]
C = {p.name.split("__", 1)[1]: json.loads(p.read_bytes()) for p in (I / "copies").iterdir() if p.suffix == ".json"}
FOUR = ["LEDGER.jsonl", "HEADER.json", "READBACK.json", "RUN_IDENTITY.json"]
# M-1
for x in csv.DictReader(open(E / "mtr_133_gap_20261211/reserve_cl1067/MTR_WOMD_FORMAL_LEDGERS_20261213.tsv", encoding="utf-8"), delimiter="\t"):
    s = "s" + x["seed"][-2:]; t = s + "_formal"; n = sum(F[t, f]["sha256"] == x[f + "_sha256"] for f in FOUR); assert FO[t] == (x["host"], x["folder"])
    ok(n == 4, "M1 %s on %s: four files in place, %d of 4 digests equal the delivered list" % (s[1:], x["host"], n)); l = L[t]
    ok(S[t]["entries"] == l["rows"] == l["distinct_windows"] == 5858 and not l["rows_without_file"] and not l["files_without_row"] and not S[t]["not_npz"] and l["actions"] == 3150786, "M1 %s shards %d, bytes %d, ledger rows %d, actions %d, no missing and no extra shard" % (s[1:], S[t]["entries"], S[t]["bytes"], l["rows"], l["actions"]))
ok(len({O[t] for t in ("s06_formal", "s07_formal", "s08_formal", "s06_certificate", "s07_certificate", "s06_inputs", "s0708_inputs_139")}) == 1, "M1 window order of three formal ledgers, two certificates and both input lists " + O["s06_formal"])
# M-2
sig = lambda t, skip=(): [(m["name"], m["dtype"], tuple(m["shape"]), m["fortran_order"], m["stored"]) for m in H[t]["members"] if m["name"] not in skip]
ok(sig("s06_formal") == sig("s07_formal") == sig("s08_formal"), "M2 field names, dtypes and shapes of the same window in the three formal ledgers: %d fields" % len(sig("s06_formal")))
ok(len({json.dumps(H[t]["side_json_keys"], sort_keys=True) for t in ("s06_formal", "s07_formal", "s08_formal")}) == 1, "M2 side_json key names and value types in the three formal ledgers: %d keys" % len(H["s06_formal"]["side_json_keys"]))
ok(sig("s07_formal", ("side_json",)) == sig("s07_certificate", ("side_json",)) == sig("s06_certificate", ("side_json",)) == sig("s08_certificate_A", ("side_json",)), "M2 certificate fields beside side_json equal the formal ones for the same window")
for t in ("s06_formal", "s07_formal", "s08_formal"): assert H[t]["equals_ledger_row"] and ROW[t]["window_id"] == ROW["s06_formal"]["window_id"]; say("M2 %s window %s shard %s bytes %d equals its ledger row" % (t[1:3], ROW[t]["window_id"], H[t]["sha256"], H[t]["bytes"]))
for m in H["s06_formal"]["members"]: say("M2 FIELD %s %s %s" % (m["name"], m["dtype"], m["shape"]))
for t in ("noise_n1", "noise_n1b", "noise_n2"): assert H[t]["equals_ledger_row"]; say("M2 NOISE %s rows_of_window %d windows_in_segment %d: %s" % (t[6:], ROW[t]["n_rows"], L[t]["rows"], "; ".join("%s %s %s" % (m["name"], m["dtype"], m["shape"]) for m in H[t]["members"])))
vs = {C[t + "_formal__HEADER.json"]["version"] for t in ("s06", "s07", "s08")}; ok(len(vs) == 1, "M2 ledger version of the three seeds " + "/".join(sorted(vs)))
common = [f for f in C["s06_formal__HEADER.json"]["code"] if all(C[t + "_formal__HEADER.json"]["code"].get(f) == C["s06_formal__HEADER.json"]["code"][f] for t in ("s07", "s08"))]; say("M2 code files with one digest in the three seeds: " + ", ".join(common))
# M-3
a, b = L["s08_certificate_A"], L["s08_certificate_B"]; ha, hb, ra, rb = (C["s08_certificate_%s__%s.json" % (p, n)] for n in ("HEADER", "RUN_IDENTITY") for p in "AB")
strip = lambda o: {k: v for k, v in o.items() if k not in ("host", "part", "started_utc", "model")} | {"model": {k: v for k, v in o["model"].items() if k != "checkpoint"}} if sys.version_info >= (3, 9) else None
ok(strip(ha) == strip(hb), "M3 part headers equal in everything but the checkpoint path"); ok(strip(ra) == strip(rb), "M3 part run identities equal in everything but host, part, start time and checkpoint path")
ok(a["contiguous"] and b["contiguous"] and a["ordinal_min"] == 0 and b["ordinal_max"] == 5857 and a["ordinal_max"] < b["ordinal_min"] == 3645, "M3 part A covers 0 to %d so far (its end is 3644), part B covers %d to %d, no overlap" % (a["ordinal_max"], b["ordinal_min"], b["ordinal_max"]))
ok(a["actions"] + b["actions"] < 3150786 and b["actions"] == 1118911, "M3 actions A %d so far of %d, B %d; windows B %d" % (a["actions"], 3150786 - b["actions"], b["actions"], b["rows"]))
ok(all(F["s08_certificate_B", f]["sha256"] == F["s08_part_B_nas", f]["sha256"] for f in ("HEADER.json", "RUN_IDENTITY.json", "SHA256SUMS.txt", "PART_PROGRESS.jsonl")) and S["s08_part_B_nas"] == S["s08_certificate_B"] and O["s08_part_B_nas"] == O["s08_certificate_B"], "M3 part B on the NAS: four files, shard count %d and bytes %d equal those on 133" % (S["s08_part_B_nas"]["entries"], S["s08_part_B_nas"]["bytes"]))
ok(all(SHAF["139", f] == SHAF["133", f] == ra["launch_code"][f] == rb["launch_code"][f] for f in ("production_s08.py", "s08_parts.py")), "M3 production_s08.py %s and s08_parts.py %s on both hosts and in both run identities" % (SHAF["139", "production_s08.py"], SHAF["139", "s08_parts.py"]))
m = C["s06_certificate__MERGE.json"]; r = [p["range_zero_based"] for p in m["parts"]]; ok(r[0][0] == 0 and r[-1][1] == 5858 and all(x[1] == y[0] for x, y in zip(r, r[1:])) and sum(p["actions"] for p in m["parts"]) == 3150786, "M3 seed 06 joined certificate: %d parts, contiguous 0 to 5858, actions add to 3150786" % len(r))
# M-4
for t, seeds in (("s06_inputs", ("s06",)), ("s0708_inputs_139", ("s07", "s08"))):
    i, s, b = (F[t, f]["sha256"] for f in ("INPUT.json", "SELECTION.json", "BUILD_RECEIPT.json")); B = C[t + "__BUILD_RECEIPT.json"]
    ok((B["input_manifest_sha256"], B["selection_sha256"]) == (i, s), "M4 %s: INPUT.json %s and SELECTION.json %s equal the build receipt %s" % (FO[t][0], i[:8], s[:8], b[:8]))
    ok(all(C[x + "_formal__RUN_IDENTITY.json"]["input_sha256"] == i == C[x + "_formal__HEADER.json"]["cache_header_sha256"] and C[x + "_formal__RUN_IDENTITY.json"]["selection_sha256"] == s for x in seeds), "M4 %s: both digests equal the run identity and header of seed %s" % (FO[t][0], " and ".join(x[1:] for x in seeds)))
    ok(S[t]["entries"] == IN[t]["windows"] == 5858 and not IN[t]["missing_files"] and not IN[t]["extra_files"] and IN[t]["same_order_and_digest_as_selection"], "M4 %s: %d window files, %d bytes, none missing, none extra, same order and digests as SELECTION.json" % (FO[t][0], S[t]["entries"], S[t]["bytes"]))
ok(all(ra[k] == rb[k] == C["s08_formal__RUN_IDENTITY.json"][k] for k in ("input_sha256", "selection_sha256")), "M4 both certificate parts of seed 08 name the same INPUT.json and SELECTION.json")
q = re.search(r"INPUT_SHA_REST (\{.*?\}) from (\S+) to (\S+)", (R / "ssh241_03_inputs_rest.txt").read_text(encoding="utf-8")); q = (json.loads(q.group(1)), q.group(2), q.group(3)); z = SUM["s06_inputs"]
ok(z[0]["checked"] == q[0]["first"] and z[0]["checked"] + q[0]["checked"] == 5858 and z[0]["differing"] == q[0]["differing"] == 0 and z[0]["bytes"] + q[0]["bytes"] == S["s06_inputs"]["bytes"], "M4 241: all 5858 window files hashed (%d, then %d), 0 differ; %s to %s and %s to %s" % (z[0]["checked"], q[0]["checked"], z[1][11:19], z[2][11:19], q[1][11:19], q[2][11:19]))
z = SUM["s0708_inputs_139"]; ok(z[0]["checked"] == 5858 and z[0]["differing"] == 0 and z[0]["bytes"] == S["s0708_inputs_139"]["bytes"], "M4 139: all 5858 window files hashed, 0 differ; %s to %s (clock of 139)" % (z[1][11:19], z[2][11:19]))
say("M4 source of the natives and map: 0.h5 %s, its receipt %s (from BUILD_RECEIPT.json, not opened)" % (C["s06_inputs__BUILD_RECEIPT.json"]["h5_sha256"], C["s06_inputs__BUILD_RECEIPT.json"]["h5_receipt_sha256"]))
# M-5
pr = E / "label_free_throughput_20261206/nuplan/deploy_1/tree/label_free_entry/work/editor.py"; ok(hashlib.sha256(pr.read_bytes()).hexdigest() == C["s06_formal__HEADER.json"]["code"]["editor.py"], "M5 editor.py on the PC is the file named in the three headers")
d = 3150786 - 2996460 - 5858; ok(d > 0, "M5 actions 3150786 = 5858 native + %d deletions + 2996460 replacements; an order ledger would need %d forwards per seed" % (d, d))
# the filled seed-08 program and the seed-07 program on the PC
h = C["s08_formal__HEADER.json"]; s = (E / "mtr08_ledgers_139_20261211/s08_r2/womd_production_s08_r2_TEMPLATE.py").read_bytes()
for k, v in (("__ATTEMPT__", h["model"]["run_identity"].rsplit("-", 1)[1]), ("__RUN_SHA__", h["model"]["run_config_sha256"]), ("__CKPT_SHA__", h["model"]["checkpoint_sha256"]), ("__CKPT_NAME__", h["model"]["checkpoint"].rsplit("/", 1)[1][:-len(".replica")]), ("__SOURCE_RECEIPT__", re.search(r'"source_receipt": ?"([^"]*)"', (I / "copies/139__s08_formal__RUN_IDENTITY.json").read_text(encoding="utf-8")).group(1))): s = s.replace(k.encode(), v.encode())
if ok(hashlib.sha256(s).hexdigest() == h["code"]["production_s08.py"], "M1 the seed-08 program filled from the template on the PC has the digest in the header") and not (I / "copies/production_s08.py").exists(): (I / "copies/production_s08.py").write_bytes(s)
p7 = E / "label_free_throughput_20261206/womd/tools/womd_production_s07_139_20261210.py"; ok(hashlib.sha256(p7.read_bytes()).hexdigest() == C["s07_formal__HEADER.json"]["code"]["production_s07.py"], "M1 the seed-07 program on the PC has the digest in the header")
n = sum(l.startswith("DIFFERENT") for l in out); say("TOTAL checks %d, different %d" % (sum(l.startswith(("SAME", "DIFFERENT")) for l in out), n))
with open(sys.argv[1], "x", encoding="utf-8", newline="\n") as f: f.write("host\troot\tfile\tbytes\tsha256\trecord\n" + "".join("\t".join((r[0], FO[r[1]][1], r[2], str(r[3]), r[4], r[5])) + "\n" for r in tsv) + "".join("%s\t%s\tw/ (%d files)\t%d\t\t%s\n" % (FO[t][0], FO[t][1], S[t]["entries"], S[t]["bytes"], rec[FO[t][0]]) for t in S))
with open(sys.argv[2], "x", encoding="utf-8", newline="\n") as f: json.dump({t: dict(H[t], row={k: v for k, v in ROW.get(t, {}).items()}) for t in H}, f, indent=1, sort_keys=True); f.write("\n")
with open(sys.argv[3], "x", encoding="utf-8", newline="\n") as f: f.write("\n".join(out) + "\n")
