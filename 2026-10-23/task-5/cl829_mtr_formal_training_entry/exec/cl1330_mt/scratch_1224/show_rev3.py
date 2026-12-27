import json,sys
from pathlib import Path
j=Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/5d4331dc-768d-4222-841f-574e09df04b1/subagents/workflows/wf_0d4167fd-437/journal.jsonl')
r=[json.loads(x) for x in j.read_text('utf-8').splitlines()]
res=[x['result'] for x in r if x.get('type')=='result']
F=[x for x in res if 'findings' in x]; V=[x for x in res if 'verdicts' in x]
out=[]
for i,f in enumerate(F):
    # match verdict list by length & words
    out.append((f,None))
print(len(F),[len(f['findings']) for f in F],[len(v['verdicts']) for v in V])
json.dump(dict(F=F,V=V),open(sys.argv[1],'w',encoding='utf-8'),ensure_ascii=False)
o=json.loads(Path('C:/Users/12254/AppData/Local/Temp/claude/137d7563a809368e/5d4331dc-768d-4222-841f-574e09df04b1/tasks/w2wza65sx.output').read_text('utf-8'))
o=o.get('result',o) if isinstance(o,dict) else o
L=[]
for k in o:
    L.append('======== '+k['key'])
    v={x['n']:x for x in k['verdicts']}
    for n,f in enumerate(k['findings'],1):
        x=v.get(n,{})
        L.append('--- %d real=%s %s\nWHERE %s\nWHAT %s\nLOSS %s\nWHY %s\nFIX %s'%(n,x.get('real'),f['title'],f['where'],f['what'],f['loss'],x.get('why'),x.get('fix')))
Path(sys.argv[2]).write_text('\n'.join(L),'utf-8')
print(len('\n'.join(L)))
