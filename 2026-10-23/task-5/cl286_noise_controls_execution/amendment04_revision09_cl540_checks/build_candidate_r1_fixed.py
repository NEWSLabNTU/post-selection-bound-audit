"""CL540 2.2: copy revision09, change only controller line208; preserve all predecessors."""
from pathlib import Path
import difflib,hashlib,json,time
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent
OLD=B/'amendment04_revision09_candidate';NEW=B/'amendment04_revision09_candidate_r1'
def sha(b):return hashlib.sha256(b).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
before=sha(Path(__file__).read_bytes());save('candidate_r1_fixed.before.json',dict(at=time.time(),script_sha256=before))
reference=json.loads((B/'amendment04_revision09_checks/records/build.after.json').read_bytes())['files']
source={p.relative_to(OLD).as_posix():p.read_bytes() for p in OLD.rglob('*') if p.is_file()}
assert source.keys()==reference.keys()
for rel,body in source.items():assert sha(body)==reference[rel],rel
name='amendment04/cl286_controller.py';old=source[name]
needle="else '\u672a\u5199\u6210\uff1b\u539f\u56e0\uff1a' + str(r.get('raw_gains', {}).get('reason', '\u672a\u8bb0\u5f55'))"
replacement="else ('\u672a\u5c1d\u8bd5\uff08\u89d2\u8272\u672a\u5b8c\u6210\u6216\u7ea6\u7b80\u7ed3\u679c\u672a\u843d\u76d8\uff09' if 'raw_gains' not in r else '\u672a\u5199\u6210\uff1b\u539f\u56e0\uff1a' + str(r['raw_gains'].get('reason', '\u672a\u8bb0\u5f55')))"
assert old.count(needle.encode())==1
new=old.replace(needle.encode(),replacement.encode());compile(new,name,'exec')
oldlines,newlines=old.splitlines(),new.splitlines();changed=[i+1 for i,(a,b) in enumerate(zip(oldlines,newlines)) if a!=b]
assert len(oldlines)==len(newlines) and changed==[208],changed
source[name]=new
assert not NEW.exists()
for rel,body in source.items():
    target=NEW/rel;target.parent.mkdir(parents=True,exist_ok=True)
    with target.open('xb') as f:f.write(body)
with (R/'candidate_r1_fixed_vs_rev09.diff').open('x',encoding='utf-8',newline='') as f:f.write(''.join(difflib.unified_diff(old.decode().splitlines(True),new.decode().splitlines(True),fromfile='revision09/'+name,tofile='revision09_r1/'+name)))
after=sha(Path(__file__).read_bytes())
save('candidate_r1_fixed.after.json',dict(at=time.time(),script_sha256=after,script_unchanged=before==after,changed_lines=changed,files={rel:dict(old=reference[rel],new=sha(body),unchanged=reference[rel]==sha(body)) for rel,body in source.items()}))
assert before==after
print(json.dumps(dict(candidate=str(NEW),changed_lines=changed,controller_sha256=sha(new),unchanged_other_files=len(source)-1)))
