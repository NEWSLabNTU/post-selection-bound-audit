"""P12_ND_29Q13. Authenticated custodian only. No CLI, opening members or grants.
Inputs remain private. Verify approvals independently before calling complete."""
import ast,json,time,types,base64
from pathlib import Path,PurePosixPath
from hashlib import sha256
HERE=Path(__file__).resolve().parent
D=HERE.parents[7]
T=D.parents[18]
SOFT='33ae51c3342e463395cd58f09188e155e08026135a3f29a9c1c7f3fe0a163672'
LOCAL='c468de6fa291bf8add492360de8878f6bc8b43fcb5cd522eae02994c5f6cabb8'
ROOT=PurePosixPath('/home/thsxw/womd_recv_v1/ndpnet')
VIEW='/home/thsxw/P12_ND_29O01/P12_ND_29Q13/view.json'
OLD_END=1798561800000000000
ATTEMPT='P12_ND_29Q13'
EPOCH='P12_ND_29Q13_E31F'
def need(ok):
    if not ok:raise ValueError('custody')
def h(raw):return sha256(raw).hexdigest()
def read(p,pin):
    need(p.is_absolute() and p.resolve(strict=True)==p and p.is_file())
    raw=p.read_bytes()
    need(h(raw)==pin)
    return raw
def prior_inventory():
    local=json.loads(read(D/'local8.json',LOCAL))
    programs=json.loads(read(D/'bind8/ordinary30a.json',SOFT))
    need(set(local).isdisjoint(programs))
    return {**local,**programs}
def inventory():
    d=HERE
    local=json.loads(read(d/'local13.json','a4ab1a288ca4f24c8333906ed9b477cd55011182f29ffa10148feee287ef7c46'))
    main=json.loads(read(HERE/'ordinary13.json','59f4bb5696434e7b71bf01767c9a7e4382dbd3d717968260cbbd19cffda470b1'))
    need(set(local).isdisjoint(main))
    inv={**local,**main}
    old=prior_inventory()
    need(set(inv)==set(old))
    for k in inv:source(inv,k)
    return inv

def prior_receipts(side,support):
    prev=prior_inventory()
    need(side==module(prev,'side').PINS and support==module(prev,'phase').expect(module(prev,'Z')))
    need(len(support)==9 and len(side)==3)

def proposed13(inv):
    # Only the local release. A later authorized installation must separately verify every readback.
    Y,F,Z=[module(inv,k) for k in ('side','phase','Z')]
    folder=HERE
    side=Y.verify(HERE/'side')
    support=F.verify(Z,folder/'support')
    need(Z.verify_bytes(Z.package(T))=={k: support['parent/'+k] for k in Z.BUNDLE})
    need(Y.SIDE.parent==F.TARGET.parent==PurePosixPath(VIEW).parent or
         Y.SIDE.parent.as_posix()==F.TARGET.parent.as_posix()==str(PurePosixPath(VIEW).parent))
    return {n:h(b) for n,b in side.items()},{n:h(b) for n,b in support.items()}

def source(inv,k):
    name,pin=inv[k]
    return read(T/name,pin)
def module(inv,k):
    p=T/inv[k][0]
    m=types.ModuleType('linked_'+k)
    m.__file__=str(p)
    exec(compile(source(inv,k),str(p),'exec',dont_inherit=True),vars(m))
    return m
def globals_registry(inv):
    L,A,J=[module(inv,k) for k in ('L','A','J')]
    parent=source(inv,'parent')
    original,facts=L.fixed(parent,source(inv,'writer'),source(inv,'export'))
    ref,=[ast.literal_eval(n.value) for n in ast.parse(parent).body if isinstance(n,ast.Assign)
          and getattr(n.targets[0],'id',None)=='REF_SHA']
    need(J.pin(ref) and all(J.pin(original[k]) for k in L.BASE.values()))
    landing=source(inv,'landing')
    need((str(ROOT)+'/').encode() in landing.splitlines()[10])
    locks=A.registry()
    need(locks['scripts']['FACTS.tsv']==facts)
    paths={key:original[key] for key in L.BASE}
    pins={key:original[v] for key,v in L.BASE.items()}
    for s in L.SEEDS:
        for role,suffix in [('manifest','.manifest.json'),('stream','.bin')]:
            paths[role+'/'+s]=str(ROOT/('ndpnet_'+s+suffix))
        pins['manifest/'+s]=locks[s]['manifest']
    need(tuple(paths)==J.ROLES and len(set(paths.values()))==9 and all(map(J.absolute,paths.values())))
    return original,facts,locks,ref,paths,pins,str(ROOT/'LANDED_CL1169.json')
def maps(inv,mapped,raw_proof):
    K=module(inv,'K')
    L=module(inv,'L')
    J=module(inv,'J')
    proof=json.loads(raw_proof)
    need(mapped['source_receipt']==h(raw_proof) and proof['attempt']==mapped['attempt']=='P12_ND_29Q06'
         and proof['authority']=='ND_TWO_BYTES_29Q7' and len(proof['originals'])==2)
    old=module(inv,'B').verify_public(source(inv,'public'))['generation']
    need(old==mapped['generation']==proof['generation'])
    sizes=L.original_sizes(K,source(inv,'loader'),{v['role']:(v['pin'],v['bytes']) for v in proof['originals']})
    need(sizes=={'reference_n.py':1078,'landing_pin.py':74})
    side,support=mapped['side_receipt'],mapped['support_receipt']
    prior_receipts(side,support)
    need(len(support)==9 and len(side)==3)
    return sizes,side,support,J.shape(source(inv,'bill'),source(inv,'table'))[1]
def fresh(q,now):
    row=q['row']
    need(type(row) is tuple and len(row)==5 and row[:3]==('NDPNet',86400,32<<30)
         and type(q['admitted_ns']) is int and q['cpu']==16 and q['resources']['cores']==6000000
         and q['resources']['tasks']==q['resources']['threads']==16 and row[3]<=q['admitted_ns']<=now<row[4]
         and OLD_END<=q['admitted_ns'] and q['expires_ns']==row[4]+86400*10**9)
def connect(F,Q,frame,*,pins,admitted_ns,evidence,additional,registered):
    # Run at the original desk. All three approved modules must be independently pinned.
    B=F.B
    for name,m in (('frame',F),('book',B),('issue',Q)):
        read(Path(m.__file__),pins[name])
    need(Q.PINS['B']==F.BOOK_PIN==pins['book'] and frame.number>12866 and admitted_ns>=OLD_END)
    plan,quote=Q.open_plan(B,frame,attempt=ATTEMPT,admitted_ns=admitted_ns,evidence=evidence,additional=additional)
    fresh(quote,time.time_ns())
    need(Q.same(quote,registered))
    return plan,quote
def debit_echo(F,Q,plan,decision,independent_echo,registered):
    fresh(registered,time.time_ns())
    need(Q.same(registered,independent_echo))
    return Q.handover(F.B,plan,decision,independent_echo)
def box(v):
    if type(v) is bytes:return {'$bytes':base64.b64encode(v).decode('ascii')}
    if type(v) is tuple:return {'$tuple':[box(x) for x in v]}
    if type(v) is dict:
        need(all(type(k) is str and not k.startswith('$') for k in v))
        return {k:box(x) for k,x in v.items()}
    if type(v) is list:return [box(x) for x in v]
    need(v is None or type(v) in (str,int,bool,float))
    return v
def decode(v):
    if type(v) is dict:
        if set(v)=={'$bytes'}:return base64.b64decode(v['$bytes'],validate=True)
        if set(v)=={'$tuple'}:return tuple(decode(x) for x in v['$tuple'])
        return {k:decode(x) for k,x in v.items()}
    if type(v) is list:return [decode(x) for x in v]
    return v
def issued_fields(inv,a,registered):
    J,L,Q,I=[module(inv,k) for k in ('J','L','issue','issuer')]
    now=time.time_ns()
    fresh(compare30(registered),now)
    checked,trust=control30(a['epoch'],a['observer'],a['listed']['proofs'],a['grant_bytes'],a['grant_cap'],registered)
    need(Q.same(checked,a['listed']) and Q.same(trust,a['trust']))
    need(Q.same(a['quote'],registered) and a['valid_from_ns']<=now<a['valid_until_ns']<=registered['row'][4])
    Q.check_terms(registered,a['terms'])
    Q.validate(a['rows'],a['unit'])
    original,facts,locks,ref,paths,pins,landing=globals_registry(inv)
    listed=a['listed']
    need(set(listed)=={'epoch','request_sha','reference','reference_sha','landing','landing_sha','observer','files','proofs'})
    need(listed['landing']==landing and listed['landing_sha']==locks['landing'] and listed['reference_sha']==ref
         and J.absolute(listed['reference']) and PurePosixPath(listed['reference']).name=='ledger_refs.json'
         and a['paths']==paths and listed['observer']==a['observer'] and J.absolute(a['observer']))
    need(len(set(paths.values())|{landing,listed['reference'],a['observer']})==12)
    for k in paths:
        f=listed['files'][k]
        p=listed['proofs'][k]
        need(set(f)=={'path','sha256'} and f['path']==paths[k] and (k not in pins or pins[k]==f['sha256']))
        need(set(p)=={'epoch','sha256','isolated_no_label','embedded'} and
             all(set(e)=={'sha256','isolated_no_label'} for e in p['embedded'].values()))
    need(len(a['CP'])==3 and all(map(J.pin,a['CP'])))
    reference=dict(INPUTS={k:original[k] for k in (*L.BASE,*L.BASE.values())},REF_SHA=ref,CP=a['CP'],rows=3299254)
    L.coverage(J,original,facts,reference,locks,listed,a['epoch'])
    grant=I.parse(a['grant_bytes'])
    need(set(grant)==set(I.FIELDS) and grant['purpose']=='P12-NDPNet-F0-29'
         and all(grant[k]==listed[k] for k in ('epoch','request_sha','reference','reference_sha','landing','landing_sha','proofs'))
         and grant['files']=={r:{'sha256':v['sha256']} for r,v in listed['files'].items()})
    need(grant['valid_from_ns']<=registered['admitted_ns'] and grant['valid_until_ns']>=registered['expires_ns'])
    Q.row_scope(registered,a['trust'],grant)
    need(a['trust']==(VIEW,h(a['grant_bytes']),a['epoch']))
    return reference,locks
def complete(fields,mapped,proof,registered):
    # No buffers, candidate witness, arbitrary stored result or secret accepted.
    inv=inventory()
    a=decode(fields)
    sizes,side,support,parent=maps(inv,mapped,proof)
    reference,locks=issued_fields(inv,a,registered)
    M,S,A,J,K,P,Q=[module(inv,k) for k in ('M','S','A','J','K','P','issue')]
    bill=source(inv,'bill')
    pair=a['pair']
    need(set(pair)==K.PAIR and all(len(pair[k])==sizes[k] and h(pair[k])==K.originals(source(inv,'loader'))[k] for k in pair))
    side,support=proposed13(inv)
    client=source(inv,'client_q.py')
    parent_bytes=source(inv,'parent_q.py')
    need(h(client)==support['parent/client_q.py'] and h(parent_bytes)==support['parent/parent_q.py'])
    _,c=S.augment(A,M.Bound(client,M.CLIENT,parent_bytes),a['trust'])
    derived=K.compose(c,J,trust=a['trust'],grant_bytes=a['grant_bytes'],epoch=a['epoch'],
                      issuer_pin=a['issuer_pin'],grant_cap=a['grant_cap'])
    approved=a['approved_fields']
    names=K.slots(bill)
    proposed={names[k]:(h(v),len(v)) for k,v in {**pair,**derived}.items()}
    expected={k:v[:2] for k,v in approved.items()}
    caps={k:v[2] for k,v in approved.items()}
    need(all(v[1]==v[2] for v in approved.values()) and Q.same(P.approve_fields(names,expected,proposed,caps),approved))
    K.pack(J,bill,K.originals(source(inv,'loader')),derived,pair,approved,a['issuer_pin'])
    a.pop('CP')
    a.update(reference=reference,locks=locks,landing_pin=locks['landing'],derived=derived,
             support_candidate=support,side_candidate=side,parent_map=parent,
             support_receipt=mapped['support_receipt'],side_receipt=mapped['side_receipt'])
    return box(a)

# 30A additions. No members, private handles, or issuer keys are opened here.
def admin30(inv,paths,pins):
    import csv,io
    template=read(T/'cl1329_keyan11/ndp_s5_port/l241/run_p01.template.sh',
        'b2ca7d557d96c5af2b7490803a0bb90bc42bb1553f5236c61f62be030860e20d')
    line=template.decode().splitlines()[7]
    need(line.startswith('R=') and line[2:].startswith('/'))
    J=module(inv,'J')
    root=line[2:]
    need(J.absolute(root))
    ref=root+'/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/ledger_refs.json'
    delivery=source(inv,'landing').decode('utf-8-sig')
    one,=[r.split(' | ') for r in delivery.splitlines() if r.startswith('C03 | sha | ')]
    dest=(T/inv['landing'][0]).with_name('ARRIVAL.tsv')
    need(one[2][3:]==str(dest.relative_to(T)))
    rows=list(csv.DictReader(io.StringIO(read(dest,one[3]).decode('utf-8-sig')),delimiter='\t'))
    check={PurePosixPath(p).name:k for k,p in paths.items() if '/' in k}
    need(len(rows)==len(check)==6)
    complete=dict(pins)
    for r in rows:
        k=check.pop(PurePosixPath(r['file']).name)
        sha=r['observed']
        need(J.pin(sha) and sha==r['expected'] and (k not in pins or sha==pins[k]))
        complete[k]=sha
    need(not check and set(complete)==set(J.ROLES))
    return ref,complete

def scope30():
    """Original custodian's private read names and expected identities, not attestations."""
    inv=inventory()
    original,facts,locks,ref,paths,pins,landing=globals_registry(inv)
    reference,complete=admin30(inv,paths,pins)
    need(len(set(paths.values())|{reference,landing})==11)
    nested={}
    for k in paths:
        nested[k]={}
        if k.startswith('manifest/'):
            v=locks[k.split('/')[1]]
            nested[k]=dict(source=facts,receipt=v['receipt'],readback=v['readback'])
    return dict(reference=reference,reference_sha=ref,landing=landing,landing_sha=locks['landing'],
        files={k:dict(path=p,sha256=complete[k]) for k,p in paths.items()}),nested

def listed30(epoch,observer,proofs):
    """Only after original authority authenticates the assertions. Never sign for it."""
    inv=inventory()
    J=module(inv,'J')
    v,nested=scope30()
    need(type(epoch) is str and epoch==EPOCH and J.absolute(observer) and
         observer not in {v['reference'],v['landing'],*(f['path'] for f in v['files'].values())})
    need(type(proofs) is dict and set(proofs)==set(J.ROLES))
    for k,f in v['files'].items():
        p=proofs[k]
        need(set(p)=={'epoch','sha256','isolated_no_label','embedded'} and p['epoch']==epoch
             and p['sha256']==f['sha256'] and p['isolated_no_label'] is True)
        need(set(p['embedded'])==set(nested[k]))
        for name,pin in nested[k].items():
            x=p['embedded'][name]
            need(set(x)=={'sha256','isolated_no_label'} and x['isolated_no_label'] is True and x['sha256']==pin)
    return dict(v,epoch=epoch,observer=observer,request_sha=J.REQUEST,proofs=proofs)

def access30():
    """Rows for the private access annex only. Never print."""
    v,_=scope30()
    for path in [v['reference'],v['landing'],*(f['path'] for f in v['files'].values())]:
        yield 'READ | 241 | '+path
        yield 'NOWRITE | 241 | '+path

def source30(*,order,authenticated_attempt,authenticated_epoch,epoch,rows):
    """Inputs from original authenticated custody, for the independent reviewer."""
    inv=inventory()
    name='cl_mainline_coord_resume_20261226/takeover/NDP_REVIEW_AND_WITNESS_30A.md'
    doc=read(T/name,'1c65704de559654f7e69106a2f6e2964c2a520ba0b543e247181cbf311e3c399')
    line,=[r.split(' | ') for r in doc.decode('utf-8-sig').splitlines() if r.startswith('C7979 | sha | ')]
    V=module({'review7':(line[2][3:],line[3])},'review7')
    sizes=V.source_sizes(module(inv,'K'),bill=source(inv,'bill'),loader=source(inv,'loader'),
        order=order,authenticated_attempt=authenticated_attempt,authenticated_epoch=authenticated_epoch,
        epoch=epoch,rows=rows)
    need(sizes=={'reference_n.py':1078,'landing_pin.py':74})
    return sizes

def reviewed30(authenticated_review,approved_fields,issuer_pin,epoch,authenticated_epoch):
    """Independent result is a separate authenticated input, never proposed bytes."""
    inv=inventory()
    K,P,Q=[module(inv,k) for k in ('K','P','issue')]
    names=K.slots(source(inv,'bill'))
    expected,issuer,caps=authenticated_review
    need(type(epoch) is str and epoch and epoch==authenticated_epoch)
    need(issuer_pin==issuer==expected[names['issuer_n.py']][0])
    need(all(expected[names[k]]==(v,n) for k,n in [('reference_n.py',1078),('landing_pin.py',74)]
             for v in [K.originals(source(inv,'loader'))[k]]))
    need(Q.same(caps,{s:n for s,(pin,n) in expected.items()}))
    proposed={s:v[:2] for s,v in approved_fields.items()}
    need(Q.same(P.approve_fields(names,expected,proposed,caps),approved_fields))
    return approved_fields

# The old public record above remains bound ONLY to the two existing software receipts.
FRAME30='6fa97e6e44591fa37b17b44c7eb2dcc46f3b0e88683bdd298de0e421960f7e63'
BOOK30='386a754b6df671ffdc800af882396d299123aa75c744ab029ad6dee7afffe11c'
ISSUE30='1fd612ba71df1f473bdcc59055c04cecc51e404fcaa5e0dded3d753c6ebd3444'
EVIDENCE30='b6fd7a19c62a1907dc66bf99680482bcb2526cedee9689249b05e88ddea778fe'
_approved=None
def bind13(path,pin,frame_number):
    global _approved
    p=Path(path)
    need(_approved is None and p.parent==T/'cl_mainline_coord_resume_20261226/takeover/records'
         and p.suffix=='.json' and type(frame_number) is int and frame_number==12873)
    need(p.name=='P12_ND_29Q13_31F_register.json' and pin=='b709c5c5ef54beeeaf8a1e6279408b1550464041df09bef4439249fd15c32336')
    data=read(p,pin)
    need(json.loads(data)['admitted_ns']==1798687931887567100)
    need(pin!='aa9cf31659ca3c19bc8b266d31353fde74d0a6979e4bb455d3002b79491d5ca7')
    _approved=(p,pin,frame_number)
def registered30():
    need(_approved is not None)
    row=json.loads(read(*_approved[:2]))
    row['row']=tuple(row['row'])
    return row
def compare30(quote):
    Q=module(inventory(),'issue')
    need(Q.same(registered30(),quote))
    return quote
def desk30(F,Q,frame,*,existing=None):
    """Allocator only. Supply the verified original live objects. Never receive twice."""
    registered=registered30()
    pins=dict(frame=FRAME30,book=BOOK30,issue=ISSUE30)
    need(type(frame) is F.B.Frame and frame.number==_approved[2] and frame.unit==4096)
    if existing is None:
        return connect(F,Q,frame,pins=pins,admitted_ns=registered['admitted_ns'],evidence=EVIDENCE30,
                       additional=(),registered=registered)
    for key,m in [('frame',F),('book',F.B),('issue',Q)]:read(Path(m.__file__),pins[key])
    plan,quote=existing
    need(type(plan) is F.B.Plan and plan.frame is frame and plan.attempt==ATTEMPT and
         plan.additional==() and plan.evidence==EVIDENCE30 and plan.admitted_ns==registered['admitted_ns'])
    need(Q.PINS['B']==F.BOOK_PIN==BOOK30 and Q.same(F.B.reservation(plan),compare30(quote)))
    fresh(registered,time.time_ns())
    return plan,quote

def control30(epoch,observer,proofs,grant_bytes,grant_cap,quote):
    """Compare the separately authorized minimal view. No grant creation."""
    inv=inventory()
    I,Q,J,K=[module(inv,k) for k in ('issuer','issue','J','K')]
    fresh(compare30(quote),time.time_ns())
    listed=listed30(epoch,observer,proofs)
    grant=I.parse(grant_bytes)
    now=time.time_ns()
    # This process does not open POSIX paths. Keep the live issuer intact on 241.
    need(set(grant)==set(I.FIELDS) and grant['request_sha']==J.REQUEST==I.REQUEST
         and grant['purpose']=='P12-NDPNet-F0-29' and grant['epoch']==epoch)
    need(J.absolute(grant['reference']) and J.absolute(grant['landing']) and grant['reference']!=grant['landing'])
    need(tuple(J.ROLES)==tuple(I.ROLES) and set(grant['files'])==set(grant['proofs'])==set(J.ROLES))
    start,end=grant['confirmed_row'][3:]
    used=grant['admitted_ns']
    need(all(type(t) is int for t in (start,end,used,now,grant['valid_from_ns'],grant['valid_until_ns']))
         and grant['valid_from_ns']<=used and start<=used<end and used<=now
         and used+86400*10**9<=grant['valid_until_ns'] and now<min(grant['valid_until_ns'],used+86400*10**9))
    need(all(grant[k]==listed[k] for k in ('epoch','request_sha','reference','reference_sha','landing','landing_sha','proofs')))
    need(grant['files']=={r:dict(sha256=f['sha256']) for r,f in listed['files'].items()})
    need(grant['valid_until_ns']>=quote['expires_ns'])
    trust=(VIEW,h(grant_bytes),epoch)
    Q.row_scope(quote,trust,grant)
    K.terms_ok(J,trust,grant_bytes,epoch,grant_cap)
    return listed,trust

def assemble30(*,holder,desk,review,authenticated_review,authenticated_epoch,registered):
    """Original custody after real independent review. No authentication by self-comparison.
    Input sections are unboxed. Output sections remain in the private process."""
    compare30(registered)
    inv=inventory()
    Q=module(inv,'issue')
    need(Q.same(desk['quote'],registered))
    listed,trust=control30(holder['epoch'],desk['observer'],holder['listed']['proofs'],
                           desk['grant_bytes'],review['grant_cap'],registered)
    need(Q.same(listed,holder['listed']) and Q.same(review['trust'],trust))
    reviewed30(authenticated_review,review['approved_fields'],review['issuer_pin'],holder['epoch'],authenticated_epoch)
    return {k:json.dumps(box(v),sort_keys=True,allow_nan=False,separators=(',',':')).encode('ascii')
            for k,v in [('holder',holder),('desk',desk),('review',review)]}

def reviewer30(*,trust,attestation,side_receipt,support_receipt):
    """Independent authority only. No holder candidate, signing keys or issued view.
    Authenticate trust and original attestations out of band. Never use this result
    as proof of who called it. The two existing receipts stay in the same custody."""
    inv=inventory()
    M,A,S,P,U,K,Y,F,Z,Q=[module(inv,k) for k in ('M','A','S','P','U','K','side','phase','Z','issue')]
    need(len(trust)==3 and type(trust) is tuple and trust[0]==VIEW and
         K.pin(trust[1]) and type(trust[2]) is str and trust[2])
    need(trust[2]==EPOCH)
    sizes=source30(epoch=trust[2],**attestation)
    prior_receipts(side_receipt,support_receipt)
    side_receipt,support_receipt=proposed13(inv)
    need(side_receipt==Y.PINS and support_receipt==F.expect(Z))
    for k,file in [('S','service_q3.py'),('W','worker_q3.py'),('Z','deploy_q2.py')]:
        need(h(source(inv,k))==side_receipt[file])
    for file in ('client_q.py','parent_q.py'):
        need(h(source(inv,file))==support_receipt['parent/'+file])
    Q.check(S=S,M=M,A=A,U=U,P=P,K=K,Z=Z)
    augmented,C=S.augment(A,M.Bound(source(inv,'client_q.py'),M.CLIENT,source(inv,'parent_q.py')),trust)
    return U.independent(P,K,C,augmented,bill=source(inv,'bill'),loader=source(inv,'loader'),
                         original_sizes=sizes,trust=trust)

def private30(*,epoch,observer,proofs,quote,valid_from_ns,valid_until_ns):
    """In-memory control projection for the authenticated controller only. No issuance."""
    inv=inventory()
    M=module(inv,'M')
    listed=listed30(epoch,observer,proofs)
    grant=dict(listed,purpose='P12-NDPNet-F0-29',confirmed_row=list(quote['row']),
               admitted_ns=quote['admitted_ns'],valid_from_ns=valid_from_ns,valid_until_ns=valid_until_ns)
    raw=M.projection(grant)
    _,trust=control30(epoch,observer,proofs,raw,len(raw),quote)
    return raw,trust

def role_rows30(trust,observer):
    """Add account channels to access30 in the protected annex."""
    inv=inventory()
    S=module(inv,'S')
    J=module(inv,'J')
    need(J.absolute(observer) and trust[0]==VIEW and J.pin(trust[1]))
    channels=S.locations(trust)
    need(observer not in channels)
    # The independent observer's own grant must specify its actual rights.
    for p in channels[:-1]:
        for mode in ['READ','WRITE']:
            yield mode+' | 241 | '+p
    yield 'WRITE | 241 | '+channels[-1]
