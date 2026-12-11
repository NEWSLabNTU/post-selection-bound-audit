"""Find only this task's recorded rehearsal roots, then save a read-only query."""
from pathlib import Path
import hashlib,json,re,time
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent
reports=sorted(B.glob('REPORT_CL286_AMENDMENT_04_REVISION_0[567]*.md'))
roots={'/home/thsxw/cl131/cl286_noise_controls_execution'};sources=[]
for path in reports:
    text=path.read_text(encoding='utf-8');found=sorted(set(re.findall(r'/home/thsxw/cl131/cl286_rehearsal241_[0-9]+',text)))
    roots.update(found);sources.append(dict(path=str(path),sha256=hashlib.sha256(path.read_bytes()).hexdigest(),roots=found))
target=C/'p13_remote_query.py';prefix='ROOTS='+repr(sorted(roots))+'\n'
with target.open('x',encoding='utf-8',newline='\n') as f:f.write(prefix+(C/'p13_remote_metadata.py').read_text(encoding='utf-8'))
with (R/'P13_QUERY_PREPARATION.json').open('x',encoding='utf-8') as f:json.dump(dict(at=time.time(),sources=sources,query=str(target),query_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()),f,indent=2)
print(json.dumps(dict(roots=sorted(roots),query=str(target))))
