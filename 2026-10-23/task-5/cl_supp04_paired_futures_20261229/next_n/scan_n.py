"""This thread only. Carry the previous 29J record and extend it for 29N item 3."""
import re,json,hashlib,sys
from pathlib import Path
from bound_n import here,work,t5,sha,check,rec
source=Path(sys.argv[1])
check('source',source.name,'rollout-2026-12-29T10-39-52-01a2bfab-1fae-7852-aa0e-9118b18f0710.jsonl')
lines=source.read_bytes().splitlines()
print('source',source,'1 through',len(lines),'scan',sha(Path(__file__)))
danger=re.compile(r"""(?i)(?<![\w.])(?:rm|rmdir|del|rd|erase|unlink|remove-item|move-item|mv|clear-content|set-content|truncate|kill|stop-process|ssh|scp|curl|wget|git\s+(?:reset|clean|push))(?=[ \t(])|(?<![=\d])>{1,2}\s*[\w$"'\\]|\.unlink\(""")
rows=[];inputs={}
for i,line in enumerate(lines,1):
    j=json.loads(line)
    z=j.get('payload',{})
    if j.get('type')!='response_item' or z.get('type') not in ('custom_tool_call','function_call'):continue
    text=z.get('input',z.get('arguments',''))
    inputs[i]=text
    hits=[(p.start(),p.group()) for p in danger.finditer(text)]
    rows.append((i,z['name'],hashlib.sha256(text.encode()).hexdigest(),hits))
    print(i,z['name'],'hits',hits)
print('commands and hits in entire thread',len(rows),sum(bool(r[-1]) for r in rows))
print('commands and hits after line 1380',sum(r[0]>1380 for r in rows),sum(r[0]>1380 and bool(r[-1]) for r in rows))
inventory={}
def add(p,tag,ref):inventory[p]=(tag,ref)
for k,row in enumerate((rec/'sources.txt').read_text('utf8').splitlines(),1):
    path,h=row.split()
    f=(t5 if k in (1,2,3,4,5,8,9,10) else work)/path
    check('retained '+path,sha(f),h)
    add(f,'premise','1' if k in (1,2,4,5,6,7,9,10,11,12) else '1,2' if k in (3,8) else '2')
for name in ('research-core','research-analysis'):
    add(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md','premise','1')
for row in (work/'records/fit.tsv').read_text('utf8').splitlines():
    f,h=row.split()
    add(t5/'cl1329_keyan11/da29/r2/collect_01/fit29'/f,'tooling','inherited local pure computation')
for p in ('cl958_reviewer_tools_v6/r3/gate_all.py','cl958_reviewer_tools_v6/r3/commit_gate.py','cl958_reviewer_tools_v6/r3/review_rules.py','cl836_reviewer_superseded_check/superseded_check.py','cl834_reviewer_dispatch_conflict_check/handover_digest.py'):
    add(t5/p,'tooling','gate chain')
for p in ('session_scan.py','records/scan6/commands.tsv','records/scan6/premises.tsv','records/fixed_r2/scan6_raw.txt'):
    add(work/p,'context','earlier inventory and matches through 1380')
print('Task directory inventory: sorted(here.rglob("*")) within next_n. Previous inventory carried for earlier prefix.')
for f in sorted(here.rglob('*')):
    if not f.is_file():continue
    if f.name=='scan_n.py':add(f,'tooling','current thread scan')
    elif f.name in ('plan_n.md','case_n.py','lock.txt','started.txt','status.txt','result.txt'):add(f,'premise','2')
    elif f.name in ('sources.txt','authority.txt','bound_n.py'):add(f,'premise','1,2')
    else:add(f,'premise','3')
with (rec/'commands.tsv').open('x',encoding='utf8') as f:
    for r in rows:print(*r,sep='\t',file=f)
with (rec/'premises.tsv').open('x',encoding='utf8') as f:
    print('role','section or use','file','sha256','line matches or inferred',sep='\t',file=f)
    for p,(role,use) in inventory.items():
        ix=','.join(str(i) for i,v in inputs.items() if i>1380 and p.name in v)
        print(role,use,p.relative_to(t5) if p.is_relative_to(t5) else p,sha(p),ix or 'bound path or alias',sep='\t',file=f)
    print('tooling','own thread',source,hashlib.sha256(b'\n'.join(lines)).hexdigest(),'1-'+str(len(lines)),sep='\t',file=f)
print('premises and tools',len(inventory)+1)
print('Tool inputs with manual binding inventory. No OS trace, no other session or site. Cutoff excludes scan outputs, subsequent report and gate.')
