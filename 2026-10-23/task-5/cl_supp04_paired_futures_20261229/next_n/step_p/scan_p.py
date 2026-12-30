"""Thread-local v4 command and premise inventory for 29P, with earlier inventory carried."""
from pathlib import Path
import sys,hashlib,json,re
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check_scope import sha,check,rec,root,work,t5,inputs
source=Path(sys.argv[1])
check('source',source.name,'rollout-2026-12-29T10-39-52-01a2bfab-1fae-7852-aa0e-9118b18f0710.jsonl')
lines=source.read_bytes().splitlines()
print('source',source,'1 through',len(lines),'scan',sha(Path(__file__)))
danger=re.compile(r"""(?i)(?<![\w.])(?:rm|rmdir|del|rd|erase|unlink|remove-item|move-item|mv|clear-content|set-content|truncate|kill|stop-process|ssh|scp|curl|wget|git\s+(?:reset|clean|push))(?=[ \t(])|(?<![=\d])>{1,2}\s*[\w$"'\\]|\.unlink\(""")
rows=[];bodies={}
for i,line in enumerate(lines,1):
    j=json.loads(line)
    z=j.get('payload',{})
    if j.get('type')!='response_item' or z.get('type') not in ('custom_tool_call','function_call'):continue
    body=z.get('input',z.get('arguments',''))
    bodies[i]=body
    hits=[(p.start(),p.group()) for p in danger.finditer(body)]
    rows.append((i,z['name'],hashlib.sha256(body.encode()).hexdigest(),hits))
    print(i,z['name'],'hits',hits)
print('commands and hits',len(rows),sum(bool(r[-1]) for r in rows))
print('commands and hits after 1540',sum(r[0]>1540 for r in rows),sum(r[0]>1540 and bool(r[-1]) for r in rows))
inventory={}
def add(p,tag,ref):inventory[p]=(tag,ref)
for i,p,h in inputs():
    check('retained '+str(i),sha(p),h)
    add(p,'premise','1' if i<=7 or 9<=i<=14 or i>=25 else '1,2,3')
for name in ('research-core','research-analysis'):
    add(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md','premise','1')
for row in (work/'records/fit.tsv').read_text('utf8').splitlines():
    f,h=row.split()
    p=t5/'cl1329_keyan11/da29/r2/collect_01/fit29'/f
    check(f,sha(p),h)
    add(p,'premise','2,3')
for p in ('cl958_reviewer_tools_v6/r3/gate_all.py','cl958_reviewer_tools_v6/r3/commit_gate.py','cl958_reviewer_tools_v6/r3/review_rules.py','cl836_reviewer_superseded_check/superseded_check.py','cl834_reviewer_dispatch_conflict_check/handover_digest.py'):
    add(t5/p,'tooling','local gate chain')
for p in ('next_n/scan_n.py','next_n/records/commands.tsv','next_n/records/premises.tsv','next_n/records/scan.txt'):
    add(work/p,'context','earlier thread inventory through 1540')
add(work/'records/b3/worlds.txt','context','old invocation header')
print('Directory inventory: sorted(root.rglob("*")) within step_p, earlier inventory carried.')
for f in sorted(root.rglob('*')):
    if not f.is_file():continue
    if f.name=='scan_p.py':add(f,'tooling','current scan')
    elif f.name in ('authority.txt','check_scope.py','scope.txt','bindings.txt'):add(f,'premise','1,2')
    else:add(f,'premise','2,3')
with (rec/'commands.tsv').open('x',encoding='utf8') as f:
    for r in rows:print(*r,sep='\t',file=f)
with (rec/'premises.tsv').open('x',encoding='utf8') as f:
    print('role','section or use','file','sha256','tool lines with name or inferred',sep='\t',file=f)
    for p,(role,use) in inventory.items():
        ix=','.join(str(i) for i,v in bodies.items() if i>1540 and p.name in v)
        print(role,use,p.relative_to(t5) if p.is_relative_to(t5) else p,sha(p),ix or 'binding or alias',sep='\t',file=f)
    print('tooling','thread',source,hashlib.sha256(b'\n'.join(lines)).hexdigest(),'1-'+str(len(lines)),sep='\t',file=f)
print('premises and tools',len(inventory)+1)
print('Tool calls and named files, not OS calls. No other session or site. Cutoff excludes scan output, subsequent report and gate.')
