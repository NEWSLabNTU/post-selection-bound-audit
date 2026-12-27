"""Build the review package (QUESTION.md + request.json + BUILD_MANIFEST.json) into a NEW folder.
Usage: build_package.py T5 OUTDIR
Sources: the registration page (D1) and the five full texts named by the dispatch; excerpts of
every other file that a D1 claim row binds by line. Refuses to write into an existing folder."""
import pathlib, re, sys, json, hashlib

T5 = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(sys.argv[2])
FULL = [
    ("D1", "registration page", r"T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md", "275fcb6611548dd9ed81251b08afa6060ddb9e9c09d5f5fb9e5d81ccc4d802ed"),
    ("D2", "MTR replication plan v2 (contains Annex W)", r"T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md", "291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"),
    ("D3", "projection-sign addendum v0.10", r"T5\cl486_projection_sign_v0_4\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md", "3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b"),
    ("D4", "WOMD analysis contract r3 (rows K4 and K5)", r"T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md", "e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd"),
    ("D5", "reader amendment 02 r5", r"T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md", "3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1"),
    ("D6", "Amendment 03 (Wayformer nuPlan) r10", r"T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md", "6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301"),
]
SHARED_FOLDER = "cl993_ndpnet_densetnt_seed08_ledger_criticalpath"
SERVER = re.compile(r"(?<![\w:/.\]\)])/(?:home|tmp\d*|mnt|data\d*|root|srv|opt|media|scratch|var|usr)(?:/[^\s|`'\"(),;\[\]<>]*[^\s|`'\"(),;\[\]<>.:])?")
DENSE = re.compile(r"densetnt|\bdense\b|\bS6\b", re.I)
FOLDERTOK = re.compile(r"[\w\\/.-]*(?:_densetnt|densetnt_|dense_)[\w\\/.-]*", re.I)
NUMBER = re.compile(r"(?<![A-Za-z\d])\d")

HEADER = """# Review request: one registration page and the documents it cites

Please answer the two questions below, using only the materials in this message.

1. Is there any sentence on the page that contradicts the source it cites? Quote the sentence and the source line.
2. Under Annex W, the projection–sign addendum v0.10, contract rows K4 and K5, and reader amendment 02 r5: is there a registered element that the page should state and does not? Name the element, its source line and why it applies here.

Then list which materials, if any, you would still need in order to answer these two questions.

## How the materials are given

- "The page" is document D1. Its bracketed tags such as [C08] or [N02] refer to rows of the claims block at the end of D1. A row "Cnn | line | FILE | n | contains "TEXT"" states that line n of FILE contains TEXT. A "value" row reads a number from line n of FILE with the regular expression given. A "ruling" row binds a line of a record of the owner's words. A "sha" row binds a whole file by its SHA-256. "nocode" and "nonvalue" rows are the writer's own explanations. FILE paths start at T5, the project folder on the writer's workstation.
- Documents D1 to D6 are given in full. Every line carries its line number in that file, then " | ", then the line itself.
- Paths on the remote servers have been replaced by "[server path]". Nothing else in D1 to D6 has been changed.
- For each other file that a claim row of D1 binds by line, an excerpt gives the bound line and up to two lines before and after it, in the same numbered form. Some excerpts give the bound line alone.
- Files that a claim row of D1 binds only by SHA-256 are listed at the end by name and digest, followed by any file whose bound line is not included. Their content is not included.

## Materials
"""

def sha(b): return hashlib.sha256(b).hexdigest()
def src(rel): return T5 / rel[3:]
def lines_of(b):
    t = b.decode("utf-8")
    L = t.split("\n")
    if L and L[-1] == "": L = L[:-1]
    L = [s[:-1] if s.endswith("\r") else s for s in L]
    assert not any("\r" in s for s in L), "carriage return inside a line"
    return L
def numbered(n, s): return f"{n:>4} | {SERVER.sub('[server path]', s)}"
def dense_line(s): return bool(DENSE.search(FOLDERTOK.sub(" ", s)))

def main():
    assert not OUT.exists(), "output folder exists"
    full_paths = {p for _, _, p, _ in FULL}
    out = [HEADER]
    man = dict(full=[], excerpts=[], sha_only=[])
    reg_lines = None
    for did, title, rel, want in FULL:
        b = src(rel).read_bytes(); got = sha(b)
        assert got == want, (did, got)
        L = lines_of(b)
        if did == "D1": reg_lines = L
        out.append(f"===== {did} BEGIN: {title} | {rel} | SHA-256 {got} | {len(L)} lines =====")
        out += [numbered(i, s) for i, s in enumerate(L, 1)]
        out.append(f"===== {did} END =====")
        out.append("")
        man["full"].append(dict(id=did, path=rel, sha=got, lines=len(L), server_paths=sum(len(SERVER.findall(s)) for s in L)))
    a = reg_lines.index("```claims"); z = reg_lines.index("```", a + 1)
    rows = [r.split(" | ") for r in reg_lines[a + 1:z]]
    k = 0; shaonly = []; withheld = []
    for r in rows:
        cid, kind = r[0], r[1]
        if kind in ("nocode", "nonvalue"): continue
        rel = r[2]
        if rel in full_paths: continue
        if kind == "sha":
            shaonly.append((cid, rel, r[3])); continue
        assert kind in ("line", "value", "ruling"), r
        n = int(r[3]); b = src(rel).read_bytes(); L = lines_of(b)
        comps = [c for c in rel.lower().split("\\") if c != SHARED_FOLDER.lower()]
        scope = any("dense" in c for c in comps)
        mixed = "densetnt" in b.decode("utf-8").lower()
        bound = L[n - 1]
        if NUMBER.search(bound) and (scope or dense_line(bound)):
            withheld.append((cid, rel, n)); continue
        lo, hi = max(1, n - 2), min(len(L), n + 2)
        ctx = [i for i in range(lo, hi + 1) if i != n]
        dropped = [i for i in ctx if NUMBER.search(L[i - 1]) and (scope or mixed or dense_line(L[i - 1]))]
        show = [n] if dropped else list(range(lo, hi + 1))
        k += 1; eid = f"E{k:02d}"
        out.append(f"===== {eid} BEGIN: claim {cid} of D1 | {rel} | SHA-256 {sha(b)} | bound line {n} =====")
        out += [numbered(i, L[i - 1]) for i in show]
        out.append(f"===== {eid} END =====")
        out.append("")
        man["excerpts"].append(dict(id=eid, claim=cid, path=rel, sha=sha(b), bound=n, shown=show, bound_only=bool(dropped), dense_scope=scope, file_mentions_densetnt=mixed))
    out.append("===== Files bound by SHA-256 only (content not included) =====")
    for cid, rel, h in shaonly:
        out.append(f"{cid} | {rel} | {h}")
        man["sha_only"].append(dict(claim=cid, path=rel, sha=h))
    out.append("===== Files bound by line whose bound line is not included =====")
    for cid, rel, n in withheld:
        out.append(f"{cid} | {rel} | line {n}")
    man["withheld"] = [dict(claim=c, path=r, line=n) for c, r, n in withheld]
    out.append("===== END OF MATERIALS =====")
    text = "\n".join(out) + "\n"
    OUT.mkdir(parents=True)
    q = text.encode("utf-8")
    req = dict(model="gpt-6.3-astra", reasoning=dict(effort="max"), max_output_tokens=100000, background=True, input=text)
    rj = json.dumps(req, ensure_ascii=False).encode("utf-8")
    for name, data in (("QUESTION.md", q), ("request.json", rj)):
        with (OUT / name).open("xb") as f: f.write(data)
    man.update(question_sha=sha(q), question_bytes=len(q), request_sha=sha(rj))
    with (OUT / "BUILD_MANIFEST.json").open("x", encoding="utf-8") as f: json.dump(man, f, ensure_ascii=False, indent=1)
    print("excerpts", k, "sha_only", len(shaonly), "bound_only", sum(e["bound_only"] for e in man["excerpts"]))
    print("QUESTION.md", man["question_sha"], len(q)); print("request.json", man["request_sha"])

main()
