"""29N 08 administrative join only. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[3]
pins={
 "C7854": [
  "cl_mainline_coord_resume_20261226/takeover/P12_FIT_AND_DEV08_ISSUER_29N.md",
  "2752c656cf4b00577b9e44a2e8f5bfe84d83b6382d2c2fe2c1bc5f8ac4edc853"
 ],
 "C7855": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_FIT_AND_DEV08_ISSUER_29N.txt",
  "4ca85cc50a57406325c9cb1fcb8cefae00995209e5592079f34b4b432d795221"
 ],
 "C7800": [
  "cl_mainline_coord_resume_20261226/takeover/P12_AND_DEV08_EXECUTORS_29N.md",
  "37b76810e337d5df0e8acb59da685b88e59204107d700826ddde41a6ab297ad6"
 ],
 "C7801": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_AND_DEV08_EXECUTORS_29N.txt",
  "f5695530a2483f527409e063b31ec0ad05aa624f5f742535ee7412f1f0b5adf0"
 ],
 "C7810": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/HANDOFF_ADAPTER_29M.md",
  "18d487588a7a6b53ca9ad5ceb9e30c7b425cbb8d058a02a330512ef157f5e199"
 ],
 "C7811": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/CLAIMS_HANDOFF_ADAPTER_29M.txt",
  "066e0d0894f2f936c7b79b688ed4ec8410d9fb7c4a3d3cc9ed90d20f0c201499"
 ],
 "C7819": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/preconditions.py",
  "f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"
 ],
 "C7820": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/packing_gate.py",
  "9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45"
 ],
 "C7821": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/order_gate.py",
  "1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed"
 ],
 "C7824": [
  "cl1332_mtr_nuplan_118/dev08_29m/ORDER_08.in.json",
  "0ef91878945e1eb6cbcd351dfdaf17a9f8b86f9a43f257d258f29e9483448c0c"
 ],
 "C7825": [
  "cl1332_mtr_nuplan_118/dev08_29m/PACKING_08.in.json",
  "6c2112db4a62528cf5f65f5e0a16e3f6a1584da7a35bbc93e9b774a64c7041db"
 ],
 "C7829": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/adapter08.py",
  "bea468c64d979d9369a8507b3c1b8805517c7a4fdaea7b4ad38729394ad77db9"
 ],
 "C2457": [
  "cl1332_mtr_nuplan_118/exec/score_gates/gate_evidence_mtr.py",
  "15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5"
 ],
 "C2458": [
  "cl1332_mtr_nuplan_118/exec/score_gates/make_receipts_mtr.py",
  "b93381245d738bee8d2febb0859f1e7e6dc6c3503979c7d6abc3ce0da7992309"
 ],
 "C2620": [
  "cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/b01_defer_receipt.py",
  "61c86732aa1d207d813c3bd7ae0447b6e31f0a7341dd7438d6c65c68c26e80e4"
 ],
 "C2449": [
  "cl1332_mtr_nuplan_118/exec/score_gates/packing_parallel.py",
  "88332c005719cd3e54798a69672ac685aa896d0e9d2fa445644b29e56d21dc86"
 ],
 "C8051": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/records/source_issuer_n.txt",
  "b5bc237daf71bd0aafa050ea5d9ec0e0b9afedf2ef02eb35735c2c39c67e5c38"
 ],
 "C8052": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/records/issuer_fragment.diff",
  "427f8164d92b76559079b7764466d776bed414e8d05e62959cee26c9a1197a77"
 ],
 "C8053": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/review_issuer_n.py",
  "a7a8ff448d2ce3839f9d9f98125f16b7c8bc888c96ce0a11abb7ae674ec77b9a"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/test_issuer_n.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    me()
    for k,n,h in (('C8055','PLAN_ISSUER_N.md',sys.argv[2]),('C8056','CLAIMS_PLAN_ISSUER_N.txt',sys.argv[3])):pins[k]=[str((W/n).relative_to(T)),h]
    pair('C8055','C8056')
    import ast, copy, types
    from pathlib import PurePosixPath
    from collections import Counter
    pair("C7854","C7855")
    pair("C7800","C7801")
    pair("C7810","C7811")
    eq("prior static",lines("C8051")[-1],"RESULT: PASS")
    for k in pins:raw(k)
    def module(k):
        m=types.ModuleType(k)
        exec(compile(raw(k),k,"exec"),m.__dict__)
        return m
    pc,check=module("C7829"),module("C8053")
    source={"settled":raw("C7821"),"check_preconditions":raw("C7819")}
    access_source=raw('C7820')
    one,two=raw('C7824'),raw('C7825')
    M,S=pc.MARK,20261008
    miss='f'*64
    def encode(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()+b'\n'
    def fake(k):return sha(('handmade/'+k).encode())
    def make():
        blobs={}
        def put(k,v):
            blobs[k]=v if type(v) is bytes else encode(v)
            return sha(blobs[k])
        def ref(k):return dict(path=str(pc.ROOT/k),sha256=sha(blobs[k]))
        base={k:fake(k) for k in ('formal_body','certificate_body','cache','checkpoint','windows',
              'ordinals','list_sha','reused','job','orders','formal_header','certificate_header')}
        base.update(mark=M,seed=S,program=pins['C2457'][1],window_count=2,action_count=3,counts=dict(X=2,Y=1))
        model=dict(seed=S,checkpoint_sha256=base['checkpoint'])
        hdr=dict(model=model,ledger_jsonl_sha256=base['formal_body'],cache_sha256=base['cache'],packing='formal')
        base['formal']=put('formal',dict(constructed=True,seed=S,header=hdr,pc_windows=base['ordinals'],
              pc_producer=base['program'],windows=[dict(actions=[dict(kind='X'),dict(kind='Y')]),dict(actions=[dict(kind='X')])]))
        # I01 has a certificate *index digest*. The C3/C4 trials never receive the certificate or packing files.
        cert=dict(seed=S,constructed=True,packing='certificate',pc_windows=base['ordinals'],
                  checkpoint=base['checkpoint'],cache=base['cache'])
        base['certificate']=sha(encode(cert))
        rank=dict(gate='RANK',status='pass',**model,program_sha256=base['program'],windows=2,windows_total=2,
              controls=1,controls_refused=1,order_violations=0,digest_differences=0,actions=3,evidence=base['counts'],
              ledger_jsonl_sha256=base['formal_body'],windows_sha256=base['windows'],packing='formal',labels_read=False)
        facts=dict(windows=100,actions=3200,orders=12800,orders_wanted=12800,worker_rc=[0]*8,
                   base_differs_from_certificate=0,controls=3,controls_over_1mm=2,informative=19,over_1mm=1,top1_changes=0)
        base['recorded']={k:facts[k] for k in ('controls','controls_over_1mm','informative','over_1mm','top1_changes')}
        detail=b'NONDATA: synthetic opaque detail reference\n'
        b=dict(gate='B10',status='over_line',**model,program_sha256=base['program'],facts=facts,
               detail_sha256=sha(detail),job_sha256=base['job'],certificate_ledger_jsonl_sha256=base['certificate_body'],
               orders_sha256=base['orders'],labels_read=False)
        i=dict(stage='I01',rc=0,**model,rank_sha=sha(encode(rank)),actions=3,n_windows=2,
               inputs_receipt=base['reused'],list_sha=base['list_sha'],cache=base['cache'],windows=base['windows'],
               headers={k:base[k+'_header'] for k in ('formal','certificate')},
               ledgers={k:base[k+'_body'] for k in ('formal','certificate')},
               indices={k:base[k] for k in ('formal','certificate')})
        ev=dict(mark=M,rank_exit=dict(name='rank',rc=0),rank_raw=encode(rank),summary=encode(b),detail=detail,i01=encode(i))
        for key in ('rank_raw','detail','summary','i01'):base[key]=sha(ev[key])
        ev['review']=dict(mark=M,b10_rc=3,wrapper_rc=1,original_rank_bound=False,original_complete=False,
                     **{k:base[k] for k in ('i01','rank_raw','formal','summary','detail')})
        bind=dict(**model,formal_sha256=base['formal'],cache_sha256=base['cache'],
                  input_window_set_sha256=base['ordinals'],code_sha256=base['program'])
        commons=dict(constructed=True,scope='production',binding=bind,window_set_sha256=base['ordinals'])
        put("RANK",dict(**commons,gate='RANK',status='pass',evidence=dict(X=2,Y=1),raw_sha256=base['rank_raw']))
        bb=put('B10',dict(**commons,gate='B10',status='over_line',
               evidence=dict(informative=19,order_sha256=base['orders'],raw_sha256=base['detail'])))
        proofs={k:fake(k) for k in ('judgement_sha256','geometry_sha256','forward_sha256','cause_sha256')}
        a=put('order_investigation',dict(schema='cl1332-order-investigation-v1',status='complete',
            cause_resolved=True,rules=dict(N1=True,N2=True,N3=True,N4=True),b10_sha256=bb,**model,**proofs))
        def owner(role, key, field, version, issue, obj, **other):
            owner=M+'/owner'
            parent=ref(role+'_investigation')
            shared={key:issue,field:'include','owner':owner,'pc_excerpt':sha(obj)}
            own=put(role+'_owner',dict(**shared,investigation_sha256=parent['sha256']))
            ruling=put(role+'_ruling',dict(**shared,**other,schema=version,reviewer=M+'/reviewer',
                    rationale=json.loads(obj)[role.upper()+'_RULING']['rationale'],
                    investigation=parent,owner_disposition=ref(role+'_owner')))
            return own,ruling
        own,decision=owner('order','b10_sha256','decision','cl1332-order-disposition-v1',bb,one)
        proofs.update(mark=M,d01_passed=False,b10_sha256=bb,investigation_sha256=a,owner_sha256=own,reviewer_sha256=decision)
        put('certificate/INDEX.json',cert)
        diff=put('packing/DIFFERENCES.jsonl',b'NONDATA-08\n')
        common=dict(formal_sha256=base['formal'],certificate_sha256=base['certificate'],differences_sha256=diff)
        p=put('packing/receipt',dict(schema='cl787-packing-v1',status='hold',top1_flips=1,actions=3,max_xy_mm=2.0,**common))
        pi=put('packing_investigation',dict(packing_sha256=p,status='complete',cause_resolved=True))
        po,pr=owner('packing','packing_sha256','comparison','cl788-packing-disposition-v1',p,two,**common)
        saved=put('disposition',dict(status='settled',comparison='include',decision_sha256=pr,packing_sha256=p))
        support=dict(mark=M,seed=S,top1_flips=1,action_count=3,support_order_equal=True,
                     differences=diff,packing=p,packing_investigation=pi,packing_owner=po,packing_ruling=pr,disposition=saved,
                     **{k:base[k] for k in ('formal','certificate','checkpoint','cache','ordinals')})
        return dict(blobs=blobs,a=base,e=ev,proof=proofs,s=support)
    def subtrial(x,roles,order=False):
        data={r:x['blobs'][r] for r in roles}
        return dict(mark=M,seed=S,blobs=data,pins={r:(M,S,r,sha(b)) for r,b in data.items()},
                    purposes={pc.GATE:(M,S,pc.GATE)} if order else {})
    def call(stage,x):
        if stage=='C3':
            return check.verify_original_parents_and_evidence_before_projection(pc,subtrial(x,check.C3),x['e'],x['a'])
        if stage=='C4':
            return check.order_preview(pc,subtrial(x,pc.BASE,True),x['e'],x['a'],x['proof'],one,source)
        if stage=='S1':
            return check.packing_preview(pc,subtrial(x,check.PACK),x['s'])
        if stage=='S2':
            return check.packing_preview(pc,subtrial(x,check.PACK+check.RULING),x['s'],packing_bytes=two,access_source=access_source)
        raise AssertionError(stage)
    start=make()
    for stage,calls in [('C3',None),('C4',('check_preconditions','settled')),('S1',None),('S2',('access_gate',))]:
        expected=dict(stage=stage,state='PC_ONLY',authorized=False,issuable=False,executable=False)
        if calls:expected['calls']=calls
        eq(stage+' positive',call(stage,start),expected)
    # Compare the original guard and the review-only fragment. Select just the
    # original checks on already provided values, never the script, reader or writer.
    raw_issuer=lines('C2458')
    patch=lines('C8052')[3:]
    eq('review excerpt base',[l[1:] for l in patch if l[0] in ' -'],raw_issuer[34:45])
    marked=[l[1:] for l in patch if l[0] in ' +']
    def fragment(inputs,edited):
        source_model=json.loads(inputs['blobs']['formal'])
        led=types.SimpleNamespace(**source_model)
        e,a=inputs['e'],inputs['a']
        marker=[]
        def guard():
            marker.append(call('C3',inputs)['issuable'])
        env=dict(led=led,Counter=Counter,need=check.need,RAW='rank',B10=PurePosixPath('b10'),
                 sha=lambda k:sha({'rank':e['rank_raw'],'b10/DETAIL.json':e['detail']}[str(k)]),
                 rank=json.loads(e['rank_raw']),b10=json.loads(e['summary']),ISHA=a['formal'],ws=a['ordinals'],
                 verify_original_parents_and_evidence_before_projection=guard)
        code='\n'.join(marked if edited else raw_issuer[34:41])
        exec(compile(code,'pinned expression fragment only','exec'),env)
        return env,marker
    def rejects(fn):
        try:fn()
        except (ValueError,KeyError):return True
        return False
    eq('old rejects over_line',rejects(lambda:fragment(start,False)),True)
    env,marker=fragment(start,True)
    eq('new guard called once without permission',marker,[False])
    for name,k in [('rank_projection','RANK'),('order_projection','B10')]:
        eq(k+' independent projection',encode(dict(env[name],constructed=True))==start['blobs'][k],True)
    # One logical field per test. Rebind its fixture checksum and the derived
    # parent pointer(s) only, to expose semantic checks after integrity checks.
    def mutate(x,target,value):
        path=target.split('.')
        root=x
        for k in path[:-1]:root=root[k]
        need_hit=path[-1] in root and encode(root[path[-1]])!=encode(value)
        if not need_hit:raise AssertionError('not a mutation '+target)
        root[path[-1]]=value
    def edit(x,field,value):
        a,e=x['a'],x['e']
        origin,_,path=field.partition(':')
        if not path:
            mutate(x,field,value)
            return
        if origin in ('rank_raw','i01','summary'):
            doc=json.loads(e[origin])
            mutate(doc,path,value)
            e[origin]=encode(doc)
            a[origin]=e['review'][origin]=sha(e[origin])
            if origin=='rank_raw':
                parent=json.loads(e['i01'])
                parent['rank_sha']=a[origin]
                e['i01']=encode(parent)
                a['i01']=e['review']['i01']=sha(e['i01'])
                linked=json.loads(x['blobs']['RANK'])
                linked['raw_sha256']=a[origin]
                x['blobs']['RANK']=encode(linked)
        else:
            doc=json.loads(x['blobs'][origin])
            mutate(doc,path,value)
            x['blobs'][origin]=encode(doc)
            anchor={'order_ruling':'reviewer_sha256','order_owner':'owner_sha256','order_investigation':'investigation_sha256'}
            if origin in anchor:x['proof'][anchor[origin]]=sha(x['blobs'][origin])
            if origin in check.RULING:x['s'][origin]=sha(x['blobs'][origin])
            if origin=='packing/receipt':x['s']['packing']=sha(x['blobs'][origin])
    cases={
      'C3':[
        ('a.ordinals',miss),('a.program',miss),('a.cache',miss),('a.formal',miss),
        ('a.rank_raw',miss),('a.detail',miss),('a.i01',miss),('a.summary',miss),
        ('e.rank_exit.rc',1),('e.review.wrapper_rc',0),('e.review.b10_rc',0),('e.review.original_complete',True),
        ('e.review.original_rank_bound',True),('e.review.formal',miss),
        ('i01:indices.certificate',miss),('i01:rank_sha',miss),('i01:inputs_receipt',miss),
        ('rank_raw:status','fail'),('rank_raw:windows_total',3),('rank_raw:evidence.X',1),
        ('rank_raw:program_sha256',miss),('rank_raw:labels_read',True),('rank_raw:controls_refused',0),
        ('summary:status','pass'),('summary:status','fail'),('summary:checkpoint_sha256',miss),
        ('summary:detail_sha256',miss),('summary:orders_sha256',miss),('summary:program_sha256',miss),
        ('summary:certificate_ledger_jsonl_sha256',miss),('summary:facts.informative',0),
        ('summary:facts.informative',True),('summary:facts.orders',12799),('summary:facts.worker_rc',[0]*7+[1]),
        ('summary:facts.base_differs_from_certificate',1),('summary:facts.controls_over_1mm',0),
        ('RANK:status','fail'),('RANK:binding.seed',20261007),('RANK:binding.code_sha256',miss),
        ('B10:binding.formal_sha256',miss),('B10:window_set_sha256',miss),('B10:evidence.raw_sha256',miss),
        ('B10:evidence.order_sha256',miss),('B10:status','pass')],
      'C4':[('proof.d01_passed',True),('proof.b10_sha256',miss),('proof.judgement_sha256',miss),
        ('proof.geometry_sha256',miss),('proof.forward_sha256',miss),('proof.cause_sha256',miss),
        ('order_investigation:rules.N2',False),('order_investigation:rules.N4',1),
        ('order_ruling:reviewer',''),('order_ruling:rationale','unrelated'),('order_ruling:decision','exclude'),
        ('order_ruling:investigation.sha256',miss)],
      'S1':[('s.support_order_equal',False),('s.differences',miss),('s.certificate',miss),
        ('packing/receipt:formal_sha256',miss),('packing/receipt:certificate_sha256',miss),
        ('packing/receipt:differences_sha256',miss),('packing/receipt:top1_flips',0),('packing/receipt:status','ready')],
      'S2':[('packing_investigation:cause_resolved',False),('packing_ruling:reviewer',''),
        ('packing_ruling:comparison','exclude'),('packing_ruling:certificate_sha256',miss),
        ('packing_ruling:owner_disposition.sha256',miss),('disposition:status','unsettled'),
        ('disposition:decision_sha256',miss),('disposition:comparison','exclude')]}
    for stage,group in cases.items():
        for n,(name,value) in enumerate(group,1):
            v=copy.deepcopy(start)
            edit(v,name,value)
            eq(stage+' reject '+str(n)+' '+name+' '+str(value),rejects(lambda:call(stage,v)),True)
        log('passed negative count',stage,len(group))
    for k in ('C8052','C8053','C7829','C2458','C7819','C7820','C7821'):raw(k)
    me()
    log('RESULT: PASS')
