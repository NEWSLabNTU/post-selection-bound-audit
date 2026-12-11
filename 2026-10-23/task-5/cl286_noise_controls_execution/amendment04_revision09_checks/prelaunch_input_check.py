"""Verify the subsequently supplied CL523/CL531 authority files before their work."""
from pathlib import Path
import hashlib,json,time
C=Path(__file__).resolve().parent;W=C.parent.parent;R=C/'records'
items={
 'cl523_cl286_prelaunch/PROMPT_CL286_PRELAUNCH_CLOSURE.md':'1c7c9988823116ff89c7182870043ae244ac4d854c9efe702bb444553546ecd4',
 'cl531_cl286_full_read/PROMPT_CL286_PRELAUNCH_CLOSURE_SUPPLEMENT_01.md':'be0d9636fc7d62e9e6508b2a6305905ba6aa084b199c577988adce42574a9ca0',
 'cl523_cl286_prelaunch/WALK_CL286_20261122.md':'e0ba5c03f16e4e24e21f9a91fc41228f5148ff6a95475bef408751660f94ff3b',
 'cl523_cl286_prelaunch/EVIDENCE_CL286_20261122.md':'8c4876bbdacd41a38271a8afcfc3ef509244de4c49830497fa1652e268de522e'
}
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def save(name,value):
 with (R/name).open('x',encoding='utf-8') as stream:json.dump(value,stream,indent=2)
before=sha(__file__);save('prelaunch_input.before.json',dict(at=time.time(),script_sha256=before))
rows=[dict(path=str(W/name),expected=expected,actual=sha(W/name)) for name,expected in items.items()]
for row in rows:row['equal']=row['expected']==row['actual']
save('PRELAUNCH_INPUT_SHA256.json',dict(comparisons=rows))
ok=all(row['equal'] for row in rows)
save('prelaunch_input.after.json',dict(at=time.time(),rc=0 if ok else 1,script_sha256=sha(__file__),unchanged=before==sha(__file__)))
assert ok and before==sha(__file__),rows
print(json.dumps(dict(matched=len(rows),total=len(rows),script_unchanged=True)))
