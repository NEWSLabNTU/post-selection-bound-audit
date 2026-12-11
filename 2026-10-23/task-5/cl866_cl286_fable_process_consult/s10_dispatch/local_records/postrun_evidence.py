"""Describe retained S10 evidence only. Execute after the attended wrapper has exited."""
from pathlib import Path
import hashlib
import json
import os
import stat

LOCAL = Path(__file__).absolute().parent
DISPATCH = LOCAL.parent
PROJECT = DISPATCH.parents[1] / 'cl286_noise_controls_execution'
C849 = PROJECT / 'c849'
S9 = C849 / 's9_ack_contract_01'
ACTIVE = PROJECT / 'c849F4aS8'
FUTURE = S9 / 'future_records'
SSH = S9 / 'future_ssh_records'
CASES = ('F4a','F4b','F4c','F4d','F4e','F4old','F4main')
ORDER = ['A1','A2','A3'] + [p+str(i) for i in range(1,7) for p in ('B','C')]
AUTH_ROOTS = [DISPATCH,S9,C849/'s7_f4_01',C849/'s8_f4_01',PROJECT/'c849F4a',ACTIVE]
AUTH_ROOTS += [PROJECT/('c849'+name) for name in CASES[1:-1]]
AUTH_ROOTS += [PROJECT/('amendment04_revision'+rev+'_candidate') for rev in ('11','12')]
def safe(path):
    root = next((r for r in AUTH_ROOTS if path==r or r in path.parents),None)
    if root is None or '..' in path.parts:
        raise ValueError('outside enumerated local scope: '+str(path))
    for node in [root] + [root.joinpath(*path.relative_to(root).parts[:i]) for i in range(1,len(path.relative_to(root).parts)+1)]:
        if os.path.lexists(node):
            st=node.lstat()
            if stat.S_ISLNK(st.st_mode) or getattr(st,'st_file_attributes',0)&0x400:
                raise ValueError('link excluded: '+str(node))
    return path
def data(p):
    return safe(p).read_bytes()
def digest(p):
    return hashlib.sha256(data(p)).hexdigest()
def doc(p):
    return json.loads(data(p)) if safe(p).is_file() else None
def text(p):
    if not safe(p).is_file():return ''
    raw=data(p)
    return raw.decode('utf-16' if raw[:2] in (b'\xff\xfe',b'\xfe\xff') else 'utf-8-sig',errors='replace')
def children(p):
    return sorted(safe(p).iterdir()) if safe(p).is_dir() else []
def marked(p,marker):
    found=[json.loads(s[len(marker):]) for s in text(p).splitlines() if s.startswith(marker)]
    return found[0] if len(found)==1 else None
def inventory(root):
    entries={}
    def visit(path):
        for child in children(path):
            name=child.relative_to(root).as_posix()
            if safe(child).is_dir():
                entries[name+'/']=None
                visit(child)
            elif child.is_file():
                entries[name]={'bytes':child.stat().st_size,'sha256':digest(child)}
            else:raise ValueError('unsupported file '+str(child))
    visit(root)
    return entries
def differences(root,before):
    after=inventory(root)
    changes=[]
    for name in sorted(before.keys()|after.keys()):
        if name in before and name in after and before[name]==after[name]:continue
        kind='new' if name not in before else 'missing' if name not in after else 'changed'
        reason='outside intended writes'
        if root==S9 and kind=='new' and name.startswith(('future_records/','future_ssh_records/')):
            reason='new execution record'
        if root==ACTIVE and kind=='new' and name.startswith('task/truth_run_01/controller_sessions/'):
            reason='new reconnect evidence'
        if root==ACTIVE and kind=='changed' and name in ('task/REPORT_CL286.md','cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'):
            original=before[name]
            with safe(root/name).open('rb') as f:prefix=f.read(original['bytes'])
            if len(prefix)==original['bytes'] and hashlib.sha256(prefix).hexdigest()==original['sha256'] and after[name]['bytes']>len(prefix):
                reason='append preserving exact prior bytes'
        changes.append(dict(name=name,kind=kind,classification=reason,before=before.get(name),after=after.get(name)))
    return dict(unchanged=len(before)-sum(c['kind']!='new' for c in changes),changes=changes)
def generation(rec,g):
    prefix='witness_g'+str(g)
    path=rec/(prefix+'.stdout.txt')
    row=marked(path,'F4_WITNESS ')
    if not row:return dict(generation=g,witness=None,owned_exit='unknown')
    terminal=row['terminal']
    checks=row.get('exit_checks') or []
    last=checks[-1] if checks else {}
    exited=set(last)=={'pid','group','starter'} and all(v is False for v in last.values())
    ctl=doc(rec/('saved_controls_g%d.json'%g))
    req=doc(rec/(prefix+'.after.json')) or {}
    return dict(generation=g,witness=str(path),sha256=digest(path),witness_rc=req.get('rc'),
                launch_nonce=row['launch']['request'],terminal=terminal,spawns=row['spawns'],
                report_sha=row.get('report_sha'), exit_checks=last,owned_exit='confirmed at observation' if exited else 'unknown',
                controls=ctl, log_present=safe(rec/('synthetic_log_g%d.md'%g)).is_file())
def case_result(case):
    req=doc(SSH/(case+'.after.json')) or {}
    started=safe(SSH/(case+'.before.json')).is_file()
    if case=='F4main':
        p=SSH/'F4main.stdout.txt'
        w=marked(p,'MAIN_MODULE_PASS ')
        checks=[json.loads(line) for line in text(p).splitlines() if line.startswith('{"check":')]
        names={r['check'] for r in checks if r.get('expected')==r.get('observed')}
        required={'single-field identity control rejected','child exit','loaded manifest','accepted package',
                  'package bytes','no child marker or label access','retained role markers','auth returns'}
        return dict(attempt_record=started,rc=req.get('rc'),positive_witness=w,
                    observed_check_names=sorted(names),missing_checks=sorted(required-names),
                    evidence='witness and driver exit' if w and req.get('rc')==0 and required<=names else 'no completed main witness',
                    stdout_sha256=digest(p) if safe(p).is_file() else None)
    rec=FUTURE/case
    root=ACTIVE if case=='F4a' else PROJECT/('c849'+case)
    statuses={'F4old':['failed'],'F4d':['failed','completed'],'F4c':['capacity_refused','capacity_refused','completed'],
              'F4e':['capacity_refused','capacity_refused','completed']}.get(case,['capacity_refused','completed'])
    gens=[]
    for g,status in enumerate(statuses,1):
        inherited=case=='F4a' and g==1
        row=generation(ACTIVE/'records' if inherited else rec,g)
        row['inherited_s9']=inherited
        controls=row.get('controls') or {}
        n=15 if status=='completed' else 5 if case=='F4d' or (case=='F4c' and g==2) else 2
        neg=controls.get('negative') or []
        row['evidence_complete']=bool(row.get('witness_rc')==0 and row['terminal']['status']==status and
            row['terminal']['generation']==g and row['spawns']==ORDER[:n] and row['owned_exit']=='confirmed at observation'
            and row['log_present'] and (inherited or (controls.get('positive')=='accepted' and neg
              and all(x['expected']==x['observed'] for x in neg))))
        gens.append(row)
    result=doc(rec/'F4_RESULT.json') or {}
    cmp=doc(rec/'FINAL_COMPARISON.json')
    rawcmp=marked(rec/'p14_final_comparison.stdout.txt','P14_COMPARISON ')
    final=gens[-1]
    publications=[]
    task=root/'task'; primary=task/'truth_run_01'
    for session in [primary]+children(primary/'controller_sessions'):
        pub=doc(session/'publication.json')
        if pub:publications.append(dict(path=str(session/'publication.json'),body=pub))
    if case=='F4old':
        denial=marked(rec/'witness_after_denial.stdout.txt','F4_WITNESS ')
        orig=marked(rec/'witness_g1.stdout.txt','F4_WITNESS ')
        supported=bool(orig and denial and all(orig[k]==denial[k] for k in ('spawns','terminal','roles','launch','source'))
                       and 'completed/failed run cannot continue' in result.get('observed',''))
    else:
        supported=bool(cmp and rawcmp==cmp and cmp.get('passed') is True and cmp.get('roles')==15 and cmp.get('crosses')==6
            and cmp.get('case')==case and cmp.get('payload_comparisons')==ORDER and cmp.get('real_HDF5_opens')==0
            and final.get('report_sha') and cmp.get('report_sha256')==final['report_sha']==result.get('report_sha256')
            and len(publications)==1 and publications[0]['body']=={'appended':True,'sha256':final['report_sha']}
            and publications[0]['path']!=str(primary/'publication.json')
            and text(task/'REPORT_CL286.md').count('<!-- CL286 amendment04 report ')==1)
    complete=bool(req.get('rc')==0 and result.get('passed') is True and result.get('case')==case
                  and all(r['evidence_complete'] for r in gens) and supported)
    return dict(attempt_record=started,desktop_exists=safe(root).is_dir(),rc=req.get('rc'),generations=gens,
                publications=publications,final_comparison=cmp,raw_comparison_matches=bool(cmp and rawcmp==cmp),
                native_error=(doc(rec/'native.after.json') or {}).get('error'),result=result or None,
                evidence='completed with retained evidence' if complete else 'incomplete' if started else 'no attempt record')
def main():
    start=doc(LOCAL/'STEP0.json')
    expected=[C849/'s7_f4_01',C849/'s8_f4_01',S9,PROJECT/'c849F4a',ACTIVE]
    if set(map(Path,start['snapshots']))!=set(expected):raise ValueError('baseline root set changed')
    per_tree={str(p):differences(p,start['snapshots'][str(p)]) for p in expected}
    members=[]
    for row in start['candidate_members']:
        p=Path(row['path'])
        if not any(r in p.parents for r in AUTH_ROOTS[-2:]):raise ValueError('candidate member outside scope')
        actual=digest(p) if safe(p).is_file() else None
        members.append(dict(path=str(p),expected=row['expected'],actual=actual,match=actual==row['expected']))
    cases={}
    for case in CASES:
        try:cases[case]=case_result(case)
        except (ValueError,KeyError,TypeError,OSError) as exc:
            cases[case]={'evidence':'unresolved evidence','audit_error':repr(exc)}
    commands={}
    for label in ('00_nvidia_smi','01_current_readback',*CASES):
        commands[label]={s:doc(SSH/(label+'.'+s+'.json')) for s in ('before','after')}
        err=SSH/(label+'.stderr.txt')
        commands[label]['stderr_tail']=text(err).splitlines()[-5:]
    entry=DISPATCH/'execution_records'
    wrapper={name:{'exit':text(entry/(name+'.exit.txt')).strip() or None,
                   'stderr_tail':text(entry/(name+'.stderr.txt')).splitlines()[-10:]} for name in ('ACTIVATE','ENTRY')}
    out=dict(step0_sha=digest(LOCAL/'STEP0.json'),preservation=per_tree,candidate_members=members,cases=cases,
             commands=commands,wrapper=wrapper,aggregate=doc(FUTURE/'ALL_F4_RESULT.json'),
             original_tool_refusal=doc(LOCAL/'TOOL_REJECTION.json'),
             first_nonzero_command=next((k for k,v in commands.items() if v['after'] and v['after'].get('rc')!=0),None))
    with (LOCAL/'POSTRUN_EVIDENCE.json').open('x',encoding='utf8') as f:json.dump(out,f,indent=2,ensure_ascii=False)
    print(json.dumps({case:r['evidence'] for case,r in cases.items()}))
if __name__=='__main__':main()
