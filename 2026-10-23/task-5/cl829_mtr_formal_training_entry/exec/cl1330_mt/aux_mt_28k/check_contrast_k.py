"""Single synthetic acceptance of the independent 28K projection, no entry point or transport."""
from pathlib import Path
from types import ModuleType
from copy import deepcopy,copy
from hashlib import sha256
import sys
import numpy as np
from intake_k import checked,here,t5,eq,receipt
pins={
42: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\post27.py","527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af"],
43: ["cl1329_keyan11\\b2_1226\\pc_fallback_folds_1226\\fallback.py","409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046"],
44: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_pc_1227\\segments01\\segments.py","2a99058cf594401b0f79d17d203096f3fd54cb0509b9130aa2af84d926253e09"],
45: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\paired_i.py","573e4591ced867284b1486d092a7858f6310aa55bc5e148de96e20ecefd40ad4"],
105: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\intake_k.py","28c93607739311a92b154224f56f7ed11effe6d4ce1dc3d3af5e1995f73a2d72"],
132: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_root_pc_1228\\peer28.py","64a23dca0689fd55fc846e026f7b925a698304ed2e13acfaec9cfc1337cc768d"],
133: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_root_pc_1228\\route28.py","182463c2b7b0cb53d4d4b1a61fa6f5bd440dc6ba09374ca4ba26358b3bb7d029"],
134: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_root_pc_1228\\reduce_remaining28.py","c7b5cc5f4b7a903a50a5fe1253dfb35de147ffa85f0494c533e436b0166c06f5"],
135: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_root_pc_1228\\admin27.py","1ea1cfed1553013186a514fb47da45eed843fb59852907a2f2f57578fa3afc92"],
146: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28k\\contrast_k.py","d9cab036faa29f36212f77a81739c05c6de8d9d5e5ece92d86f5724030b94a78"],
}


def load_module(i,name):
    m=ModuleType(name)
    m.__file__=str(t5/pins[i][0])
    sys.modules[name]=m
    exec(compile(raw[i],m.__file__,'exec'),m.__dict__)
    return m


def fake(label):
    return sha256(('K-local-only/'+label).encode()).hexdigest()


def make_roster():
    pool=tuple('K_%d'%i for i in range(1024))
    fold=post.folds_of(pool)
    cols=[[s for s,f in zip(pool,fold) if f==j][:5] for j in range(5)]
    ids=tuple(s for slot in zip(*cols) for s in slot)
    x=np.repeat(np.arange(5),5)
    # P10 selects the first position per fold. The near mask selects the first two.
    v=np.array([0.,0.03,1.,4.,7.])[x]
    return post.Roster(ids,post.ids_digest(ids),fake('index'),post.folds_of(ids),x!=4,ids,v),x


def members(k,seed,u):
    base=np.arange(n,dtype=np.float64)+90.
    c,g,s,d,b=post.ARMS
    active={c:r.own,g:x==1,s:(x==0)|(x==2),b:x==2}
    gain={c:r.folds+u+1,g:3+k,s:np.where(x==2,k+u+1,0),b:-1}
    if k==2:
        active[d]=x==3
        gain[d]=2
    totals={key:base+bit*gain[key] for key,bit in active.items()}
    totals['baseline']=base
    totals['S_choice']=np.where(active[s],0.,-1.)
    if k==2:
        totals['Sdonor_choice']=np.where(active[d],0.,-1.)
    counts={key:dict(acted=int(bit.sum()),abstained=int((r.own&~bit).sum()),
                     not_replaceable=int((~r.own).sum())) for key,bit in active.items()}
    flags={**active,'replaceable':r.own}
    main={'W1':totals[s]-base,'W4':totals[b]-base,'W2':totals[s]-totals[b]}
    origin=fake(peer.ROLES[k]+'/'+str(seed))
    head=dict(seed=seed,index=r.index,source=origin,gate={'pass':True},version=1)
    headers=[dict(head,arm=post.ST,unit='mm',table={'resampling':dict(
                   indices_sha256=prefix,scenarios=n,replicates=2000)}),
             dict(head,arm=post.AC,order_sha256=r.order_sha256,counts=counts),
             dict(head,arm=post.PR,eps=eps,native27=dict(windows=n,acted=10,
                                                      abstain_nonempty=10,empty_swap=5))]
    parts=[]
    wire={}
    for h,values in zip(headers,(totals,flags,main)):
        h['arrays']=[[name,[n]] for name in values]
        arrays={key:np.array(v,dtype='<f8') for key,v in values.items()}
        wire[h['arm']]=route.wire(h)+b'\n'+b''.join(a.tobytes() for a in arrays.values())
        parts.append((h,arrays))
    state=dict(seed=seed,index=r.index,receipts={'F':origin,
                       **{key:post.digest(blob) for key,blob in wire.items()}})
    return tuple(parts),wire,state,origin


def rejection(label,fn,exc,expected):
    code='not-rejected'
    try:
        fn()
    except exc as e:
        code=str(e)
    eq(label,code,expected)


def verify_case(k,role):
    seeds=post.SEEDS if k==2 else post.SEEDS[:1]
    mode='three' if k==2 else 'pre06'
    records,wire,handed,origins={},{},{},{}
    for u,seed in enumerate(seeds):
        records[seed],wire[seed],handed[seed],origins[seed]=members(k,seed,u)
    validate=post.checked_rows if k==2 else api['single_checked_rows']
    rows=validate(records,seeds,r.own,r.folds,{})
    def calc(items):
        return adapter.expected(post,witness,role=role,roster=r,rows=items,
                                draws=M,receipts=origins)
    expected=calc(rows)
    names=['middle_high','stationary'] if k<2 else ['fallback','folds','middle_high','stationary']
    eq(role+' projection',sorted(expected),names)
    eq(role+' hand masks',[expected['stationary'][a]['groups']['low']['S']['n']
                            for a in ('P10','near_stationary')],[5,10])
    if k<2:
        bad=list(rows)
        field,why=('source','identity') if k==0 else ('order_sha256','unit-order')
        bad[0]=(*rows[0][:3],{**rows[0][3],field:fake('one-field')})
        rejection(role+' '+field,lambda:calc(bad),post.Stop,why)
    else:
        for u,seed in enumerate(seeds):
            for f in range(5):
                step=f+u+1
                eq('hand fold %s/%s'%(u,f),expected['folds'][str(seed)][str(f)],
                   dict(n_O=3,n_U=2,sum_C_F0_O_mm=float(3*step),sum_C_F0_U_mm=float(2*step)))
    # Independent expectation is complete before the producer is called.
    response=dict(role=role,ticket=t,case=lease['case_pins'][k],
                  authority=lease['review_pins'][k],expected=expected)
    references[role]=response
    a=api['analyse'](roster=r,handed=handed,buffers=wire,passes=seeds,
                     draws=M,eps=eps,mode=mode)
    summary=route.aggregate(a,seeds,mode)
    actual=peer.selection(admin.parse(summary),k)
    want,got=peer.wire(expected),peer.wire(actual)
    eq(role+' canonical digest',admin.H(got),admin.H(want))
    eq(role+' exact bytes',got==want,True)
    case=response['case']
    h=admin.H(peer.wire([t,lease['code'],role,lease['admin_pins'][k],case,mode,
                         list(seeds),admin.H(summary)]))
    z=dict(role=role,case_pin=case,review_pin=h,mode=mode,seeds=list(seeds),status='passed')
    if k==2:
        # Isolate the synthetic negative from the positive state and its original response.
        changed=deepcopy(response)
        changed['expected']['folds'][str(seeds[-1])]['4']['n_U']+=1
        bad_reader=copy(reader)
        bad_reader.done=reader.done.copy()
        bad_reader.reference=lambda *_:changed
        rejection('formal single n_U',lambda:bad_reader.verify(t,k,z,summary),ValueError,'review-values')
        eq('negative cannot close',(bad_reader.stopped,len(bad_reader.done)),(True,2))
    eq(role+' original peer',reader.verify(t,k,z,summary),(t,role,h,'accepted'))
    eq(role+' receipts',len(reader.done),k+1)
    if k==2:
        eq('joint result bound',reader.final,admin.H(summary))


if __name__=='__main__':
    me,plan,claim=sys.argv[1:]
    checked(Path(__file__),me)
    receipt(checked(here/'CLAIMS_PLAN_CONTRAST_K.txt',claim),plan)
    checked(here/'PLAN_CONTRAST_K.md',plan)
    raw={i:checked(t5/path,h) for i,(path,h) in pins.items()}
    post=load_module(42,'post_k')
    segments=load_module(44,'segments_k')
    witness=load_module(45,'paired_k')
    admin=load_module(135,'admin27')
    peer=load_module(132,'peer_k')
    route=load_module(133,'route_k')
    adapter=load_module(146,'adapter_k')
    api=route.bind(post,segments,compile(raw[134],str(t5/pins[134][0]),'exec'))
    r,x=make_roster()
    n=len(r.ids)
    M=post.matrix(n)
    prefix=post.matrix_proof(M,n)
    eps=1e-10
    t=fake('not-a-live-ticket')
    lease=dict(ticket=t,code=fake('synthetic'),**{key:[fake(key+a) for a in peer.ROLES]
                                      for key in ('case_pins','admin_pins','review_pins')})
    references={}
    reader=peer.Peer(lease,lambda role,ticket,case:references[role])
    for k,role in enumerate(peer.ROLES):
        verify_case(k,role)
    eq('original phases',list(references),['planted','blank','formal'])
    for i,(path,h) in pins.items():
        checked(t5/path,h)
    checked(Path(__file__),me)
    print('CONTRAST K PASS')
