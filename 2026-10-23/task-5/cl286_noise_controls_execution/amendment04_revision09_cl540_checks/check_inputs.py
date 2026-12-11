"""Verify CL540 before executing its authorized work; immutable new records."""
from pathlib import Path
import hashlib,json,time
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent;W=B.parent
R.mkdir()
expected={
 W/'cl540_cl286_rev09_prereview/RULING_CL286_REVISION_09_PRE_REVIEW_AND_P4.md':'5688931d6e56a9b589435b0be1017537d06be0a780d8aae5b998e1ec48258f63',
 W/'cl535_cl286_revision09/PROMPT_CL286_REVISION_09_RAW_GAINS.md':'83f47164aa93e097071182351ad628b958df5820cbae848750c46b5b00dd3c13',
 B/'REPORT_CL286_AMENDMENT_04_REVISION_09_PRE_REVIEW.md':'c6ad243f7a5bd9be408758419513ceb55a6b17fd4ed8631980ed0be948f11658',
 B/'amendment04_revision09_checks/ACCEPTANCE.json':'effb63b97182bab759bbc9e585f381ec77a1fa10945ce3a1705624b4c91220bc'
}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
before=sha(Path(__file__));rows=[]
for p,want in expected.items():
    got=sha(p);rows.append(dict(path=str(p),expected=want,actual=got,equal=got==want))
    if got!=want:break
after=sha(Path(__file__))
out=dict(at=time.time(),script_before=before,script_after=after,script_unchanged=before==after,files=rows)
with (R/'INPUT_SHA256.json').open('x',encoding='utf-8') as f:json.dump(out,f,indent=2)
print(json.dumps(out,indent=2))
assert len(rows)==len(expected) and all(row['equal'] for row in rows) and before==after
