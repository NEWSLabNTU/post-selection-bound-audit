"""PC-only acceptance of the pinned candidate. No call to main.execute or a real provider."""
from pathlib import Path
import sys,os,hashlib,json
HERE=Path(__file__).resolve().parent
T5=HERE.parents[3]
NDP=T5/'cl1330_keyan10/ndp'
ORIGIN=T5/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_ndp_origin'
ENTRY=NDP/'s5_staged/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
os.environ.update(CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')
sys.path[:0]=[str(x) for x in (HERE,HERE.parent,ENTRY,NDP,ORIGIN)]
import entry30 as t
import bind_pc,training30,env_link_pc,accept30
code,header=t.version()
print('version',len(code),len(header))
from types import SimpleNamespace as NS
from copy import deepcopy
from contextlib import nullcontext
import main,receipt_args,receive30,paper1309,parent30,same_pass,tables29,basis1308
if not __debug__:raise RuntimeError('fixtures need checks')
seeds=t.SEEDS
sha=t.sha
def fixture(k):return sha(('fixture-only:'+k).encode())
def reject(f,*args):
    try:f(*args)
    except ValueError:return
    raise AssertionError('unexpected match')
def forbidden(*args,**kw):raise AssertionError('forbidden fixture access')

# This fixture has no authority, no provider, no output location, and no credentials.
source=(NDP.parent/'records/numeric_sources_ndp_r2.json').read_bytes()
src=env_link_pc.fields(source)
reader=(NDP/'s5_staged/code/code.json').read_bytes()
historical=(NDP.parent/'records/fixed_output_scope.json').read_bytes()
record=dict(host='241',versions='fixture',precision='fixture',layout='fixture',
            record_sha256=fixture('reader'),record_lines='fixture')
inv=env_link_pc.prepare(source,reader,record)
links={k:fixture(k) for k in bind_pc.EXTERNAL}
links['numeric_inventory_sha256']=sha(inv)
env={s:dict(x['fixed'],gpu=x['producer']['gpu'],host=x['producer']['producer'],layout=x['layout'])
     for s,x in src['per_seed'].items()}
cfg,_=bind_pc.fields()
cfg.update(links,training_status={str(s):'available' for s in seeds},review_only=False)
pin=main.identity(cfg)
checked=dict(links,reader_manifest_bytes=reader,reader_record=record,source_map_bytes=source,
             source_map_sha256=sha(source),environment=deepcopy(env),closed=fixture('closed'),restricted=fixture('restricted'))
proof=dict(reader=code,ledger_refs=cfg['ledgers'],environment=env,k6_receipt=links['positive_control'],
           method='S5',fixed_output=sha(historical),fixed_output_bytes=historical,
           fixed_review=dict(links,source_scope=sha(historical),noise=False,cross_environment_pair=False,
                             same_seed_ledger_window_only=True))
proj=dict(bind_pc.MATCH,rows=[None]*107,events=[None]*24,closed=checked['closed'],restricted=checked['restricted'],
          zero_proven=False,release=False,certified=False)
t.evidence_link(cfg,proof,checked,proj,inv,code)
reject(t.evidence_link,cfg,proof,checked,proj,source,code)
reject(t.evidence_link,cfg,proof,checked,dict(proj,closed=fixture('wrong')),inv,code)
refs=(ENTRY/'train_refs.json').read_bytes()
match=(ORIGIN/'T1_SOURCE_MATCH.json').read_bytes()
_,files,marker=training30.catalog(refs,match)
admission=dict(source_map_sha256=sha(source),marker_sha256=marker,binding=pin,
               files=files,profiles={str(s):dict(status='pending') for s in seeds})
host=NS(scope='T1',released=lambda *a:False,verify=forbidden,verified_evidence=forbidden,
        audited_inputs=lambda _:proof,reserve=forbidden,source_matches=forbidden,accept=forbidden)
kwargs=dict(reviewed=checked,projection=proj,inventory=inv,admission=admission,train_refs=refs,source_match=match,
            load_once=forbidden,primary=forbidden,supplement=forbidden)
dormant,state,rec=t.bind(cfg,pin,host,object(),**kwargs)
assert callable(dormant) and not rec.started and not state.primary_accepted
del dormant
print('actual parent30.bind + training30.bind + env_link_pc.compare. No handoff or table fetch.')
# Verify ordered delegation only: mock methods never return a real training table or source.
calls=[]
train=NS(training_disposition=lambda *a: True,bound_table=forbidden,
         training_profile_disposition=lambda p,s,c:calls.append(s),finish=lambda:tuple(calls)==seeds)
r=t.Runtime(host,pin,cfg,train,None,checked,proj,inv,code)
r.audited_inputs(pin)
reject(r.reserve(pin,seeds[0],'T1').__enter__)
for s in seeds:r.training_profile_disposition(pin,s,cfg['ledgers'][str(s)]['checkpoint'])
assert r.finished
host.reserve=lambda *a:nullcontext(object())
host.accept=lambda s,h:True
reject(r.reserve(pin,seeds[1],'T1').__enter__)
for s in seeds:
    with r.reserve(pin,s,'T1'):r.accept(s,fixture(str(s)))
reject(r.reserve(pin,seeds[0],'T1').__enter__)
assert tuple(r.receipts)==seeds

# Real registered aggregate math with six in-memory invented scenes, no ledger or fit.
def run(ids,fail=False):
    products=[]
    for j,s in enumerate(seeds):
        scenes=[]
        for i in range(6):
            a=1.+i/8
            z=dict(C_eval=a,N6=a+1,S=a+3+j,W4=1.,W1=3.+j,W2=2.+j,W3=a-0.75,
                   S_action=['R',1,0],S_abstain=False,other_totals={})
            scenes.append({'id':str(i),'fold':i%5,'index':i,'actions':[['R',1,0]],'action_ade':[500.],
                           'F0-29':z,'F0-36-weight6':dict(z,W3=None)})
        products.append(dict(seed=s,model='NDPNet',gate={'pass':s in ids},scope='T1',W3_status='available',
                             census=[[str(i),True] for i in range(6)],scenes=scenes))
    P=[x for x in products if x['gate']['pass']]
    n=len(P)
    m=main.draws.build_matrix(6)
    j=dict(model='NDPNet',passing=list(ids),n_passing=n,gates=[p['gate'] for p in products],
           status='joint' if n>=2 else 'seed only' if n else 'archive only',
           label='two of three registered seeds pass' if n==2 else str(n)+' of three registered seeds pass',
           per_seed={str(x['seed']):main.ws([x],m,False) for x in P})
    if n>=2:j.update(main.ws(P,m,True))
    private=basis1308.combine(P,j,m,'F0-29',main.draws)
    sink=paper1309.PaperSummary(pin,'NDPNet')
    rt=NS(scope='T1',paper_summary=sink)
    def fake_execute(config,p,r,out):
        assert config is cfg and p==pin and r is rt and out is sentinel
        assert sink(pin,paper1309.build(j,private))
        if fail:sink.side21_error='fixture'
        else:sink.side21=tables29.t1(products,j,1e-9)
        return j
    seen=[]
    def first(scope,p,name,passed,rows):
        assert rows is sink.rows and passed==ids and not seen
        seen.append('primary')
        return True
    def side(text):
        assert seen==['primary']
        seen.append('extra')
        return True
    sentinel=object()
    rec=accept30.Receipt(pin,sink,cfg['training_status'],header,first,side)
    args,st=receipt_args.arguments(NS(identity=main.identity,execute=fake_execute),paper1309,receive30,
                       cfg,pin,rt,sentinel,rec.first,rec.extra,parent30.require_refs(cfg))
    if fail:
        reject(same_pass.k31,*args)
        assert seen==['primary'] and st.primary_accepted and not st.supplement_called
        return
    assert same_pass.k31(*args) is j
    assert seen==['primary','extra'] and st.primary_accepted and st.supplement_ack and rec.side=='complete'
    assert len(sink.rows)==8*(n+int(n>=2))
    if n:
        broken=list(sink.rows)
        w=broken[4]
        broken[4]=w[:8]+(w[8]+1,)+w[9:]
        reject(accept30.primary,ids,tuple(broken),cfg['training_status'])
        reject(accept30.primary,ids,sink.rows,dict(cfg['training_status'],**{str(ids[0]):'pending_absent'}))
        reject(rec.first,'T1',pin,'NDPNet',ids,sink.rows)
    print('synthetic passers',n,'main',len(sink.rows),'supplement',len(header),'columns')
for ids in ((),(seeds[1],),(seeds[0],seeds[2]),seeds):run(ids)
run(seeds,True)
print('Primary preserved on supplement failure. Synthetic only. No reserve on real runtime or main.execute.')
