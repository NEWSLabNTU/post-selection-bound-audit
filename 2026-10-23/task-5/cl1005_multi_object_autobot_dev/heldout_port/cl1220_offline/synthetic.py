"""PC synthetic only. No application entry point, real paths or real provider."""
import hashlib,io,json,sys,os,re,runpy,ast
from types import SimpleNamespace as NS
from pathlib import Path
from unittest.mock import patch
import numpy as np
import offline1220 as x
stats=NS(**runpy.run_path('../../../cl999_heldout_protected_build_prep/exec_glue/cl999g/s04/code/join_stats.py'))
print(sys.version,np.__version__)
def refuses(f):
    try: f()
    except (ValueError,KeyError): return
    raise AssertionError('expected refusal')

def row(k,key):
    objects=[dict(id=i,valid=True,padding=False,type='VEHICLE',xy=[18.,24.]) for i in range(k)]
    extra=[dict(id=100,valid=False,padding=False,type='VEHICLE',xy=None),
           dict(id=101,valid=True,padding=False,type='OTHER',xy=[0,0]),
           dict(id=102,valid=True,padding=False,type='VEHICLE',xy=[30.01,0]),
           dict(id=103,valid=True,padding=False,type='VEHICLE',xy=[0,0]),dict(padding=True)]
    return dict(key=key,frame=20,context=objects[:2]+extra,candidates=objects[2:],ego=103,
                expected_non_ego_ids=list(range(k))+[100,101,102])
keys=list('abcde')
rows=[row(k,key) for k,key in zip([0,4,5,9,10],keys)]
assert x.bind(keys,rows)[1].tolist()==[0,0,1,1,2]
for bad in [rows[:-1],rows[::-1],rows+[rows[0]],[dict(rows[0],frame=21)]+rows[1:],
            [dict(rows[0],candidates=rows[0]['context'])]+rows[1:],
            [dict(rows[0],expected_non_ego_ids=[])]+rows[1:]]:
    refuses(lambda:x.bind(keys,bad))
print('PASS history, exact 30m, cutpoints, empty opportunity, missing/duplicate/order')
def snippets(v):
    src=Path('reh/'+v).read_text(encoding='utf8')
    g={'os':os,'re':re}
    exec(src[src.index('def walk'):src.index('def jl(')],g)
    return g
strict=snippets('check_run.py')
modern=snippets('check_run_2.py')
tok={'date':[f'1988-01-0{i}'.encode() for i in range(1,5)],'window key':[b'mock-secret-identifier']}
assert all(modern['planted'](tok).values())
for sep in (b'-',b'.',b''):
    for t in tok['date']:
        b=b'_'+t.replace(b'-',sep)+b'_'
        assert modern['found']('date',tok['date'],b)==1
        refuses(lambda:x.adjudicate(b,tok['date']))
d=tok['date'][0].replace(b'-',b'')
for b in (b'1'+d,d+b'1',b'1'+d+b'_',b'_'+d+b'1'):
    refuses(lambda:x.adjudicate(b,tok['date']))
blob=b'1'+d+b'2'
assert x.adjudicate(blob,tok['date'])==[(1,True,True)]
for checker,expected in [(strict,1),(modern,0)]:
    with patch.dict(checker,walk=lambda _:['fake'],open=lambda *a:io.BytesIO(blob)),patch('zipfile.is_zipfile',return_value=False):
        assert checker['count']([],tok)=={'date':expected,'window key':0}
print('PASS both Q10 counters, planted formats, two-sided-only exception')
calls=[]
class Fake:
    leaf=os.path.abspath('fictional/leaf')
    def signed_count_log_once(self,op,path,purpose):
        assert purpose==x.PURPOSE and op not in calls
        calls.append(op)
    def complete_outside(self,r):calls.append('receipt')
    def audit_memory(self,b):assert not x.memory_names(b,tok,modern['found'])
    def history(self):return rows
    def preflight(self,*args):pass
provider=Fake()
run=NS(a=NS(mode='standin'),offline_provider=provider,root=os.path.abspath('ordinary/run'),cfg={'write_all_action_errors':True})
refuses(lambda:x.prepare(run,NS(keys=keys)))
run.cfg['write_all_action_errors']=False
x.prepare(run,NS(keys=keys))
n=150
loss={s:{a:np.full(n,10.) for a in x.ARMS} for s in x.SYSTEMS}
sent=[]
def opening(path,flags,mode):
    assert mode==0o600 and flags&os.O_EXCL and flags&os.O_WRONLY
    calls.append('open')
    return 21
def mkdir(p,mode):
    assert mode==0o700
    calls.append('created')
def writing(fd,b):
    sent.append(b)
    return len(b)
with patch('os.open',opening),patch('os.mkdir',mkdir),patch('os.write',writing),patch('os.close'),patch('os.fsync'),patch('builtins.open',side_effect=AssertionError):
    r=x.retain(provider,loss,n)
assert calls==['mkdir','created','create-exclusive','open','receipt'] and len(sent)==1
assert r==dict(bytes=len(sent[0]),readback=False,write_sha256=hashlib.sha256(sent[0]).hexdigest())
with np.load(io.BytesIO(sent[0]),allow_pickle=False) as z:
    assert len(z.files)==21 and all(z[k].shape==(n,) for k in z.files)
print('PASS memory-only 21 means arrays, signed-count simulation, one exclusive open, digest, modes requested, Top-1 off')
day=np.repeat(np.arange(5),30)
rec=day*2+(np.arange(n)%30>=6).astype(int)
g=np.arange(n)%3
L=(np.arange(n)%30>=6).astype(int)
pop=NS(n=n,keys=list(range(n)),vday=day.tolist(),day=day,rec=rec,recording=rec.tolist(),city=['mock']*n,L=L,v0=np.ones(n))
for j,s in enumerate(x.SYSTEMS):
    loss[s]['S']+=L*(1-g)*(j+1)
def primary(v):
    return np.mean(list(v.values()),axis=0).tolist()
a=x.summarize(pop,(tuple(pop.keys),g),loss,stats,primary)
assert a['common_day']==[-1.,-2.,-3.] and a['bins'][0]['p']==.5
assert a['bins'][0]['conditional']==[1.,2.,3.]
assert np.allclose([z['paired'][-1]['E'] for z in a['bins']],[1,0,-1])
assert np.allclose(sum(np.array(z['contribution']) for z in a['bins']),a['all'])
assert a['high_low'][-1]['G']==2 and x.pair(-1,[-3,2])['G_interval']==[-2.,3.]
assert a['high_low'][-1]['E_interval']==[-3.6,-0.4]  # two draws per day, ten Bernoulli trials
assert np.isnan(x.paired({0:np.full((1,3,3),np.nan)},{0:[0]})).all()
loss[x.SYSTEMS[0]]['S'][0]+=1
refuses(lambda:x.summarize(pop,(tuple(pop.keys),g),loss,stats,primary))
print('PASS 10000 synchronized paired draws, 5 days, unequal recording sizes, signs, contributions, empty draws and L=0 refusal')
s=Path('v2/ho_label.py').read_text(encoding='utf8')
old=Path('../code/v2/ho_label.py').read_text(encoding='utf8')
def block(a):return a[a.index("R.at('check_registered')"):a.index("R.at('main_scores')")]
assert block(s)==block(old) and 'raise U.CheckStop' in block(s)
order=['extension.prepare','reader.read(pop.keys)',"R.at('check_registered')","R.at('main_scores')",'extension.retain','R.main_sealed = True',"R.at('descriptive_forwards')",'extension.summarize']
assert [s.index(i) for i in order]==sorted(s.index(i) for i in order)
assert s.count('reader.read(pop.keys)')==1 and 'ALL_ACTION_ERRORS.npz' not in s
for p in ['v2/ho_reader.py','launch/make_release.py','launch/ho_access_log.py']:
    assert x.PURPOSE in Path(p).read_text(encoding='utf8')
print('PASS static Q5 same refusal block, one reader, seal before descriptive before scene, purpose consistency')
