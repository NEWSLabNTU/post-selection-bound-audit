"""Independently read back CL842's deliverables; never run a release command."""
import hashlib
import json
import sys
from pathlib import Path


out = Path(__file__).resolve().parent
base = out.parent
candidate = base / "amendment04_revision11_candidate"
historical = base / "amendment04_revision09_cl540_prelaunch"
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def check(label, observed, expected):
    print(json.dumps(dict(check=label, observed=observed, expected=expected)), flush=True)
    if observed != expected:
        raise ValueError(label)

def entries(path):
    rows = [line.split(None, 1) for line in path.read_text(encoding="utf-8-sig").splitlines() if line.strip()]
    result = {name.replace(chr(92), "/"): value for value, name in rows}
    check(path.name + " unique entries", len(result), len(rows))
    return result

old_doc = base / "RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md"
draft = base / "RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md"
check("baseline draft", sha(old_doc), "880332177c1c29cf82dad426b1245116b253f1e4107dc7a2489c757863edaec0")
old = json.loads((historical / "SOURCE_REVIEW_CANDIDATE_REV09_R1.json").read_bytes())["deployed_sources"]
snapshot = out / sys.argv[1]
frozen = json.loads(snapshot.read_bytes())
members = frozen["deployed_sources"]
check("candidate identity", frozen["candidate_task_root"], str(candidate))
check("member names", sorted(members), sorted(old))
check("release member count", len(members), 16)
check("changed release digest", [name for name in members if old[name] != members[name]], ["amendment04/cl286_truth.py"])
source_manifest = entries(candidate / "CANDIDATE_SHA256SUMS_RELEASE.txt")
previous = entries(candidate / "CANDIDATE_SHA256SUMS_F3.txt")
code = {"amendment04/" + name: pin for name, pin in previous.items()}
authority = {name: pin for name, pin in old.items() if name.startswith("amendment04_authority/")}
check("complete manifest", source_manifest, code | authority)
for name, pin in source_manifest.items():
    check(name, sha(candidate / name), pin)
for name, pin in members.items():
    check("snapshot " + name, pin, source_manifest[name])
draft_bytes = draft.read_bytes()
b3 = (base.parent / "cl817_cl286_release_b3_p6/SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r5.md").read_bytes()
section = b3[b3.index(b"## 1 "):b3.index(b"## 4 ")].rstrip(b"\r\n")
check("verbatim B3 sections", draft_bytes.replace(b"\r\n", b"\n").count(section.replace(b"\r\n", b"\n")), 1)
for key in ["CL286_MODE_PREFLIGHT", "CL286_MODE_TRUTH", "CL286_MODE_ATTACH", "CL286_MODE_CONTINUE"]:
    def command(path):
        lines = path.read_bytes().splitlines()
        return lines[lines.index(b"# " + key.encode()) + 1]
    check(key, command(draft).decode(), command(old_doc).decode())
