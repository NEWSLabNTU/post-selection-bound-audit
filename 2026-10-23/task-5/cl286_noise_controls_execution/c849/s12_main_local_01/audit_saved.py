"""Independent saved-evidence audit; does not import/run acceptance or candidate."""
import json,hashlib
from pathlib import Path
R=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
load=lambda p:json.loads(p.read_bytes())
rows=[]
def eq(n,a,b):
    rows.append(dict(check=n,observed=a,expected=b,match=a==b))
def inventory(p):return {str(f.relative_to(p)):sha(f) for f in p.rglob('*') if f.is_file()}
for folder,before in load(R/'records/STEP0.json')['snapshots'].items():eq('immutable '+folder,inventory(Path(folder)),before)
for n,h in load(R/'records/PRE_RUN_PINS.json').items():eq('pinned '+n,sha(R/n),h)
pf=load(R/'records/PREFLIGHT_r2.json')
eq('preflight complete',pf['completed'],True);eq('preflight no unexpected error',pf['first_error'],None)
eq('preflight all match',all(r['match'] for r in pf['checks']),True)
eq('integrated exit',int((R/'records/RUN.exit.txt').read_text(encoding='utf-8-sig').strip()),0)
result=load(R/'records/RESULT.json');eq('integrated result',result['passed'],True)
modes=['positive','named_import','forbidden_access','helper_failure','publication','stalled_child']
eq('six modes',sorted(result['cases']),sorted(modes))
cases={}
for mode in modes:
    rec=R/'records'/mode;root=R/'cases'/mode/'F4main'
    before=load(rec/'BEFORE.json');after=inventory(root)
    eq(mode+' fixture original bytes',{k:after.get(k) for k in before},before)
    eq(mode+' fresh inventory',after,load(rec/'AFTER.json'))
    checks=load(rec/'CHECKS.json');eq(mode+' checks',all(r['match'] for r in checks),True)
    cmd=load(rec/'COMMAND.json')
    for name,h in cmd['harness_pins'].items():eq(mode+' launched '+name,sha(R/name),h)
    origins=load(root/'LOCAL_FIXTURE_SOURCES.json')
    for row in origins['copy_origins']:
        eq(mode+' copy '+row['asset'],sha(root/row['asset']),sha(Path(row['source'])))
    item=dict(parent=load(rec/'EXIT.json'),checks=len(checks),source_copy_count=len(origins['copy_origins']))
    if mode!='named_import':
        w=root/'main_witness';owned=load(w/'ownership.json');trace=load(w/'child_trace.json');closed=load(w/'closeout.json')
        eq(mode+' exited',owned['child_alive'],False);eq(mode+' known exit',owned['child_exit'] is not None,True)
        eq(mode+' pid binding',[trace['pid'],trace['ppid']],[owned['child_pid'],owned['parent_pid']])
        eq(mode+' original native hashes',[sha(root/'amendment04/cl286_truth.py'),sha(root/'amendment04/cl286_runtime.py')],['b1895272994c4111a41b0505afc02916720c05e9b935a0ce6533245698922611','92c43a51b62b508460823b2134fc10d0065d65eb12fe991e07c49e3e0c9ad37d'])
        eq(mode+' cleanup no errors',closed['errors'],[])
        item.update(ownership=owned,transport=closed['transport'],trace=trace)
    cases[mode]=item
raw=[json.loads(line) for line in (R/'records/RUN.stdout.txt').read_text(encoding='utf8').splitlines() if line.startswith('{')]
checker=[r for r in raw if 'expected' in r and 'observed' in r and 'match' not in r]
# Original identity negative intentionally prints its one unequal child-path row before refusing.
unequal=[r for r in checker if r['observed']!=r['expected']]
eq('original checker intended single mismatch',[(r['check']) for r in unequal],['child main path'])
eq('original checker negative caught',[r['observed'] for r in checker if r['check']=='single-field identity control rejected'],['child main path'])
out=dict(passed=all(x['match'] for x in rows),checks=rows,check_count=len(rows),matches=sum(x['match'] for x in rows),
         preflight_checks=len(pf['checks']),integrated_checks=sum(c['checks'] for c in cases.values()),
         original_checker_rows=len(checker),cases=cases,immutable_trees=len(load(R/'records/STEP0.json')['snapshots']))
with (R/'records/SAVED_AUDIT.json').open('x',encoding='utf8') as f:json.dump(out,f,indent=2)
print(json.dumps({k:v for k,v in out.items() if k not in ('checks','cases')},indent=2))
for name,c in cases.items():print(json.dumps(dict(mode=name,parent=c['parent'],checks=c['checks'],ownership=c.get('ownership'))))
if not out['passed']:raise ValueError('saved evidence mismatch')
