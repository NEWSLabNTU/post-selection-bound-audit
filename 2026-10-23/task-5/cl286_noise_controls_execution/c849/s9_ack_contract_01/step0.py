from pathlib import Path
import hashlib
import json
import re
import stat

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parents[1]
T5 = ROOT.parents[2]
S7 = ROOT.parent/'s7_f4_01'
S8 = ROOT.parent/'s8_f4_01'
F4 = PROJECT/'c849F4aS8'
DISPATCH = T5/'cl865_cl286_s8_next/SUPPLEMENT_CL849_S9_OFFLINE_ACK_CONTRACT_r3.md'
WANT = '0ccfd2e640db3d28e3801b9cd2995e31aba4fe148a8d9151e4a7499a8e778885'
EXPECTED_RECEIPT = 'f0d222a8527feb8c5b88bddd7bab342ae2f3da01228f6a51c49deda954088cdc'
D = {'checks': [], 'snapshots': {}, 'candidate_members': []}

def check(name, ok, **fields):
    D['checks'].append(dict(name=name, match=bool(ok), **fields))

def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024), b''):
            h.update(block)
    return h.hexdigest()

def inventory(folder):
    rows={}
    def visit(node):
        st=node.lstat()
        if stat.S_ISLNK(st.st_mode) or getattr(st,'st_file_attributes',0)&stat.FILE_ATTRIBUTE_REPARSE_POINT:
            raise ValueError('reparse entry: '+str(node))
        name=node.relative_to(folder).as_posix()
        if stat.S_ISDIR(st.st_mode):
            if node!=folder:rows[name+'/']=None
            for child in sorted(node.iterdir()):visit(child)
        elif stat.S_ISREG(st.st_mode):
            rows[name]=dict(bytes=st.st_size,sha256=sha(node))
        else:raise ValueError('unsupported entry: '+str(node))
    visit(folder)
    return rows

def read(p):return json.loads(p.read_bytes())

def validate():
    doc=sha(DISPATCH)
    receipt=DISPATCH.with_name('CLAIMS_'+DISPATCH.stem+'.txt')
    rh=sha(receipt)
    lines=receipt.read_text(encoding='utf-8').splitlines()
    check('routing and adjacent receipt',doc==WANT and rh==EXPECTED_RECEIPT and lines[-1]=='RESULT: PASS' and 'draft sha256 after fill: '+doc in lines,dispatch=doc,receipt=rh)
    if not D['checks'][-1]['match']:return
    claims=DISPATCH.read_text(encoding='utf-8').split('```claims\n')[1].split('\n```')[0].splitlines()
    check('complete bindings',[x.split(' | ')[0] for x in claims]==['C01','C02','C03','C04','C05','C06','C07','C09','C10','N01'])
    for claim in claims:
        key,kind,*args=claim.split(' | ')
        if kind=='nocode':
            check(key,key=='N01',text=args[0]);continue
        p=T5/args[0].removeprefix('T5\\').replace('\\','/')
        got=sha(p)
        check(key,kind in ('sha','exec') and got==args[1],path=str(p),expected=args[1],observed=got)
    if not all(r['match'] for r in D['checks']):return
    for root in (S7,S8,PROJECT/'c849F4a',F4):
        D['snapshots'][root.name]=inventory(root)
    prior=read(S8/'records/STEP0.json')
    for name in ('s7_f4_01','c849F4a'):
        got=D['snapshots'][name];old=prior['snapshots'][name]
        check('old tree unchanged',got==old,tree=name,count=len(got),differences=sorted(k for k in set(old)|set(got) if old.get(k,'missing')!=got.get(k,'missing')))
    prev=read(S8/'records/CLOSEOUT.json')
    pinned=prev['candidate_members']
    check('41 unique candidate paths',len(pinned)==len({r['path'] for r in pinned})==41)
    candidate_roots=[PROJECT/('amendment04_revision%d_candidate'%i) for i in (11,12)]
    for row in pinned:
        p=Path(row['path']).resolve()
        if not any(p.is_relative_to(root) for root in candidate_roots):raise ValueError(str(p))
        got=sha(p)
        D['candidate_members'].append(dict(path=str(p),expected=row['expected'],observed=got))
        check('candidate',got==row['expected'],path=str(p))
    records=F4/'records';run=F4/'task/truth_run_01'
    wraw=(records/'witness_g1.stdout.txt').read_text(encoding='utf-8')
    witness_rows=[s[len('F4_WITNESS '):] for s in wraw.splitlines() if s.startswith('F4_WITNESS ')]
    if len(witness_rows)!=1:raise ValueError('witness row count')
    w=json.loads(witness_rows[0]);initial=read(records/'initial_copy.json');before=read(records/'native.before.json');after=read(records/'native.after.json')
    prepared=read(F4/'PREPARED.json');launch=read(run/'remote_launch.json');final=read(run/'remote_final_status.json')
    baseline=(S7/'SYNTHETIC_BASELINE.md').read_bytes();blog=hashlib.sha256(baseline).hexdigest()
    lg=records/'synthetic_log_g1.md';log=lg.read_bytes();logsha=sha(lg);start=read(run/'access_start.json')
    pattern=r'^##\s*第\s*(\d+)\s*条'
    nums=lambda b:[int(i) for i in re.findall(pattern,b.decode('utf-8-sig'),re.M)]
    check('baseline and original initial copy',initial=={'number':2,'sha256':blog} and start['last']==2 and start['sha256']==before['synthetic_baseline_sha256']==blog and nums(baseline)[-1]==2,baseline=blog,initial_hash=sha(records/'initial_copy.json'))
    check('preserved generation log',log.startswith(baseline) and nums(log)==nums(baseline)+[3,4] and after['synthetic_log_sha256']==logsha and w['roles']['A2']['ack_record']['acknowledgement']['after_sha256']==logsha,observed=logsha)
    check('prepared transport and case identity',sha(F4/'PREPARED.json')==sha(PROJECT/'c849F4a/PREPARED.json') and prepared['case']=='F4a' and prepared['version']=='revision12' and w['source']['cl286_truth.py']==prepared['truth_sha256'] and w['source']['cl286_runtime.py']==prepared['runtime_sha256'],prepared_sha=sha(F4/'PREPARED.json'))
    check('original launch identity',launch==w['launch']==final['launch'] and final['terminal']==w['terminal'] and launch['generation']==w['terminal']['generation']==1 and launch['request'] and all(launch[k]==w['terminal'][k] for k in ('run_id','mode','freeze_sha256','bindings_sha256')) and all(launch[k]==prepared[k] for k in ('freeze_sha256','bindings_sha256')) and launch['run_id']=='truth_run_01' and launch['mode']=='truth' and w['terminal']['status']=='capacity_refused' and w['spawns']==['A1','A2'],request=launch['request'],launch_hash=sha(run/'remote_launch.json'))
    err=after['error']
    check('first failure remains preserved', err['type']=='KeyError' and 'run_id' in err['message'] and not prev['all_cases_accepted'])
try:
    validate()
except Exception as exc:
    check('step0 exception',False,error=repr(exc))
D['passed']=all(row['match'] for row in D['checks'])
with (ROOT/'records/STEP0.json').open('x',encoding='utf-8') as f:json.dump(D,f,indent=2)
print(json.dumps(dict(passed=D['passed'],checks=len(D['checks']),entries={k:len(v) for k,v in D['snapshots'].items()},false_checks=[r for r in D['checks'] if not r['match']])))
raise SystemExit(not D['passed'])

