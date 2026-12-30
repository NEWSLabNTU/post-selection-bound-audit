"""Original holder, second operation still pending. One independent observation."""
from pathlib import Path
import datetime, json, traceback, contextlib, io, hashlib, time, sys, re
D=Path(__file__).resolve().parent
T=D.parents[9]
A=T/'cl_mainline_coord_resume_20261226/takeover'
ORDER=A/'DT_OBSERVE_30C.md'
ACK=A/'CLAIMS_DT_OBSERVE_30C.txt'
G='da199c90b53e928959349a0b2b4c846714d310ca4fef1f4aca96b0376b0da5e8'
R='1106233ec84dd2e332aae667c3fd3edd7d920b8e938c68e071e6ca627d473486'
ENTRY='f10a0b470374594e42e3e23b84504c3f0b2593d7446b9481602f77f98d8b339d'
NOTES='90fd55819f99f3afcfc05fbd835f23b8cfe530054c7d356c041b389107462831'
ROLE='4ea70b736e844e974af5d9d1c9625a657f034d70fb424a207c6a16913e13d590'
REPAIR='a77107aadbc6e209259a8048b760b45708e69ddc9256f4c394c8dd10a987bb3a'
PLAN='fcd6f05a8f7ac16020de46395a641f8d06b7ad3e278e08d2d2714eddd136427f'
PRIOR='345a65e3f545c37fdfa0a56b7eb780226f935a1de42dad75366fb9a8d2f9a17d'
TREE='41aeb69211c1cb8b5de6882c9f093371f404bcca5f02c2dba430c9faff2b8bdb'
BUS='a69d760d630416e230055f0699da80316cc7971faa175254565421b57af137c0'
TZ=datetime.timezone(datetime.timedelta(hours=8))
stage='PAPERS'
checks=[]
def sha(v):return hashlib.sha256(v).hexdigest()
def clock():return datetime.datetime.now(TZ).isoformat()
def encode(v):
    if type(v) is not bytes:return v
    raw=dict(codec='hex',n=len(v),payload=v.hex())
    r=json.loads(json.dumps(raw))
    if r['n']!=len(v) or bytes.fromhex(r['payload'])!=v:raise ValueError('loss')
    return raw
def eq(name,x,y):
    checks.append(dict(field=name,observed=encode(x),expected=encode(y)))
    if type(x)!=type(y) or x!=y:raise ValueError(name)
def active():
    eq('observation authority',clock()>='2026-12-30T11:07:00',True)
    eq('pending',absent(D/'records'/'biz30c.post'),True)
def file(p,h):
    eq(p.name+' resolved',p.resolve()==p,True)
    data=p.read_bytes()
    eq(p.name,sha(data),h)
    return data
def absent(p):
    try:p.lstat()
    except FileNotFoundError:return True
    return False
def papers():
    proof=file(ACK,R)
    rows=proof.decode('utf-8-sig').splitlines()
    eq('record',rows[1],'draft sha256 after fill: '+G)
    eq('success',rows[-1],'RESULT: PASS')
    doc=file(ORDER,G)
    text=doc.decode('utf-8-sig')
    active()
    for field in ('2026-12-30 11:07','P12_DT_30A01_PID','P12_DT_30A_PID_AUDIT01','九十秒','observe-PID'):
        eq('literal '+field,field in text,True)
    eq('interpreter',Path(sys.executable)==A/'p12_dt_runtime_29n/py312/Scripts/python.exe',True)
    eq('runtime',bool(sys.platform=='win32' and __debug__ and sys.version_info[:2]==(3,12) and
         sys.dont_write_bytecode and sys.flags.isolated and sys.flags.utf8_mode),True)
    eq('argv',len(sys.argv),3)
    file(Path(__file__),sys.argv[1])
    file(D/'OBSERVE_30C.plan',PLAN)
    file(D/'REPAIR_OBS30C.plan',REPAIR)
    file(D/'ROLE_OBS30C.plan',ROLE)
    file(D/'instance_obs30c.py',ENTRY)
    file(D/'page_obs30c_r3.py',NOTES)
    file(D.parent/'work'/'tree_o.py',TREE)
    prior=file(D/'records'/'biz30c_notice.post',PRIOR)
    eq('existing dispatch',prior.startswith(b'P12_DT_30A01 2 wrapper request exact observed=True expected=True ') and
       b'pending at check True' in prior and b'actual=0 expected=0' in prior,True)
    names={};data={}
    for row in text.split(chr(96)*3+'claims\n')[1].splitlines():
        if ' | sha | ' not in row and ' | exec | ' not in row:continue
        k,t,n,h=row.split(' | ')
        eq('claim '+k,n.startswith('T5\\') and k not in names,True)
        names[k]=(n[3:],h,t)
        data[k]=file(T/n[3:],h)
    eq('claims',len(names),37)
    eq('exec',sum(q[2]=='exec' for q in names.values()),20)
    eq('business grant',names['C7873'][1],BUS)
    eq('business receipt',names['C7874'][1],'d64c9e25e40259c2d1bd82ff1ef4e6d36865d01c0c3ef133e0c39ffad6bab3b3')
    eq('control of scope',names['C7845'][1],'245886f5d6053a67187b14649942d97e12850472e12ff7a053bf90f3b03aa8b1')
    eq('origin',names['C7844'][1],'289a6f8469997476c201015d6de7c1cdcf97918c0d1549647eebdf95d044dbcd')
    eq('new registration',b'1 accepted 10 rejected.' in data['C7900'] and b'rc=0' in data['C7900'],True)
    eq('changed mandate',sha(doc+b' ')==G,False)
    for x,y in [('C7873','C7874'),('C7296','C7297'),('C7286','C7287'),('C7839','C7840')]:
        r=data[y].decode('utf-8-sig').splitlines()
        eq('approved '+x,r[1],'draft sha256 after fill: '+names[x][1])
        eq('result '+y,r[-1],'RESULT: PASS')
    return dict(order=ORDER,ack=ACK,doc=doc,proof=proof,grant=G,rc=R,plan=PLAN,first=PRIOR,tree=TREE,entry=ENTRY,names=names,repair=REPAIR,role=ROLE)
def prepare(port,safe,u,ctx):
    x,p=port.x,port.p
    def val(n):return x.read(safe,u,n)
    approved=val('verified.json')
    ack=val('ordered_binding.json')
    ctx.update(verified=sha(approved),binding=sha(ack))
    v=json.loads(approved)
    bind=json.loads(ack)
    ctrl=val('approved_control.json')
    c=json.loads(ctrl)
    eq('same operation',bind['key'],port.a.index())
    eq('bound release',[bind['grant'],c['grant'],v['order']],[BUS]*3)
    eq('program',[bind['entry'],v['entry']],[port.reader.b.ENTRY]*2)
    eq('actual control',[bind['control'],sha(ctrl)],[v['control']]*2)
    eq('python',bind['python'],c['interpreter'])
    eq('generation',bind['echo']['generation'],c['generation'])
    eq('verified command',bind['request'],v['request'])
    eq('approved fields',port.j.wire(bind),ack)
    with p.held(safe/'records',u):
        intent=json.loads(x.read(safe/'records',u,'receipt.intent'))
    eq('issued attempt',intent['role'],list(port.a.EXPECTED))
    eq('request authority',[intent['grant'],intent['request'],intent['entry']],[BUS,v['request'],v['entry']])
    return dict(approved=ctrl,control_pin=v['control'],python_pin=c['interpreter'],generation=c['generation'])
def scans(port,rec,user):
    reg=json.loads(file(D/'records'/'commands_obs30c_r3.json',sys.argv[2]))
    pat=re.compile(r'(?i)\b(?:sudo|ssh|del|erase|rm|remove-item|move-item|copy-item|kill|shutdown|chmod|chown|reboot)\b|>\s*[^&]')
    reg['hits']=[[n,m.group()] for n,c in reg['commands'] for m in pat.finditer(c)]
    reg['driver']=[sys.executable,'-IB','-X','utf8',*sys.argv]
    reg['tools']={f.name:[m.group() for m in pat.finditer(f.read_text('utf8'))] for f in (
        Path(__file__),D/'page_obs30c_r3.py',D/'instance_obs30c.py',port.D/'pid_start_q.py',port.D/'observe_start_q.py.in')}
    port.p.write(rec/'ledger.json',port.p.jsonb(reg),user)
def go(ctx,port,scope,safe,support,root,u):
    global stage
    p,x=port.p,port.x
    rec=root/'records_r3'
    stage='SCAN'
    scans(port,rec,u)
    stage='REVIEW'
    inputs=prepare(port,safe,u,ctx)
    def live():
        active()
        eq('no driver exit',absent(safe/'records'/'driver.post'),True)
    live()
    cmd,accept=port.review(entry=ENTRY,inputs=inputs)
    a=port.a
    template=file(port.D/'observe_start_q.py.in',ctx['names']['C7898'][1]).decode('ascii')
    python=a.dt.r.PYTHON
    body=template+'\nraise SystemExit(once('+repr(inputs['control_pin'])+','+repr(inputs['generation'])+'))'
    check="printf '%s  %s\\n' "+inputs['python_pin']+' '+python+' | sha256sum -c --status -'
    expected=(a.dt.r.ENV+'\n'+check+'\nexec '+python+" -IBS - <<'DT30A1_PID'\n"+body+'\nDT30A1_PID\n').encode('ascii')
    eq('independent request',cmd==expected and cmd.startswith(b'nvidia-smi --help >/dev/null 2>&1 || exit $?\n'),True)
    eq('original command unchanged',x.read(root/'records',u,'review.sh'),cmd)
    last=sha(expected)
    eq('distinct request shape',cmd.count(b'\nexec ')==1 and b'\r' not in cmd and cmd.isascii(),True)
    stage='APPENDIX'
    with port.available(ENTRY) as (place,user):
        eq('held',place==root and user==u,True)
        p.write(rec/'review.sh',cmd,u)
        with p.held(rec/'review.sh',u,False):
            raw,nexec,naccess=scope.page(port=port,ctx=ctx,support=support,safe=safe,root=root,
                driver=(Path(__file__),sys.argv[1]),me=(D/'page_obs30c_r3.py',NOTES),cmd=cmd,inputs=inputs)
            eq('roles',nexec,25)
            def remote(v):
                return [line.split('#',1)[0].rstrip() for line in v.decode('utf8').splitlines() if ' | 241 | ' in line]
            eq('same station access',remote(raw)==remote(x.read(root/'records',u,'access.md')),True)
            stage='GATE'
            pin,ack=scope.gate(port=port,root=root,user=u,raw=raw,nexec=nexec,naccess=naccess)
            eq('new page readback',sha(x.read(rec,u,'access.md')),pin)
            with x.inherited(rec/'CLAIMS_access.txt',u,False):
                eq('new receipt readback',sha((rec/'CLAIMS_access.txt').read_bytes()),ack)
            eq('stored command',sha(x.read(rec,u,'review.sh')),last)
            p.write(rec/'accepted.json',p.jsonb(dict(time=clock(),request=last,order=G,receipt=R,
              entry=ENTRY,page=pin,ack=ack,roles=nexec,access=naccess,prior=BUS,scope=NOTES)),u)
    stage='AUTHORISED'
    with p.held(root/'records'/'review.sh',u,False),p.held(rec/'review.sh',u,False),p.held(rec/'access.md',u,False),x.inherited(rec/'CLAIMS_access.txt',u,False):
        file(ORDER,G);file(ACK,R);file(Path(__file__),sys.argv[1])
        eq('request immediate',sha((rec/'review.sh').read_bytes()),last)
        eq('original immediately prior',(root/'records'/'review.sh').read_bytes(),cmd)
        live()
        p.write(rec/'intent.json',p.jsonb(dict(at=clock(),order=G,original=BUS,request=last,
                  instance=port.reader.OBSERVATION_KEY,ordinal=1,timeout=90)),u)
        stage='CONTACT'
        receipt=port.on_shift(entry=ENTRY,inputs=inputs,doc=ctx['doc'],proof=ctx['proof'],order_pin=G,
             proof_pin=R,request_pin=last,timeout=90,cmd=cmd,accept=accept,live=live)
    stage='AFTER'
    eq('retained',receipt[:2],(port.LABEL,'PAIR_VERIFIED_IN_CUSTODY'))
    eq('no ambiguity',absent(root/'unresolved.json'),True)
    eq('wait',json.loads(x.read(root,u,'wait.json')),dict(outer=0))
    data=json.loads(x.read(root,u,'witness.json'))
    issued=json.loads(x.read(root,u,'issued.json'))
    eq('dispatch',[issued[k] for k in ('order','claims','request','timeout')],[G,R,last,90])
    eq('issued content',sha(x.read(root,u,'REQUEST_PID.sh')),last)
    place=root/'ssh_log'/port.j.serial(1)
    with x.inherited(place,u,True),x.inherited(place/'meta.json',u,False):
        meta=json.loads((place/'meta.json').read_bytes())
    eq('inner',meta['rc'],0);eq('serial',meta['n'],1)
    eq('status SHA',sha(port.j.wire(data)+b'\n'),meta['stdout_sha256'])
    t=[datetime.datetime.fromisoformat(meta[k]).astimezone(TZ).strftime('%H%M%S') for k in ('start','end')]
    eq('clock',receipt[2:],(meta['start'],meta['end']))
    detail=json.loads(x.read(root,u,'observation.json'))
    eq('actual custody',detail['key']==port.a.index() and all(
       detail[n]==data[n] for n in ('control','generation','parent_pid','child_pid')),True)
    stage='DONE'
    return ' '.join(['P12_DT_30A01_PID','1','PAIR_VERIFIED_IN_CUSTODY','outer=0','inner=0',meta['start'],meta['end']])
def main(log):
    global stage
    ctx=papers()
    stage='ORIGIN'
    sys.path.insert(0,str(D))
    import instance_obs30c as port,page_obs30c_r3 as scope
    eq('local origin',Path(port.__file__)==D/'instance_obs30c.py' and Path(scope.__file__)==D/'page_obs30c_r3.py',True)
    eq('linked',port.ADAPTER==ctx['names']['C7897'][1] and port.reader.REMOTE==ctx['names']['C7898'][1],True)
    eq('observer',port.reader.OBSERVATION_KEY,('DenseTNT','observe-PID','P12_DT_30A01_PID','P12_DT_30A_PID_AUDIT01',1))
    eq('current',port.a.EXPECTED,('DenseTNT','control-supervise','P12_DT_30A01','P12_DT_30A_AUDIT01',2))
    for code,f in [('C7897',port.reader),('C7844',port.reader.b),('C7845',port.a),('C7865',port.p),('C7864',port.x)]:
        eq('module '+code,Path(f.__file__)==T/ctx['names'][code][0],True)
    p=port.p;u=p.s.owner()
    base=p.private_root(u)
    support=base.with_name(base.name+'_support')
    safe=support/'business30c'
    eq('unused review revision',absent(port.home(u)/'records_r3'),True)
    eq('dedicated',port.home(u) not in {base,support,base.with_name(base.name+'_pid_29q')},True)
    stage='STAGE'
    active()
    with port.available(ENTRY) as (dest,user):
        eq('existing protected instance',dest==port.home(u) and user==u,True)
        prior=dest/'records'
        eq('unused authority',absent(prior/'intent.json') and absent(prior/'accepted.json'),True)
        eq('initial gate',port.x.read(prior,u,'gate.exit'),b'1')
        eq('initial scope',b'SUMMARY entries=221 refusals=0' in port.x.read(prior,u,'gate.out'),True)
        eq('initial gate diagnostics',port.x.read(prior,u,'gate.err'),b'')
        with port.x.inherited(prior/'CLAIMS_access.txt',u,False):
            report=(prior/'CLAIMS_access.txt').read_bytes()
            eq('retained refusal',b'REFUS' in report and b'C7870' in report,True)
        p.folder(dest/'records_r3',user)
    with port.held_tree(u) as (root,ids),p.held(root/'records',u),p.held(root/'records_r3',u),p.held(support,u),p.held(safe,u):
        rec=root/'records_r3'
        p.write(rec/'before.json',p.jsonb(dict(time=clock(),checks=checks,pre=sha(Path(__file__).read_bytes()),
                  plan=(D/'OBSERVE_30C.plan').read_text('utf8'))),u)
        try:
            result=go(ctx,port,scope,safe,support,root,u)
            file(Path(__file__),sys.argv[1]);file(D/'page_obs30c_r3.py',NOTES)
            return result
        except BaseException:
            traceback.print_exc(file=log)
            raise
        finally:
            p.write(rec/'after.json',p.jsonb(dict(time=clock(),checks=checks,stage=stage,
                     diagnostics=log.getvalue(),after=sha(Path(__file__).read_bytes()))),u)
if __name__=='__main__':
    log=io.StringIO()
    try:
        with contextlib.redirect_stdout(log),contextlib.redirect_stderr(log):
            msg=main(log)
        print(msg)
    except BaseException as exc:
        print('STOP',stage,type(exc).__name__,traceback.extract_tb(exc.__traceback__)[-1].lineno,len(checks))
        sys.exit(1)
