"""Conservative source-hash-filtered coverage from the final local evidence archives."""
from collections import defaultdict
import dis
import hashlib
import json
from pathlib import Path
import tarfile
import types
from function_scope04 import functions
TASK=Path(__file__).resolve().parents[2];PKG=TASK/'amendment04';OUT=TASK/'amendment04_revision02_checks';RUN=TASK/'amendment04_work/revision02_verified'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
sources={p.name:sha(p) for p in PKG.glob('cl286_*.py')};hits=defaultdict(lambda:defaultdict(set));skipped=[];accepted=0
def accept(body,label):
    global accepted
    try:rows=json.loads(body)
    except (ValueError,UnicodeError):skipped.append([label,'incomplete trace']);return
    for row in rows:
        file,case,lines=row[:3]
        if file not in sources:continue
        if len(row)<5 or row[4]!=sources[file]:skipped.append([label,file,'source hash differs or absent']);continue
        hits[file][case].update(lines);accepted+=1
acceptance=json.loads((OUT/'ACCEPTANCE.json').read_bytes())
archives=set();native=set()
for relative in acceptance['parts']:
    part=TASK/relative
    if 'revision02_verified' not in part.parts:continue
    folder=part.parent.parent
    if (folder/'LOCAL_EVIDENCE.tar.gz').exists():archives.add(folder/'LOCAL_EVIDENCE.tar.gz')
    elif folder.name=='native':native.add(folder)
for archive in sorted(archives):
    with tarfile.open(archive,'r:gz') as tar:
        for member in tar:
            if member.isfile() and '/trace/' in member.name and member.name.endswith('.json'):
                accept(tar.extractfile(member).read(),str(archive.relative_to(TASK))+':'+member.name)
for folder in native:
    for path in folder.glob('**/trace/*.json'):accept(path.read_bytes(),str(path.relative_to(TASK)))
def executable(code):
    result={line for _,line in dis.findlinestarts(code) if line>0}
    for item in code.co_consts:
        if isinstance(item,types.CodeType):result.update(executable(item))
    return result
files={};md=['# Final local execution coverage','',
 'Only traces tagged with the final production source SHA are accepted. Forced process exits may omit atexit traces. Missing lines are evidence limits, not proof that a line was never executed. No real-server, development-H5, real training PID or production filesystem claim is made.','']
for name,digest in sorted(sources.items()):
    path=PKG/name;code=path.read_text(encoding='utf-8');possible=executable(compile(code,name,'exec'));seen=set().union(*hits[name].values()) if hits[name] else set()
    missing=sorted(possible-seen);inventory=functions(path)
    files[name]=dict(sha256=digest,executable_lines=sorted(possible),observed_lines=sorted(possible&seen),unobserved_lines=missing,
                    by_case={k:sorted(v) for k,v in hits[name].items()},functions={k:{key:value for key,value in v.items() if key!='body'} for k,v in inventory.items()})
    md.extend(['## '+name,'',str(len(possible&seen))+' / '+str(len(possible))+' executable lines observed. SHA-256 `'+digest+'`.','',
               '| Unobserved line | Function | Evidence limit |','|---:|---|---|'])
    for line in missing:
        owner=next((n for n,r in reversed(list(inventory.items())) if r['first']<=line<=r['last']),'<module>')
        md.append('| '+str(line)+' | '+owner+' | No final persisted trace hit; production-only paths, unexercised error paths and crash-lost traces remain unverified. |')
(OUT/'LINE_AND_BRANCH_EVIDENCE.json').write_bytes((json.dumps(dict(files=files,accepted_rows=accepted,excluded=skipped),sort_keys=True,indent=2)+'\n').encode())
(OUT/'COVERAGE.md').write_bytes(('\n'.join(md)+'\n').encode())
print(json.dumps({n:[len(v['observed_lines']),len(v['executable_lines'])] for n,v in files.items()}))
