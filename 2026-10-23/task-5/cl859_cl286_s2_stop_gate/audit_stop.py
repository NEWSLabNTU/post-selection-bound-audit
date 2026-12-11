"""Read saved evidence only. Never import or execute candidate/test code."""
import ast
import hashlib
import json
import re
from pathlib import Path

T = Path(__file__).resolve().parent.parent
O = Path(__file__).resolve().parent
B = T / 'cl286_noise_controls_execution'
D = B / 'c849'
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def safe(p, source=False):
    p = p.resolve()
    rel = p.relative_to(T)
    assert not any(x.lower().endswith('_s') or 'judgement' in x.lower() for x in rel.parts)
    assert not any(x in str(rel).lower() for x in ('sealed','confirmation','dev_truth','封存','真值'))
    assert 'truth' not in str(rel).lower() or source and p.name == 'cl286_truth.py'
    return p

report = D/'REPORT_CL849_S2_STOP.md'
claims = []
for line in report.read_text(encoding='utf-8').splitlines():
    a = [v.strip() for v in line.split('|')]
    if len(a) == 4 and a[1] == 'sha':
        p = safe(T/a[2].removeprefix('T5\\').replace('\\','/'))
        claims.append(dict(id=a[0],path=str(p),expected=a[3],observed=sha(p)))
assert all(r['observed']==r['expected'] for r in claims)
manifest=[]
candidate=B/'amendment04_revision12_candidate'
for line in (candidate/'CANDIDATE_SHA256SUMS_REV12_STOP.txt').read_text().splitlines():
    expected,rel=line.split(None,1)
    try: p=safe(candidate/rel,source=True)
    except AssertionError:
        manifest.append(dict(path=rel,status='not opened: protected-name boundary'))
        continue
    observed=sha(p)
    manifest.append(dict(path=rel,expected=expected,observed=observed,status='MATCH' if expected==observed else 'MISMATCH'))
assert not any(x['status']=='MISMATCH' for x in manifest)

raw=json.loads((D/'STAT_stat.stdout').read_bytes())
derived=json.loads((D/'STAT_DERIVATION.json').read_bytes())
sizes=dict(raw['files']); assert len(sizes)==len(raw['files'])
assert derived['source_sha256']==sha(D/'STAT_stat.stdout')
role_totals={}
for role,row in derived['rows'].items():
    values={}
    for key in ('three','other_s1_products','auxiliary_metadata'):
        for x in row[key]: assert sizes[x['path']]==x['bytes']
        values[key]=sum(sizes[x['path']] for x in row[key])
    assert values['three']==row['three_bytes']
    assert values['three']+values['other_s1_products']==row['sum_s1_outputs']
    role_totals[role]=values
max_three=max(v['three'] for v in role_totals.values())
max_role=max(v['three']+v['other_s1_products'] for v in role_totals.values())
calc=dict(three_max=max_three,cap=64*1024**2,five_times_three=5*max_three,within_one_fifth=5*max_three<=64*1024**2,max_role_bytes=max_role,reserve=5*max_role,roles=len(role_totals))
assert calc['three_max']==derived['summary']['three_max'] and calc['reserve']==derived['summary']['reserve']

unit=[json.loads(x) for x in (D/'LOCAL_UNIT.stdout').read_text().splitlines()]
fail=[x for x in unit if x['observed']!=x['expected']]
assert len(fail)==1
reg={}
for label in ('child_exit_24','journal_two_generations'):
    r=json.loads((D/f'regression/records/{label}.result.json').read_bytes())
    lines=(D/f'regression/records/{label}.out').read_text().splitlines()
    reg[label]=dict(receipt=r,stdout_lines=len(lines),stdout_sha256=sha(D/f'regression/records/{label}.out'),stdout=lines)
stop=json.loads((D/'regression/STOP.json').read_bytes())
for label,r in reg.items():
    assert r['receipt']['rc']==0
    assert r['stdout_sha256']==stop['completed'][label]['output_sha256']

scope=json.loads((D/'MATRIX_TOOL_SCOPE_STOP.json').read_bytes())
scanned=[]
for row in scope['tool_calls_through_self_scan']:
    text=row['arguments']
    if row['name']!='exec': continue
    scanned.append(dict(line=row['line'],at=row['timestamp'],arguments=text))
(O/'SCOPE_COMMANDS.json').write_text(json.dumps(scanned,ensure_ascii=False,indent=2),encoding='utf-8')

test=candidate/'amendment04/tests/test_capacity_revision12.py'
source=test.read_text(); tree=ast.parse(source)
nodes={x.name:x for x in tree.body if isinstance(x,(ast.FunctionDef,ast.ClassDef))}
refs={name:dict(start=nodes[name].lineno,end=nodes[name].end_lineno) for name in ('exercise_child','directory_sync_observer')}
out=dict(report_sha256=sha(report),claims=claims,manifest=manifest,measurement=calc,unit_rows=len(unit),unit_matching=len(unit)-len(fail),unit_failures=fail,regression=reg,regression_stop=stop,scope_call_count=scope['call_count'],scope_exception=scope['scope_exception'],test_refs=refs,plan_sha256=sha(D/'LOCAL_UNIT_ACCEPTANCE.md'),plan_pin=(D/'LOCAL_UNIT_PLAN_PIN.txt').read_text().strip())
(O/'AUDIT_STOP.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in out.items() if k not in ('claims','manifest','regression','regression_stop')},ensure_ascii=False,indent=2))
print('DELIVERY_SHA_MATCHES',len(claims))
print('MANIFEST_MATCHES',sum(x['status']=='MATCH' for x in manifest),'SKIPPED',sum(x['status']!='MATCH' for x in manifest))
print('SAVED_EVIDENCE_AUDIT_PASS')
