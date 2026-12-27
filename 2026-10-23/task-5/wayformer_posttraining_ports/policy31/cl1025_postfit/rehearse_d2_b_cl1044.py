from pathlib import Path
import ast, csv, hashlib, json, os, shutil, subprocess, sys
from unittest.mock import patch
from d2_b_entry import verify_unlock, expected_paths, KEYS, SEEDS
from types import SimpleNamespace

base=Path(__file__).resolve().parent
names={'d2_dayseries.py':'3fe15465844e607280484c9a1c412cd46984a333a8cdc69d30c0c404812d96ea',
'd2_compare.py':'2a0a5bc47f7f927394b2ca5fe14a9c4368430e16e48d6f274065a503fcfdae7e',
'd2_lib.py':'75cd37398255d566cef150852365dcaca2a6194a76c924001f2c582a40619a8f',
'd2_synth_ref.py':'0da0c397e3abd189ec4634a9a41c2cdb49bb58c446b76146406f16f0a361ab9b',
'd2_selftest_p7_daylevel.py':'3fd8663c8db13c6411428cd077cdeb41aed8e58077354a3e65cf3feb541e63f2',
'd2_f1.py':'03de7b7f54462eea32d46540de4442c8c569fe88fd8efb574e8a81208d31a1a7',
'wf_rehearsal_input.py':'152703d263c05a2ed337b7eee2a22cd6364eb486be309ccef940b12e684708f5'}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert all(sha(base/n)==h for n,h in names.items())
a=(base/'d2_dayseries.py').read_text(encoding='utf8')
b=(base/'d2_dayseries_b.py').read_text(encoding='utf8')
def body(s):
    return ast.dump(ast.parse(s[s.index('    rep = RP.Reporter'):].replace('    ref = CMP.reference_points(load_json(a.reference))\n','').replace('\n','\n',1)).body[0]) if False else s[s.index('    rep = RP.Reporter'):].replace('    ref = CMP.reference_points(load_json(a.reference))\n','')
assert body(a)==body(b)
assert body(a)!=body(b).replace('days = q','days  = q',1)
print('B1 observed scientific suffix equal, six unchanged, extra edit would differ',flush=True)
t=base.parents[2]
fold=t/'cl162_policy_pipeline_code/code/inputs/folds.csv'
assert sha(fold)=='7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf'
with fold.open(encoding='utf8',newline='') as fl:
    names=list(dict.fromkeys(x['city_stratum'] for x in csv.DictReader(fl)))
print('fold spelling',repr(names),flush=True)
src=base/'rehearse_d2_r4.py'
assert sha(src)=='89c636701003b3edffca9954ddc5bb49073dd72b6c254c679ce2efaec88c75ec'
gen=src.read_text(encoding='utf8').split("expect('D1-D6_POSITIVE'")[0]
gen=gen.replace("r=base/'synthetic_a04'","r=base/'synthetic_b_cl1044_pc01'")
i=gen.index('cities=['); j=gen.index('\n',i)
gen=gen[:i]+'cities='+repr(names)+gen[j:]
gen=gen.replace(".write_text('CL1025 synthetic fixture\\n',encoding='ascii')", ".write_bytes(b'CL1025 synthetic fixture\\n')")
gen=gen.replace("print(\"RUNTIME_ARCHIVE_SHA\",sha(archive),flush=True)","assert sha(archive)=='551b5d0f3d986909dcd280b40556054f8ac37ebdd20693f1bd990da21bad5a9a'\nprint('RUNTIME_ARCHIVE_SHA',sha(archive),flush=True)")
os.environ.update(CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='4',OPENBLAS_NUM_THREADS='4',MKL_NUM_THREADS='4',NUMEXPR_NUM_THREADS='4')
exec(compile(gen,str(src),'exec'))
dc=r/'delta.json'; shutil.copyfile(delta,dc)
def config(ref_file,action_root=actions,wrong=None):
    paths=expected_paths(SimpleNamespace(features=features,labels=labels,reference=ref_file,
                         stat_inference=si,delta_lock=dc,actions_dir=action_root,selection_dir=selections))
    c={'mode':'pc','files':{n:sha(p) for n,p in paths.items()},'code':{
        p.relative_to(runtime).as_posix():sha(p) for p in runtime.rglob('*.py') if
        p.relative_to(runtime).parts[0] in ('policy31','wfledger','score_store.py')}}
    if wrong:c['files'][wrong]='0'*64
    p=r/('config_'+str(len(list(r.glob('config_*'))))+'.json')
    dump(p,c);return p
cfg=config(rp)
open_sig='WF31_ACTUAL_FIT_TABLE_OPEN'
def call(name,path=rp,cp=cfg,adir=actions,env=None,target=None,expected=0,needle='',payload=True):
    out=target or r/name
    run=subprocess.run([sys.executable,'-B',str(base/'run_d2_b_chain_cl1044.py'),'--f1-out',str(out.with_name(out.name+'_f1')),
        '--mode','pc','--fixture-root',str(r),'--config',str(cp),'--config-sha',sha(cp),'--code',str(runtime),
        '--features',str(features),'--labels',str(labels),'--actions-dir',str(adir),'--selection-dir',str(selections),
        '--stat-inference',str(si),'--delta-lock',str(dc),'--reference',str(path),'--out',str(out)],
        capture_output=True,text=True,encoding='utf8',env=env)
    log=run.stdout+run.stderr
    print(name, 'observed',run.returncode,log.count(open_sig),'expected',expected,int(payload),flush=True)
    print(log,flush=True)
    assert (run.returncode if expected>=0 else bool(run.returncode))==(expected if expected>=0 else True)
    assert log.count(open_sig)==int(payload) and needle in log
    return out
good=call('good')
assert (good/'day_table.csv').exists() and (good/'OPEN_BOUNDARY.json').exists()
assert 'does not assert a payload' in (good/'OPEN_BOUNDARY.json').read_text()
assert 'city' in (good/'day_table.csv').read_text(encoding='utf8')
assert any('城市未知组' in p.read_text(encoding='utf8') for p in (r/'good_f1').glob('*') if p.suffix in {'.json','.md','.txt','.csv'})
print('F1 unknown-city branch observed',flush=True)
occupied=r/'already_exists'; occupied.mkdir(); call('B3_exists',target=occupied,expected=-1,needle='output exists',payload=False)
env=dict(os.environ,CL162_REAL_LABEL_UNLOCK='')
call('B2_environment',env=env,expected=-1,needle='explicit unlock only',payload=False)
u={'format':'cl162-real-label-unlock-v1','accept_real_labels':True,'label_header_sha256':'a'*64,'slice_header_sha256':['b'*64]*3}
hd={'slices':[{'system':x,'header_sha256':'b'*64} for x in SEEDS]}
verify_unlock(u,'a'*64,hd)
try:verify_unlock(dict(u,label_header_sha256='c'*64),'a'*64,hd)
except PermissionError as er:print('B2 wrong header in memory refused:',er,flush=True)
else:raise ValueError('wrong header not refused')
cp=config(rp,wrong='actions/P_del_s20261006.csv')
call('B4_digest',cp=cp,expected=-1,needle='SHA mismatch',payload=False)
call('B4_other_root',adir=base/'unbound_actions',expected=-1,needle='outside bound',payload=False)
data=json.loads(rp.read_bytes()); del data['theta']['theta1']; miss=r/'missing_point.json'; dump(miss,data)
call('B5_missing',path=miss,cp=config(miss),expected=2,needle='pre-open reference/stats',payload=False)
data=json.loads(rp.read_bytes()); data['policies']['P_del']['per_system']['20261006']['4_theta1']['value']+=1
bad=r/'wrong_point.json'; dump(bad,data)
stop=call('B7_compare',path=bad,cp=config(bad),expected=3,needle='comparator',payload=True)
assert not (stop/'day_table.csv').exists() and not (r/'B7_compare_f1').exists()
assert all(os.environ[k]=='4' for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS')) and os.environ['CUDA_VISIBLE_DEVICES']==''
assert 'exec nice -n 19' in (base/'run_d2_b_cl1039.sh').read_text()
print('B8 local CPU threads=4 environment; nice=19 shell checked statically only',flush=True)
ef=features/'eval_windows.csv'
original=ef.read_bytes()
with ef.open(encoding='utf8',newline='') as f:
    dr=csv.DictReader(f); fields=dr.fieldnames; rows=list(dr)
i=next(i for i,row in enumerate(rows[1:],1) if row['vehicle_day']==rows[0]['vehicle_day'])
rows[i]['city_stratum']=next(city for city in names if city!=rows[0]['city_stratum'])
try:
    with ef.open('w',encoding='utf8',newline='') as f:
        dw=csv.DictWriter(f,fieldnames=fields); dw.writeheader(); dw.writerows(rows)
    rejected=call('CL1044_R_conflicting_stratum',expected=1,needle='multiple strata for a vehicle-day',payload=False)
    assert not rejected.exists() and not rejected.with_name(rejected.name+'_f1').exists()
finally:
    ef.write_bytes(original)
print('CL1044_PC_CANDIDATE_PASS',flush=True)
