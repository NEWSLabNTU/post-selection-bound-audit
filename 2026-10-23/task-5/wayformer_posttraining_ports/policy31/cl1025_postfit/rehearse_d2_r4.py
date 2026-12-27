"""CL1025 A, Windows CPU synthetic-only end-to-end witness. No production input."""
from pathlib import Path
import csv, errno, hashlib, json, os, subprocess, sys, tarfile
from collections import Counter
from types import SimpleNamespace
import d2_dayseries as day
import d2_synth_ref as ref

base=Path(__file__).resolve().parent
t=base.parents[2]
r=base/'synthetic_a04'
runtime=r/'runtime'
archive=base.parent/'cl1012_r1'/'CL1012_RUNTIME.tar.gz'
delta=t/'cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_real_01/DELTA_WF.json'
os.environ.pop('CL162_REAL_LABEL_UNLOCK',None)
os.environ['CUDA_VISIBLE_DEVICES']=''
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,x): p.write_text(json.dumps(x,sort_keys=True),encoding='utf-8')
def expect(name,check,actual):
    print(name, 'observed=',actual, 'expected=',check, flush=True)
    if actual!=check: raise RuntimeError(name)
def blocked(name,argv,needle):
    try: act=day.main(argv)
    except (ValueError,FileExistsError) as e:
        expect(name,True,needle in str(e))
    else: expect(name,needle,act)

r.mkdir(exist_ok=False)
(r/'CL1025_SYNTHETIC_ONLY').write_text('CL1025 synthetic fixture\n',encoding='ascii')
with tarfile.open(archive) as a:
    for m in a.getmembers():
        if m.isfile() and (m.name.startswith(('policy31/','wfledger/')) or m.name in ('inputs/stat_inference.py','score_store.py')):
            f=runtime/m.name
            if not f.resolve().is_relative_to(runtime.resolve()): raise ValueError(m.name)
            f.parent.mkdir(parents=True,exist_ok=True)
            with f.open('xb') as dst: dst.write(a.extractfile(m).read())
print("RUNTIME_ARCHIVE_SHA",sha(archive),flush=True)
sys.path.insert(0,str(runtime))
import numpy as np
from policy31 import features_v1
from policy31.one_window_smoke import synthetic_window
from policy31.variants_v12 import core as C
from policy31 import labels as LB
from policy31.cl1012_r1.run_pipeline_r4 import write_actions
from wfledger.history import save_cache
from dataclasses import replace
from d2_f1 import mapping_facts

cities=['boston','las_vegas','pittsburgh','singapore','\u672a\u8a8d\u8b49']
windows,folds=[],{}
for f,city in enumerate(cities):
    vd=f'2099.12.{f+1:02}_veh-{f%3}'
    folds[vd]=city
    for j in range(f+3):
        w=synthetic_window()
        l=(0,1,2,3)[j%4]
        slots=w.slot_ids if l else w.slot_ids[:9]+(None,)*23
        s0={k:v.copy() for k,v in w.s0.items()}
        if not l:
            for v in s0.values(): v[9:]=0
        windows.append(replace(w,key=dict(w.key,recording_id=f'FABRICATED_rec_{f}',anchor_us=len(windows)),
                               vehicle_day=vd,slot_ids=slots,s0=s0,candidate_ids=tuple(f'cand{k}' for k in range(l)),
                               candidates={k:np.repeat(v[:1],l,axis=0) for k,v in w.candidates.items()}))
cache=r/'history'; fp=r/'folds.csv'; features=r/'features'
ids={k:hashlib.sha256(('CL1025 '+k).encode()).hexdigest() for k in
    ('h5_sha256','window_manifest_sha256','projection_sha256','source_sha256')}
cache_sha=save_cache(cache,windows,ids)
fp.write_text('vehicle_day,city_stratum,fold\n'+''.join(f'{d},{c},{i}\n' for i,(d,c) in enumerate(folds.items())),encoding='utf-8')
expect('FEATURE_BUILD',0,features_v1.main(['--cache',str(cache),'--cache-index-sha256',cache_sha,'--folds-csv',str(fp),
                                           '--folds-sha256',sha(fp),'--out',str(features)]))
labels=r/'labels'; LB.make_synthetic(str(features),str(labels),'noise',966)
actions=r/'actions'; actions.mkdir(); selections=r/'selection'; selections.mkdir()
dev=C.Dev(str(features),verify=True,load_x=False)
for s,seed in enumerate(C.SYSTEMS):
    for pol,fam in [('P_del','del'),('G_direct','swap')]:
        ac=C.Actions(dev,fam)
        for e in np.flatnonzero(dev.repl):
            ac.g[e]=True
            row=int(dev.row_off[dev.widx[e]])+s
            ac.o[e]=dev.row_o[row]
            if fam=='swap': ac.row[e]=row
        write_actions(actions/f'{pol}_s{seed}.csv',dev,ac)
        dump(selections/f'{pol}_s{seed}.json',{'oof_actions_sha256':ac.digest()})
si=runtime/'inputs/stat_inference.py'; rp=r/'reference.json'
same=['--fixture-root',str(r),'--code',str(runtime),'--features',str(features),'--labels',str(labels),
      '--actions-dir',str(actions),'--delta-lock',str(delta),'--stat-inference',str(si)]
expect('SYNTHETIC_REFERENCE',0,ref.main(same+['--out',str(rp)]))
args=same+['--selection-dir',str(selections),'--reference',str(rp)]
good=r/'d2_good'
expect('D1-D6_POSITIVE',0,day.main(args+['--out',str(good)]))
try:
    day.main(args+['--out',str(good)])
except FileExistsError as exc:
    reported=Path(exc.filename).resolve() if exc.filename is not None else None
    print('D5_OS_REFUSAL',type(exc).__name__,exc.errno,reported,flush=True)
    expect('D5_EXISTS',True,exc.errno==errno.EEXIST and reported==good.resolve())
else:
    expect('D5_EXISTS',True,False)
badlock=r/'wrong_delta.json'; dump(badlock,{'delta_wf_mm':3.1852250056378315})
blocked('D2_WRONG_DELTA',args+['--delta-lock',str(badlock),'--out',str(r/'d2_wrong_delta')],'lock digest mismatch')
blocked('D3_OTHER_ROOT',args+['--actions-dir','/home/thsxw/cl131/policy_real_cl231/runs/own/actions','--out',str(r/'d2_other')],'non-rehearsal input/output actions_dir')
# Change a single slot ID, retaining all rows and other fields.
other=r/'actions_slot'; other.mkdir()
for p in actions.glob('*.csv'): (other/p.name).write_bytes(p.read_bytes())
p=other/'P_del_s20261006.csv'
with p.open(encoding='utf-8',newline='') as f: table=list(csv.reader(f))
first=next(row for row in table[1:] if row[3]=='1'); first[4]=str(1+int(first[4])%31)
with p.open('w',encoding='utf-8',newline='') as f: csv.writer(f,lineterminator='\n').writerows(table)
blocked('D4_CHANGED_SLOT',args+['--actions-dir',str(other),'--out',str(r/'d2_wrong_slot')],4)
# Reference generated independently from registered equal-day formula. Change one day weight
# and regenerate both duplicate P7 views of a single point so comparator, not shape, rejects it.
doc=json.loads(rp.read_bytes())
with (good/'day_table.csv').open(encoding='utf-8',newline='') as f:
    days=[float(row['theta1']) for row in csv.DictReader(f) if row['system']=='20261006']
wrong=(sum(days)+days[0])/(len(days)+1)
doc['policies']['P_del']['per_system']['20261006']['4_theta1']['value']=wrong
wr=r/'reference_one_weight_changed.json'; dump(wr,doc)
blocked('D1_ONE_DAY_WEIGHT',args+['--reference',str(wr),'--out',str(r/'d2_bad_ref')],3)
expect('D1_NO_DAY_OUTPUT',False,(r/'d2_bad_ref/day_table.csv').exists())
def run(n,*a):
    expect(n,0,subprocess.call([sys.executable,'-B',str(base/(n+'.py'))]+list(map(str,a)),cwd=base))
run('d2_selftest_p7_daylevel','--run-dir',good,'--eval-windows',features/'eval_windows.csv','--out',r/'D6.txt')
facts=r/'f1_facts.json'; dump(facts,mapping_facts(list(folds),folds))
run('d2_f1','--day-table',good/'day_table.csv','--facts',facts,'--out',r/'f1')
print('CL1025_D2_SYNTHETIC_PASS')
