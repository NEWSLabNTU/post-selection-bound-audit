"""v4 C. Snapshot of this one Codex user thread. Commands only, no reasoning or other sessions."""
from pathlib import Path
import sys,os,json,re,hashlib,datetime
here=Path(__file__).resolve().parent
t5=here.parent
src=Path(sys.argv[1])
assert src.name=='rollout-2026-12-29T10-39-52-01a2bfab-1fae-7852-aa0e-9118b18f0710.jsonl'
dest=here/'records'/sys.argv[2]
dest.mkdir()
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
print('scan',src,datetime.datetime.now().astimezone(),digest(Path(__file__)))
lines=src.read_bytes().splitlines()
print('line range 1 through',len(lines))
danger=re.compile(r"""(?i)(?<![\w.])(?:rm|rmdir|del|rd|erase|unlink|remove-item|move-item|mv|clear-content|set-content|truncate|kill|stop-process|ssh|scp|curl|wget|git\s+(?:reset|clean|push))(?=[ \t(])|(?<![=\d])>{1,2}\s*[\w$"'\\]|\.unlink\(""")
events=[];text=[]
for i,line in enumerate(lines,1):
    j=json.loads(line)
    if j.get('type')!='response_item':continue
    z=j['payload']
    if z.get('type') not in ('custom_tool_call','function_call'):continue
    body=z.get('input',z.get('arguments',''))
    text.append((i,body))
    typ='patch' if 'load("add")' in body or 'apply_patch(' in body else 'command' if 'load("cmd")' in body or 'exec_command(' in body else 'control'
    hits=[(m.start(),m.group()) for m in danger.finditer(body)]
    events.append((i,z['name'],typ,len(body),hashlib.sha256(body.encode()).hexdigest(),hits))
    print(i,z['name'],typ,'hits',hits)
with (dest/'commands.tsv').open('x',encoding='utf8') as fp:
    for row in events:print(*row,sep='\t',file=fp)
print('commands',len(events),'matched calls',sum(bool(e[-1]) for e in events))
print('Scope: Codex tool inputs in this range. Matches include strings in file bodies, del of in-memory names and redirections. Not a system trace.')
print('Unexpanded JS templates, compound calls, module imports and tool internals are filled by the premise inventory and actual bindings. No site calls.')
print('Directory inventory: sorted(here.rglob("*")) in this task directory only. No expected local input absent. Real inputs and private review materials intentionally out of scope.')
roles={}
def reg(p,r,s):
    roles[p]=(r,s)
def prep(p,n):reg(p,'premise',n)
take=t5/'cl_mainline_coord_resume_20261226/takeover'
dispatch=take/'SIGNED_AND_DISPATCH_SUPP04_29J.md'
prep(dispatch,'1');prep(take/'CLAIMS_SIGNED_AND_DISPATCH_SUPP04_29J.txt','1')
for line in dispatch.read_text('utf8').splitlines():
    if ' | sha | ' not in line:continue
    key,_,rel,h=line.split(' | ')
    prep(t5/rel[3:],'1,2,3,4' if key in ('C4552','C4555','C4556') else '1')
    if key=='C4552':design=t5/rel[3:]
    if key=='C4555':fit=(t5/rel[3:]).parent
for line in design.read_text('utf8').splitlines():
    if line[:3] in ('C02','C03','C04') and ' | sha | ' in line:
        path=t5/line.split(' | ')[2][3:]
        if line.startswith('C03'):prep(path,'3,4')
        else:reg(path,'context','signature chain')
for nm in ('research-core','research-analysis'):
    prep(Path('C:/Users/12254/.codex/skills')/nm/'SKILL.md','1')
for row in (here/'records/fit.tsv').read_text().splitlines():
    f,_=row.split()
    if f=='joint.py':reg(fit/f,'context','quantile reference')
    else:prep(fit/f,'2,3,4')
for f in ('features.py','features_v1.py','statistics_core.py','gain20.py','dual.py','k6_cells.py','k6_second.py','items18_k31.py','three_r3.py','three.py','fitted24.py'):
    reg(fit/f,'context','bounded source lookup')
prep(fit/'independent.py','3,4')
for name in ('cl635_skills_release_active/ENVIRONMENT.md','cl958_reviewer_tools_v6/r3/README_v6.md','cl958_reviewer_tools_v6/r3/commit_gate.py','cl958_reviewer_tools_v6/r3/review_rules.py','cl958_reviewer_tools_v6/r3/gate_all.py','cl836_reviewer_superseded_check/superseded_check.py','cl834_reviewer_dispatch_conflict_check/handover_digest.py'):
    p=t5/name
    reg(p,'tooling','bound reviewer chain, including forthcoming digest step')
for p in sorted(here.rglob('*')):
    if not p.is_file() or dest in p.parents:continue
    f=p.name
    if f in ('session_scan.py','rebind.py','diagnose.py','commands.tsv','premises.tsv','scan.txt'):reg(p,'tooling','scan / E repair')
    elif f.startswith('intake') or f=='fit.tsv':prep(p,'1')
    elif f in ('base.py','fixtures.py'):prep(p,'2,3,4')
    elif '38' in f:prep(p,'2')
    elif f in ('paired_b2.py','worker.ps1','Kernel.cs'):prep(p,'3,4')
    elif f.startswith(('tim','paired','diagnose','reason','engineering','evidence')):prep(p,'3')
    else:prep(p,'4')
with (dest/'premises.tsv').open('x',encoding='utf8') as fp:
    print('role','statement_or_use','file','sha256','tool_lines_with_basename_or_inferred',sep='\t',file=fp)
    for p,(role,s) in roles.items():
        which=[str(i) for i,b in text if p.name in b]
        print(role,s,p.relative_to(t5) if p.is_relative_to(t5) else p,digest(p),','.join(which) or 'inferred via binding or alias',sep='\t',file=fp)
    print('tooling','source snapshot',src,hashlib.sha256(b'\n'.join(lines)).hexdigest(),'1-'+str(len(lines)),sep='\t',file=fp)
print('premise rows including context and tools',len(roles)+1)
print('Closure: 1 intake, 2 identity, 3 timing and E tooling history, 4 later synthetic checks if present. No unsupported conclusion taken from future rows.')
print('Cutoff excludes this scan output, its gate and the subsequent handoff. Their creation is recorded in the same thread.')
