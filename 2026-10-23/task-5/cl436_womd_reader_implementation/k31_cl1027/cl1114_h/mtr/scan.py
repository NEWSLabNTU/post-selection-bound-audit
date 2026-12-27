"""CL1114 agent PC command log, not a scan of any other thread."""
import json,re
from pathlib import Path
D=Path(__file__).resolve().parent
log=(D/'records/scope.jsonl').read_text('utf-8').splitlines()
risks=[]
bad=re.compile(r'\b(?:rm|del|erase|rmdir|rd|unlink|remove-item|clear-content|move-item|ssh|scp|rsync|sftp|curl|wget|git|shutil\.rmtree|os\.remove)\b',re.I)
for n,line in enumerate(log,1):
    item=json.loads(line)
    target=item.get('write',item.get('cmd'))
    flags=bad.findall(target)
    print(n,item['role'],'rc',item.get('rc','patch'),'indicators',flags,target)
    if flags: risks.append((n,flags))
for f in ('adapter.py','check.py','../step0.py'):
    for i,line in enumerate((D/f).read_text(encoding='utf-8-sig').splitlines(),1):
        if bad.search(line): risks.append((f,i,line))
print('destructive/remote keywords observed',risks,'expected',[])
print('coverage',len(log),'commands and patch entries, plus three scripts. Not a process trace.')
