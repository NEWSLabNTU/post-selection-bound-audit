"""Offline comparisons of supplied text and identities. No candidate import."""
import ast
import difflib
import json
import re
from pathlib import Path
from step0 import check, digest, dispatch, here, root


def refs(p):
    return {k: (root / n, h) for k, n, h in re.findall(
        r"^(C\d+) \| sha \| T5\\([^|]+?) \| ([0-9a-f]{64})", p.read_text(encoding="utf-8-sig"), re.M)}


def source(p):
    return p.read_text(encoding="utf-8-sig")


def governing(parent, ids, prefix):
    entries = refs(parent)
    for num in ids:
        key = f"C{num:02d}"
        path, want = entries[key]
        check(f"{prefix}-{key} {path.relative_to(root)}", digest(path), want)
        lines = source(path).splitlines()
        with (here / "records" / ("repeat-" + prefix + "-" + key + ".txt")).open("x", encoding="utf-8") as f:
            for i, line in enumerate(lines, 1):
                print(f"{i:4} {line}", file=f)


cur = refs(dispatch)
p = {int(k[1:]): v[0] for k, v in cur.items()}
governing(p[3], [4, 7, 8, 19], "835")
d825 = refs(p[3])["C19"][0]
governing(d825, [2, 7, 8, 9, 10, 25], "825")
d819 = refs(d825)["C25"][0]
governing(d819, [5, *range(15, 38)], "819")
draft, old = source(p[12]).splitlines(), source(p[13]).splitlines()
diff = source(p[14]).splitlines()
check("diff headers", diff[:2], ["--- "+p[13].name, "+++ "+p[12].name])
i, a, b = 2, 0, 0
while i < len(diff):
    hit = re.fullmatch(r"@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", diff[i])
    a0, an, b0, bn = [int(x if x is not None else 1) for x in hit.groups()]
    a0 -= int(an != 0)
    b0 -= int(bn != 0)
    check("unchanged interval "+str((a,b,a0,b0)), old[a:a0] == draft[b:b0], True)
    i += 1
    removed, added = [], []
    while i < len(diff) and not diff[i].startswith("@@"):
        target = {"-":removed, "+":added}[diff[i][0]]
        target.append(diff[i][1:])
        i += 1
    check("removed range "+str((a0,an)), removed == old[a0:a0+an] and len(removed)==an, True)
    check("added range "+str((b0,bn)), added == draft[b0:b0+bn] and len(added)==bn, True)
    a, b = a0+an, b0+bn
check("unchanged tail", old[a:]==draft[b:], True)
print("hunks", *[s for s in diff if s.startswith("@@")], sep="\n")
check("B3 insertion", draft[30:89] == source(p[19]).splitlines()[5:64], True)
snap = json.loads(source(p[16]))
inv = {name: h for h, name in (line.split(maxsplit=1) for line in source(p[17]).splitlines())}
table = dict(re.findall(r"^\| `([^`]+)` \| `([0-9a-f]{64})` \|", "\n".join(draft), re.M))
deployed = {k: v for k, v in inv.items() if "/tests/" not in k}
check("inventory minus tests == snapshot == draft", deployed == snap["deployed_sources"] == table, True)
print("inventory, sources, generated manifest, tar", len(inv), len(table), 1, len(table)+1)
for key in ("builder", "verifier"):
    num = {"builder":20, "verifier":21}[key]
    check(key, digest(p[num]), snap[key+"_script_sha256"])
for n in (11,12,105,107,109,146,147,568,576,578,580,582,597):
    print("command or pin", n, draft[n-1])
for n in (576,578,580,582):
    check("inherited controller "+str(n), draft[n-1], old[n-70])
cfg = json.loads(source(p[31]))
for n in (576,578,580,582):
    check("configured interpreter and remote bindings "+str(n), cfg["desktop"]["python"] in draft[n-1] and cfg["launch"]["work"]+"/BINDINGS_CL286_TRUTH_v3.json" in draft[n-1], True)
req = ast.parse(source(p[25]))
fn = ast.parse(source(p[24]))
plan = json.loads(source(p[26]))
check("request prefix AST", [ast.dump(s) for s in req.body[:-1]], [ast.dump(s) for s in fn.body])
check("request entry", req.body[-1].value.func.id, "main")
check("embedded request arguments", ast.literal_eval(req.body[-1].value.args[0]), plan["seeds"])
check("plan binds exact executable", digest(p[25]), plan["request_sha256"])
for row in plan["seeds"]:
    check("windows SHA "+row["seed"], row["sha"], cfg["input_sha256"][row["seed"]]["windows"])
archive = [json.loads(s) for s in source(p[27]).splitlines()]
for row in plan["seeds"]:
    keys = [a["check"] for a in archive if a["seed"] == row["seed"]]
    print(row["seed"], "archived rows", len(keys), "distinct", len(set(keys)), keys)
print("stdout rows", len(archive), "with observed==expected", sum(v["observed"]==v["expected"] for v in archive))
