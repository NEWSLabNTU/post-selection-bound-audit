"""Full 2915-window scalar tail from replicated, already saved synthetic results."""
from pathlib import Path
import collections,copy,csv,hashlib,json,os,resource,sys,time
ROOT=Path(__file__).resolve().parent;SOURCE=ROOT.parent/'cl540_p2_02';CODE=SOURCE/'amendment04'
sys.path[:0]=[str(CODE),str(SOURCE/'test_sources')]
def guard(event,args):
    if event=='open' and args and isinstance(args[0],(str,bytes)):
        p=Path(os.fsdecode(args[0]))
        if p.suffix.lower() in ('.h5','.hdf5','.npz') or p.name in ('DEV_TRUTH_ACCESS_LOG.md','LEDGER.jsonl'):raise RuntimeError('P7 only scalar files')
        if args[2]&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND) and not p.resolve().is_relative_to(ROOT):raise RuntimeError('P7 writes outside own fixture')
sys.addaudithook(guard)
import cl286_truth as T
from cl286_roles import Roles
A=T.AN
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):
    with p.open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
def rows(p):
    with p.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
def expand(values):
    grouped=collections.defaultdict(list)
    for r in values:grouped[r['window_id']].append(r)
    assert set(grouped)=={'w'+str(i) for i in range(7)}
    out=[]
    for i in range(2915):
        src='w'+str(i%6 if i<2455 else 6)
        for old in grouped[src]:out.append(dict(old,window_id='w%04d'%i))
    return out
copied={};inventory=[]
def expand_file(src,dst):
    values=expand(rows(src));dst.parent.mkdir(parents=True,exist_ok=True)
    with dst.open('x',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(values[0]));w.writeheader();w.writerows(values)
    copied[str(src)]=str(dst);inventory.append(dict(source=str(src),source_sha256=sha(src),target=str(dst),sha256=sha(dst),rows=len(values)))
    return values
if __name__=='__main__':
    start=time.monotonic();cfg=json.loads((CODE/'config.json').read_bytes());binding=json.loads((SOURCE/'fixture_bindings.json').read_bytes())
    cfg=copy.deepcopy(cfg);binding=copy.deepcopy(binding);cfg['windows']=2915;cfg['replaceable']=2455;cfg['paths']['data']=str(ROOT/'data')
    provenance={};search={};shares={};extras={};run_dir=ROOT/'report';run_dir.mkdir()
    for seed in A.SEEDS:
        src=binding['seeds'][seed]
        for name in ('actions','windows'):
            old=Path(src[name]);new=ROOT/'orig'/seed/(name+'.csv');vals=expand_file(old,new);src[name]=str(new)
            if name=='windows':assert len(vals)==2915 and sum(int(r['L_w'])>0 for r in vals)==2455
        src['support_windows']=src['windows']
    for pair in ('p12','p13','p23'):
        old=Path(binding[pair]);new=ROOT/'pairs'/(pair+'.csv');expand_file(old,new);binding[pair]=str(new)
    for seed in A.SEEDS:
        for ai,eps in enumerate(A.EPS):
            old=SOURCE/'inputs/data/N2'/seed/str(ai);new=ROOT/'data/N2'/seed/str(ai)
            for name in ('scoring/actions.csv','scoring/windows.csv','out/window_cross.csv'):
                vals=expand_file(old/name,new/name)
                if name!='scoring/actions.csv':assert len(vals)==2915 and sum(int(r['L_w'])>0 for r in vals)==2455
            ix=list((s,e) for s in A.SEEDS for e in A.EPS).index((seed,eps))+1
            provenance['CL168 '+seed+' '+str(eps)]={str(new/'out/window_cross.csv'):sha(new/'out/window_cross.csv')}
            provenance['B'+str(ix)]={str(new/'scoring'/n):sha(new/'scoring'/n) for n in ('actions.csv','windows.csv')}
    for entry in binding['files'].values():
        if entry['path'] in copied:entry['path']=copied[entry['path']];entry['sha256']=sha(Path(entry['path']))
    roles=Roles(cfg,binding);roster=roles.roster(A.SEEDS[0]);db=A.DayBundle(roles.SI,roles.city,[r['vehicle_day'] for r in roster.values()]);V_ok=True
    for i,seed in enumerate(A.SEEDS,1):
        reference=json.loads((SOURCE/'truth_run_01'/('A'+str(i)+'.result.json')).read_bytes());reduced=json.loads(Path(reference['path']).read_bytes())
        data={(r['method'],r['index']):expand(r['values']) for r in reduced['rows']}
        search[seed]=T.search_summary(roles,seed,data,db)
    receipts=[]
    for i,role in enumerate(['A1','A2','A3']+[p+str(j) for j in range(1,7) for p in ('B','C')]):
        r=json.loads((SOURCE/'truth_run_01'/(role+'.actual.json')).read_bytes());r.update(opens=0,gets=0,closes=0,unique_windows=0,kind='P7 scalar placeholder; no access');receipts.append(r)
    preparation=time.monotonic()-start
    tail=ROOT/'p7_production_tail.py';exec(compile(tail.read_text(encoding='utf-8'),str(tail),'exec'),T.__dict__)
    report_start=time.monotonic();report=T.p7_tail(roles,binding,provenance,search,shares,extras,db,V_ok,receipts,run_dir);elapsed=time.monotonic()-report_start
    checks=[]
    def check(name,ok):
        checks.append(dict(name=name,ok=bool(ok)))
        if not ok:raise AssertionError(name)
    check('search rule',report['search_rule']==('N1-1',['N1']))
    check('retest rule',report['retest_rule']==('N2-3',None))
    for seed in A.SEEDS:
        for method in A.METHODS:
            for amp in roles.F.AMPS[method]:check(seed+'/'+method+'/'+str(amp)+' positive count',report['search'][seed][method][str(amp)]['n_replaceable']==2455)
        for eps in A.EPS:
            r=report['retest'][seed][str(eps)];check(seed+'/'+str(eps)+' denominator',r['same_action'][1]==2455)
            for field,want in [('R',.75),('T′',.25),('S′',2/3),('H̄′/H̄',.5)]+([('T',.375),('S',.6)] if eps==.1 else []):check(seed+'/'+str(eps)+'/'+field,abs(r[field]['point']-want)<1e-12)
    text=(run_dir/'REPORT_CL286.md').read_text(encoding='utf-8');check('no star arrays','"star"' not in text)
    decoded=json.loads(text.split('\n```json\n')[1].rsplit('\n```',1)[0]);check('complete JSON report',len(decoded['accesses'])==15)
    result=dict(passed=True,windows=2915,positive_windows=2455,production_tail_seconds=elapsed,preparation_seconds=preparation,peak_rss_bytes=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*1024,checks=checks,inputs=inventory,report_sha256=sha(run_dir/'REPORT_CL286.md'),tail_sha256=sha(tail),production_truth_sha256=sha(CODE/'cl286_truth.py'),real_truth_opens=0,synthetic_opens_this_test=0,role_spawns=0,full_sequence=False,P32_nonempty=False)
    save(ROOT/'P7_RESULT.json',result);print('CL540_P7 '+json.dumps(result),flush=True)
