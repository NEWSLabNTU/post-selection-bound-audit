"""30C local original custody. Invoke only inside the held PC instance."""
import ast,sys,json,time,types,traceback,os
from pathlib import Path,PurePosixPath
from hashlib import sha256
D=Path(__file__).resolve().parent
W=D.parents[5]
T=W.parents[19]
ORDER='380caf1345ecd04c93001aaacb7e079170003037f8ad429cb2a0bbf44f8f1a8d'
ACK='6f5ee70c13fc098841a3a96853b7975e86b82d2cc008f6f0a7e7cbab6d114dfa'
EPOCH='P12_ND_29Q13_E31F'
HORDER='d0d36ed95b6676eda591a7f7bf90e319c2c882fa14a28881d7966b4d2725d590'
UNIT=4096
def h(b):return sha256(b).hexdigest()
def need(ok,key):
    if not ok:raise ValueError(key)
def get(p,pin=None):
    need(p.is_absolute() and p.resolve(strict=True)==p and p.is_file() and p.stat().st_nlink==1,'plain')
    b=p.read_bytes()
    need(pin is None or h(b)==pin,'pin')
    return b
def boot():
    a=T/'cl_mainline_coord_resume_20261226/takeover'
    order=get(a/'ND_AUTHORITY_30C.md',ORDER)
    ack=get(a/'CLAIMS_ND_AUTHORITY_30C.txt',ACK)
    sources={}
    for s in order.decode('utf-8-sig').splitlines():
        if s.startswith('C') and ' | sha | T5' in s:
            key,_,n,pin=s.split(' | ')
            sources[int(key[1:])]=get(T/n[3:],pin)
    p=types.ModuleType('verified_30c')
    p.__file__=str(W/'pack_live.py')
    exec(compile(sources[8235],p.__file__,'exec',dont_inherit=True),vars(p))
    p.pair(order,ack)
    for i,k in [(8230,8231),(8148,8149),(8168,8169),(8141,8142),(8205,8206),(8203,8204)]:
        p.pair(sources[i],sources[k])
    j=p.bridge()
    inv=j.inventory()
    need(j.h(sources[8234])==p.JOIN and j.source(inv,'issue')==sources[8160],'current')
    for k,n in [('side',8245),('S',8246),('issuer',8248),('first',8252)]:
        need(j.source(inv,k)==sources[n],'observer version')
    need(b"S,side=Y.service(Y.SIDE,a['side_receipt'])" in sources[8237] and
         b'receipt=S.start(**run_args)' in sources[8237] and b"self.tx=Journal(self.paths[-1])" in sources[8246]
         and b"self.paths=locations(trust)" in sources[8246] and b"{g['observer']}" in sources[8246],'observer scope')
    current='9fa35504f01a4b782d90d84544bc7284000e9434d69e4f5d8f9805eee32af7ce'
    p.pair(get(a/'ND_AUTHORITY_30H.md',current),get(a/'CLAIMS_ND_AUTHORITY_30H.txt','2a0c756dc45e1a51f8bc91f61abff90757f79d902a3cf5ae6dc57e9fd02cfcc3'))
    p.pair(get(a/'ND_AUTHORITY_30I.md','447881f1dd767bb298a995515c642c9f3f3d4e50272307022b53295f9c8f9bdf'),get(a/'CLAIMS_ND_AUTHORITY_30I.txt','3d2265c2149c08dd3f86b9cc654bb67de869b6a33d451941921986b8f804513e'))
    p.pair(get(a/'ND_AUTHORITY_30J.md','07303e4b77534dfd5a95673fdd59a47b0b8987d0f991552262552934bfb8f317'),get(a/'CLAIMS_ND_AUTHORITY_30J.txt','640e2aa7cfbe64263f2df8edc6849897c61ac2e5b33e5bfe4b3b614fd49fb41b'))
    p.pair(get(a/'ND_AUTHORITY_30L.md','ba134d1f07f98330bf3d739b09aa883acff8ee6dd24e4024a9b919fa662cf941'),get(a/'CLAIMS_ND_AUTHORITY_30L.txt','d1f21a2821f7b436e7b95da2a41f84de5004483acbf9abde4d8c064723182107'))
    p.pair(get(a/'ND_AUTHORITY_30M.md','6dc10de562f9ce848e5c4a64f2e17c304e90b46510e6a47c692f0e3342431b0f'),get(a/'CLAIMS_ND_AUTHORITY_30M.txt','4e0e752106bec9f9ac7bf1374c902a84ffce1afa9364177a4a785f4a3804f2d6'))
    p.pair(get(a/'ND_AUTHORITY_31A.md','13e20a6cb1381a961e885d07c2d33b9fea2d9b8d303d14f262955aae8336ace6'),get(a/'CLAIMS_ND_AUTHORITY_31A.txt','51414acd14b86c7fbaa97d418fe94c708e1e7c2b1fe783edecb53ac7ecd79f6d'))
    p.pair(get(a/'ND_AUTHORITY_31F.md',HORDER),get(a/'CLAIMS_ND_AUTHORITY_31F.txt','6e5275668888e3f925997dde47714a6b9814cf31844f1e7cec95385b10aa090b'))
    root=D/'q13r'
    pack=dict(x.split() for x in get(root/'manifest.txt','0662e9261ae372cf01a722da4582f90f423f21a43a17c3ee0384fbb40efaaad5').decode().splitlines())
    need(len(pack)==5 and all(get(root/n,d) for n,d in pack.items()),'release')
    p=types.ModuleType('bound13')
    file=root/'pack13.py'
    p.__file__=str(file)
    exec(compile(get(file,pack['pack13.py']),str(file),'exec',dont_inherit=True),vars(p))
    j=p.bridge()
    need(j.prior_inventory()==inv and j.EPOCH==EPOCH and j.ATTEMPT=='P12_ND_29Q13','generation')
    inv=j.inventory()
    j.bind13(a/'records/P12_ND_29Q13_31F_register.json','b709c5c5ef54beeeaf8a1e6279408b1550464041df09bef4439249fd15c32336',12873)
    q=j.registered30()
    need(q['admitted_ns']==1798687931887567100 and q['expires_ns']==1798792200000000000,'window')
    return p,j,inv
def cp(raw,pin):
    need(h(raw)==pin,'locked reference')
    seq=[]
    for x in ast.walk(ast.parse(raw)):
        if isinstance(x,ast.Dict):
            seq.extend(v for k,v in zip(x.keys,x.values) if getattr(k,'value',None)=='CP')
        if isinstance(x,ast.keyword) and x.arg=='CP':seq.append(x.value)
        if isinstance(x,ast.Assign) and any(getattr(t,'id',None)=='CP' for t in x.targets):seq.append(x.value)
    need(len(seq)==1,'CP source')
    a=ast.literal_eval(seq[0])
    need(type(a) in (tuple,list) and len(a)==3 and all(type(k) is str and len(k)==64 and
        all(t in '0123456789abcdef' for t in k) for k in a),'CP shape')
    return a
def save(p,b):
    with p.open('xb') as f:
        need(f.write(b)==len(b),'write')
        f.flush()
        os.fsync(f.fileno())
    need(get(p)==b,'readback')
def control(j,inv):
    v,n=j.scope30()
    Y,S=[j.module(inv,k) for k in ('side','S')]
    observer=str(PurePosixPath(Y.SIDE.as_posix())/'service_q3.py')
    need(Y.PINS['service_q3.py']==inv['S'][1],'identity')
    proofs={r:dict(epoch=EPOCH,sha256=f['sha256'],isolated_no_label=True,embedded={
        key:dict(sha256=pin,isolated_no_label=True) for key,pin in n[r].items()}) for r,f in v['files'].items()}
    q=j.registered30()
    raw,trust=j.private30(epoch=EPOCH,observer=observer,proofs=proofs,quote=q,
        valid_from_ns=q['admitted_ns'],valid_until_ns=q['expires_ns'])
    listed,_=j.control30(EPOCH,observer,proofs,raw,len(raw),q)
    need(observer not in S.locations(trust) and len(set(S.locations(trust)))==15,'channels')
    return q,raw,trust,listed
def unit(n):return (n+UNIT-1)//UNIT*UNIT
def charges(Q,Z,inv,j,side,support):
    j.prior_receipts(side,support)
    side,support=j.proposed13(inv)
    bundle=dict(Z.package(T))
    aux={file:j.source(inv,k) for k,file in [('S','service_q3.py'),('W','worker_q3.py'),('Z','deploy_q2.py')]}
    need({k:h(v) for k,v in aux.items()}==side and all(h(v)==support['parent/'+k] for k,v in bundle.items()),'candidate')
    # Helpers only. Charge journal + 2 FIFO in Q, 3 control versions and view in P.
    # Two new directories (work, programs), one block each. One block metadata
    # allowance per new control inode, including the two directories.
    sizes=[unit(len(j.source(inv,k))) for k in ('M','U','P')]
    control=Q.controls(Z,unit=UNIT,parent_files=bundle,parent_present=frozenset(),
        side_files=aux,side_present=frozenset(),additional_gross=(sum(sizes)+(2+12+57+117+3+15+12)*UNIT+540672+unit(len(j.read(D/"q13r/support/outer.py",Q.PINS["outer"]))),5+117+4+12),additional_present=(0,0))
    return control,(5*UNIT,0)
def main():
    op=sys.argv[1]
    p,j,inv=boot()
    if op=='software':
        S,M,A,U,P,K,Z,Q,J=[j.module(inv,k) for k in ('S','M','A','U','P','K','Z','issue','J')]
        Q.check(S=S,M=M,A=A,U=U,P=P,K=K,Z=Z,J=J)
        side,support=j.proposed13(inv)
        need(len(side)==3 and len(support)==9,'new')
        need(j.source(inv,'W')==j.source(j.prior_inventory(),'W'),'guard')
        for call in (lambda:K.slots(j.source(j.prior_inventory(),'bill')),
                     lambda:K.originals(j.source(j.prior_inventory(),'loader')),
                     lambda:Q.code(j.source(j.prior_inventory(),'S'),'S')):
            try:call()
            except ValueError:pass
            else:raise ValueError('drift')
        print('13 authentication programs, registration, planned local packages, unchanged guard and three drift refusals PASS')
        return
    if op=='mock':
        x=b"REF={'CP':"+repr(['a'*64,'b'*64,'c'*64]).encode()+b'}'
        need(len(cp(x,h(x)))==3,'mock')
        try:cp(x+b' ',h(x))
        except ValueError as e:need(str(e)=='locked reference','reason')
        else:raise ValueError('mock reject')
        print('order pins and receipt pairs, observer contract, CP parser exact and single change observed PASS expected PASS')
        return
    need(op in ('projection','independent','keeper'),'operation')
    top,sid=json.load(sys.stdin)
    top=Path(top)
    for tag in ['ACCESS_Q','ACCESS_Q8']:p.pair(get(top/(tag+'.md')),get(top/('CLAIMS_'+tag+'.txt')))
    proof=get(top/'two_original_29q06.json')
    decoded=p.parse(proof)
    need(decoded['owner']==sid,'owner')
    mapped=p.parse(get(top/'mapped_29q06.json'))
    sizes,side,support,parent=j.maps(inv,mapped,proof)
    q,raw,trust,v=control(j,inv)
    path=top/'review_31f.stage'
    def wire(obj):return json.dumps(j.box(obj),allow_nan=False,sort_keys=True,separators=(',',':')).encode()
    pending=top/'projection_31f.stage'
    view=wire(dict(order=HORDER,program=p.JOIN,generation=q['generation'],trust=trust,grant=raw))
    if op=='projection':
        j.fresh(q,time.time_ns())
        try:j.control30('P12_ND_29Q09_E30J',v['observer'],v['proofs'],raw,len(raw),q)
        except ValueError:pass
        else:raise AssertionError
        Q,Z=[j.module(inv,k) for k in ('issue','Z')]
        fees,private=charges(Q,Z,inv,j,side,support)
        save(pending,view)
        print('13 current projection secured, old epoch rejected, original receipts matched')
        print('control gross and reflected',fees,'private additions',private)
        return
    need(get(pending)==view,'retained control')
    if op=='independent':
        att=dict(order=decoded['authority'],authenticated_attempt=decoded['attempt'],authenticated_epoch=EPOCH,
            rows={k:(n,True) for k,n in sizes.items()})
        reviewed=j.reviewer30(trust=trust,attestation=att,side_receipt=side,support_receipt=support)
        save(path,wire(dict(order=HORDER,epoch=EPOCH,trust=trust,reviewed=reviewed,source=h(proof),
             receipt=h(get(top/'mapped_29q06.json')),generation=q['generation'],program=p.JOIN)))
        print('independent reviewer30 and actual receipts observed MATCH expected MATCH',flush=True)
        return
    r=j.decode(p.parse(get(path)))
    need(r['order']==HORDER and r['epoch']==EPOCH and r['trust']==trust and r['generation']==q['generation']
        and r['program']==p.JOIN and r['source']==h(proof) and r['receipt']==h(get(top/'mapped_29q06.json')),'review')
    K,J,M,A,S,P,U,Q,Z=[j.module(inv,k) for k in ('K','J','M','A','S','P','U','issue','Z')]
    bill=j.source(inv,'bill')
    slots=K.slots(bill)
    originals=K.originals(j.source(inv,'loader'))
    pair={k:get(T/slots[k],pin) for k,pin in originals.items()}
    need({k:len(b) for k,b in pair.items()}==sizes,'pair')
    print('two originals observed MATCH expected MATCH',flush=True)
    keys=cp(pair['reference_n.py'],originals['reference_n.py'])
    need(all(map(J.pin,keys)),'CP pin')
    print('CP ordered triple observed MATCH expected MATCH',flush=True)
    _,C=S.augment(A,M.Bound(j.source(inv,'client_q.py'),M.CLIENT,j.source(inv,'parent_q.py')),trust)
    ex,issuer,caps=r['reviewed']
    built=K.compose(C,J,trust=trust,grant_bytes=raw,epoch=EPOCH,issuer_pin=issuer,grant_cap=len(raw))
    proposal={slots[k]:(h(b),len(b)) for k,b in {**pair,**built}.items()}
    fees,private=charges(Q,Z,inv,j,side,support)
    fields,rows,extra=Q.compare(U,P,K,bill=bill,reviewed=r['reviewed'],proposed=proposal,unit=UNIT,
        grant_cap=len(raw),control=fees,private_extra=private,private_reflected=(0,0))
    j.reviewed30(r['reviewed'],fields,issuer,EPOCH,r['epoch'])
    K.pack(J,bill,originals,built,pair,fields,issuer)
    index=dict(cell='NDPNet',purpose='control-supervise',attempt=j.ATTEMPT,domain='P12_ND_29Q_AUDIT13',sequence=1)
    p.index(index)
    holder=dict(epoch=EPOCH,listed=v,CP=keys,pair=pair,index=index)
    review=dict(approved_fields=fields,issuer_pin=issuer,trust=trust,unit=UNIT,grant_cap=len(raw),rows=rows,extra=extra)
    desk=dict(quote=q,grant_bytes=raw,observer=v['observer'],paths={k:f['path'] for k,f in v['files'].items()})
    need(set(holder)==p.SECTIONS['holder'] and set(review)==p.SECTIONS['review'] and
         p.SECTIONS['desk']-set(desk)=={'terms','floor_bytes','floor_nodes','valid_from_ns','valid_until_ns'},'sections')
    need(P.quoted_growth(rows)==J.charge(UNIT,tuple(caps.values()),len(raw),extra),'gross')
    result=dict(holder=holder,review=review,desk=desk,order=HORDER,approval=h(get(path)),program=p.JOIN)
    save(top/'keeper_31f.stage',wire(result))
    print('five and partial desk observed MATCH expected MATCH')
    for name,(b,r,n,m) in rows.items():print(name,'gross_bytes',b,'reflected_bytes',r,'gross_nodes',n,'reflected_nodes',m,'net',b-r,n-m)
if __name__=='__main__':
    try:main()
    except BaseException as e:
        print('STOP',type(e).__name__)
        sys.exit(1)
