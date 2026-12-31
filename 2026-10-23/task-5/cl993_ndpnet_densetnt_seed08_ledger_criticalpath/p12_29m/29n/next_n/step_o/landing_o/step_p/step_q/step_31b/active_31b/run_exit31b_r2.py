"""Original custodian. One exit check. No live process or study access."""
from pathlib import Path
import datetime, json, traceback, contextlib, io, hashlib, time, sys, re
D=Path(__file__).resolve().parent
T=D.parents[9]
A=T/'cl_mainline_coord_resume_20261226/takeover'
ORDER=A/'DT_EXIT_31B_r2.md'
ACK=A/'CLAIMS_DT_EXIT_31B_r2.txt'
G='38e67ae6c2704190898e7f2e4c45601e022bfffe42ad9e77584d715ece1ca81d'
R='b55435ae10f32922ea836841df4918a572c015e5b63ba6be4a4e635267057390'
NOTES='6c8890ccca36b029cffd7bddf8a4a76a259ea7855d698e36aa913222fae740ae'
PLAN='e04d6c168dbe7c2536ac645d860a0a818ceb55e33fa1ca0610418b5c94593dd8'
LO='2026-12-31T05:14:00'
HI='2026-12-31T08:30:00'
ENTRY='cbf63995ab4a23e6dcf4de63d9cd7fb69f337e5a167daee980638aa6eff10e41'
POST='5d578dd410ba4d65be4e2d777f6dfd8554571206776b4d1f86141844f996ecec'
PRIOR='bec9c649024c1027ea86cbd4b8d195b348e9dacaf17a5ac074d94aa65f535e2d'
TREE='49d8d99421acbe30024c627ccbeb49bbcd93138a6c4eebb443a1c5252b857e5f'
BUS='dd03791fbece2616ef646a6f5995a6d34f46b5405369010c1a79ae108d50aa22'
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
    eq('observation authority',LO<=clock()<HI,True)
    exit_post=file(D/'records'/'biz31b_r2.post',POST)
    eq('verified prior return',b'ACTUAL EXIT wrapper=0 inner=1 supervisor unverified ' in exit_post and b'actual=1 expected=0 post=0d614d2ba2b3d6bb917fccb642a8fe2db122e47beffc99cdb45f3410c2d1c090 unchanged=True' in exit_post,True)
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
    for field in ('P12_DT_31B01_EXIT','P12_DT_31B_EXIT_AUDIT01','1 180','wait','exit-admin'):
        eq('literal '+field,field in text,True)
    eq('interpreter',Path(sys.executable)==A/'p12_dt_runtime_29n/py312/Scripts/python.exe',True)
    eq('runtime',bool(sys.platform=='win32' and __debug__ and sys.version_info[:2]==(3,12) and
         sys.dont_write_bytecode and sys.flags.isolated and sys.flags.utf8_mode),True)
    eq('argv',len(sys.argv),3)
    file(Path(__file__),sys.argv[1])
    file(D/'EXIT_31B_r2.plan',PLAN)
    file(D/'instance_exit31b.py',ENTRY)
    file(D/'page_exit31b_r2.py',NOTES)
    file(D.parent/'work'/'tree_o.py',TREE)
    prior=file(D/'records'/'biz31b_notice.post',PRIOR)
    eq('existing dispatch',prior.startswith(b'P12_DT_31B01 2 wrapper request exact observed=True expected=True ') and
       b'pending at check True' in prior and b'actual=0 expected=0' in prior,True)
    names={};data={}
    for row in text.split(chr(96)*3+'claims\n')[1].splitlines():
        if ' | sha | ' not in row and ' | exec | ' not in row:continue
        k,t,n,h=row.split(' | ')
        eq('claim '+k,n.startswith('T5\\') and k not in names,True)
        names[k]=(n[3:],h,t)
        data[k]=file(T/n[3:],h)
    eq('claims',len(names),38)
    eq('exec',sum(q[2]=='exec' for q in names.values()),21)
    eq('business grant',names['C7873'][1],BUS)
    eq('business receipt',names['C7874'][1],'26d83b4ca8433d28c73f9f485722171ee8a0744ce5cd4317867840260d3d76eb')
    eq('control of scope',names['C7845'][1],'90be643626ad593bafdc05675b28c12d8dc653685675d8a85ceb82268f179b5e')
    eq('origin',names['C7844'][1],'7117a283fb33926a1aa3b2c3a80d0634e8c5839d628b3e271b978298070a4f91')
    eq('signed entry',names['C9713'][1],ENTRY)
    eq('template',names['C7898'][1],'362d1fe80a99610def842a72189d4c316bf9c91addc11769f169110c7c430968')
    eq('reader',names['C7897'][1],'19faaf11f70238124d2d80473900bbd01f161dd05f9a32475e2037615a07117d')
    eq('PC pair',(names['C9711'][1],names['C9712'][1]),('835e3ca0fcdeb6026734a41452058adad203eeb84f348a82ef75df0ca0afa556','7af682f7974f845ca813cc05466ef9c0ac6c6159cef58120bf4ef83324ec02d9'))
    eq('former procedure only',names['C9710'][1],'dca8f06db94bfc7f5101dc383b830b19b3a65a5568c3cb889334b4f369ebc107')
    plans=[t for t in text.splitlines() if ' | plan | ' in t]
    eq('plans',plans,['C7600 | plan | B01-EXIT.P1-P3','C7601 | plan | LOG.P1-local-only'])
    eq('changed mandate',sha(doc+b' ')==G,False)
    for x,y in [('C9711','C9712'),('C7873','C7874'),('C7296','C7297'),('C7286','C7287'),('C7839','C7840')]:
        r=data[y].decode('utf-8-sig').splitlines()
        eq('approved '+x,r[1],'draft sha256 after fill: '+names[x][1])
        eq('result '+y,r[-1],'RESULT: PASS')
    return dict(order=ORDER,ack=ACK,doc=doc,proof=proof,grant=G,rc=R,plan=PLAN,first=PRIOR,exit_post=POST,tree=TREE,entry=ENTRY,names=names,plans=plans,roles=set(["instance_exit31b.py","launch_dense.py","reader_exit31b.py","status_exit31b.py.in","fit_junction.py","binding_31b.py","port_31b.py","dense_ready.py","startup_room.py","run_approved.py","foreground_29n.py","joint_budget.py","render_n.py","journal_o.py","build_clean.py","pack_o.py","handoff_control_o.py","custody_o.py","private_o.py","contact_o.py","seal_o.py"]))
def prepare(port,safe,u,ctx):
    x,p=port.x,port.p
    def val(n):return x.read(safe,u,n)
    approved=val('verified.json')
    ack=val('ordered_binding.json')
    ctx.update(verified=sha(approved),binding=sha(ack))
    v=json.loads(approved)
    bind=json.loads(ack)
    eq('same operation',bind['key'],port.a.index())
    eq('bound release',[bind['grant'],v['order']],[BUS]*2)
    eq('program',[bind['entry'],v['entry']],[port.reader.b.ENTRY]*2)
    eq('actual control',bind['control'],v['control'])
    base=p.private_root(u)
    with p.held(base,u):
        wait=json.loads(x.read(base,u,'wait2.json'))
        issued=json.loads(x.read(base,u,'issued2.json'))
        declared=x.read(base,u,'registration2.json')
        eq('wait',wait,dict(outer=0))
        eq('issued key',issued['key'],bind['key'])
        eq('release',(issued['request'],issued['release']),(bind['request'],BUS))
        eq('registered',sha(declared),v['registration'])
        eq('same binding',json.loads(declared)['binding'],bind)
        eq('same grant',json.loads(declared)['order'],BUS)
    needgen=bind['echo']['generation']
    eq('generation and interpreter',bool(port.j.digest(needgen) and port.j.digest(bind['python'])),True)
    eq('verified command',bind['request'],v['request'])
    eq('approved fields',port.j.wire(bind),ack)
    with p.held(safe/'records',u):
        intent=json.loads(x.read(safe/'records',u,'receipt.intent'))
    eq('issued attempt',intent['role'],list(port.a.EXPECTED))
    eq('request authority',[intent['grant'],intent['request'],intent['entry']],[BUS,v['request'],v['entry']])
    ctx.update(previous={
       'C15':(A/'DT_BUSINESS_31B_r2.md',BUS),'C16':(A/'CLAIMS_DT_BUSINESS_31B_r2.txt','26d83b4ca8433d28c73f9f485722171ee8a0744ce5cd4317867840260d3d76eb'),
       'C17':(A/'DT_PC_31B_r4.md','835e3ca0fcdeb6026734a41452058adad203eeb84f348a82ef75df0ca0afa556'),'C18':(A/'CLAIMS_DT_PC_31B_r4.txt','7af682f7974f845ca813cc05466ef9c0ac6c6159cef58120bf4ef83324ec02d9')})
    for x,y in [('C15','C16'),('C17','C18')]:
        left,h=ctx['previous'][x]
        file(left,h)
        proof=file(*ctx['previous'][y]).decode('utf-8-sig').splitlines()
        eq('authority '+x,(proof[1],proof[-1]),('draft sha256 after fill: '+h,'RESULT: PASS'))
    return dict(control_pin=v['control'],python_pin=bind['python'],generation=needgen)
def scans(port,rec,user):
    reg=json.loads(file(D/'records'/'commands_exit31b_r2.json',sys.argv[2]))
    pat=re.compile(r'(?i)\b(?:sudo|ssh|del|erase|rm|remove-item|move-item|copy-item|kill|shutdown|chmod|chown|reboot)\b|>\s*[^&]')
    reg['hits']=[[n,m.group()] for n,c in reg['commands'] for m in pat.finditer(c)]
    reg['driver']=[sys.executable,'-IB','-X','utf8',*sys.argv]
    reg['tools']={f.name:[m.group() for m in pat.finditer(f.read_text('utf8'))] for f in (
        Path(__file__),D/'page_exit31b_r2.py',D/'instance_exit31b.py',port.D/'reader_exit31b.py',port.D/'status_exit31b.py.in')}
    port.p.write(rec/'ledger_r2.json',port.p.jsonb(reg),user)
def go(ctx,port,scope,safe,support,root,u):
    global stage
    p,x=port.p,port.x
    rec=root/'records'
    stage='SCAN'
    scans(port,rec,u)
    stage='REVIEW'
    inputs=prepare(port,safe,u,ctx)
    def live():
        active()
        with p.held(safe/'records',u):
            closed=json.loads(x.read(safe/'records',u,'admission.post'))
        eq('prior exception',(closed['phase'],closed['category']),('supervisor','unverified'))
    live()
    cmd,accept=port.review(entry=ENTRY,inputs=inputs)
    a=port.a
    template=file(port.D/'status_exit31b.py.in',ctx['names']['C7898'][1]).decode('ascii')
    python=a.dt.r.PYTHON
    body=template+'\nraise SystemExit(once('+repr(inputs['control_pin'])+'))'
    check="printf '%s  %s\\n' "+inputs['python_pin']+' '+python+' | sha256sum -c --status -'
    expected=(a.dt.r.ENV+'\n'+check+'\nexec '+python+" -IBS - <<'DT31B1_EXIT'\n"+body+'\nDT31B1_EXIT\n').encode('ascii')
    eq('independent request',cmd==expected and cmd.startswith(b'nvidia-smi --help >/dev/null 2>&1 || exit $?\n'),True)
    eq('narrow',all(v in cmd for v in (b"'wait'",b"'failed'",b"'opened'",b"'returned'",b"'incomplete'",b"'administrative'")) and
       all(v not in cmd for v in (b'/proc/',b"'start'",b'cmdline',b'os.kill',b'os.listdir',b'os.scandir')),True)
    last=sha(expected)
    eq('distinct request shape',cmd.count(b'\nexec ')==1 and b'\r' not in cmd and cmd.isascii(),True)
    stage='APPENDIX'
    with port.available(ENTRY) as (place,user):
        eq('held',place==root and user==u,True)
        p.write(rec/'review.sh',cmd,u)
        with p.held(rec/'review.sh',u,False):
            raw,nexec,naccess=scope.page(port=port,ctx=ctx,support=support,safe=safe,root=root,
                driver=(Path(__file__),sys.argv[1]),me=(D/'page_exit31b_r2.py',NOTES),cmd=cmd,inputs=inputs)
            eq('roles',nexec,len(ctx['roles'])+4)
            eq('markers',all(('/once/'+n+' #').encode() in raw for n in ('wait','failed','opened','returned','incomplete','administrative')),True)
            stage='GATE'
            pin,ack=scope.gate(port=port,root=root,user=u,raw=raw,nexec=nexec,naccess=naccess)
            eq('new page readback',sha(x.read(rec,u,'access.md')),pin)
            with x.inherited(rec/'CLAIMS_access.txt',u,False):
                eq('new receipt readback',sha((rec/'CLAIMS_access.txt').read_bytes()),ack)
            eq('stored command',sha(x.read(rec,u,'review.sh')),last)
            p.write(rec/'accepted.json',p.jsonb(dict(time=clock(),request=last,order=G,receipt=R,
              entry=ENTRY,page=pin,ack=ack,roles=nexec,access=naccess,prior=BUS,scope=NOTES)),u)
    stage='AUTHORISED'
    with p.held(rec/'review.sh',u,False),p.held(rec/'access.md',u,False),x.inherited(rec/'CLAIMS_access.txt',u,False):
        file(ORDER,G);file(ACK,R);file(Path(__file__),sys.argv[1])
        eq('request immediate',sha((rec/'review.sh').read_bytes()),last)
        live()
        p.write(rec/'intent.json',p.jsonb(dict(at=clock(),order=G,original=BUS,request=last,
                  instance=port.reader.OBSERVATION_KEY,ordinal=1,timeout=180)),u)
        stage='CONTACT'
        print('PRIVATE SCOPE PASS Entering dedicated comparison '+clock(),file=sys.__stdout__,flush=True)
        receipt=port.on_shift(entry=ENTRY,inputs=inputs,doc=ctx['doc'],proof=ctx['proof'],order_pin=G,
             proof_pin=R,request_pin=last,timeout=180,cmd=cmd,accept=accept,returned=live)
    stage='AFTER'
    eq('retained',receipt[:2],(port.LABEL,'EXIT_VERIFIED_IN_CUSTODY'))
    eq('no ambiguity',absent(root/'unresolved.json'),True)
    eq('wait',json.loads(x.read(root,u,'wait.json')),dict(outer=0))
    data=json.loads(x.read(root,u,'witness.json'))
    issued=json.loads(x.read(root,u,'issued.json'))
    eq('dispatch',[issued[k] for k in ('order','claims','request','timeout')],[G,R,last,180])
    eq('issued content',sha(x.read(root,u,'REQUEST_EXIT.sh')),last)
    place=root/'ssh_log'/port.j.serial(1)
    with x.inherited(place,u,True),x.inherited(place/'meta.json',u,False):
        meta=json.loads((place/'meta.json').read_bytes())
    eq('inner',meta['rc'],0);eq('serial',meta['n'],1)
    eq('status SHA',sha(port.j.wire(data)+b'\n'),meta['stdout_sha256'])
    t=[datetime.datetime.fromisoformat(meta[k]).astimezone(TZ).strftime('%H%M%S') for k in ('start','end')]
    eq('clock',receipt[2:],(meta['start'],meta['end']))
    detail=json.loads(x.read(root,u,'observation.json'))
    eq('identity',detail,dict(key=port.a.index(),control=inputs['control_pin'],generation=inputs['generation'],request=last))
    stage='DONE'
    return 'EXIT CHECK rc=0/0 '+json.dumps(dict(time=t,status=data),sort_keys=True)
def main(log):
    global stage
    ctx=papers()
    stage='ORIGIN'
    sys.path.insert(0,str(D))
    import instance_exit31b as port,page_exit31b_r2 as scope
    eq('local origin',Path(port.__file__)==D/'instance_exit31b.py' and Path(scope.__file__)==D/'page_exit31b_r2.py',True)
    eq('linked',port.ADAPTER==ctx['names']['C7897'][1] and port.reader.REMOTE==ctx['names']['C7898'][1],True)
    eq('observer',port.reader.OBSERVATION_KEY,('DenseTNT','exit-admin','P12_DT_31B01_EXIT','P12_DT_31B_EXIT_AUDIT01',1))
    eq('current',port.a.EXPECTED,('DenseTNT','control-supervise','P12_DT_31B01','P12_DT_31B_AUDIT01',2))
    for code,f in [('C7897',port.reader),('C7844',port.reader.b),('C7845',port.a),('C7865',port.p),('C7864',port.x)]:
        eq('module '+code,Path(f.__file__)==T/ctx['names'][code][0],True)
    p=port.p;u=p.s.owner()
    base=p.private_root(u)
    support=base.with_name(base.name+'_support')
    safe=support/'business31b_r2'
    eq('dedicated',port.home(u) not in (base,support),True)
    stage='STAGE'
    active()
    stop=file(D/'records'/'run_exit31b.post','e9896263229dd05bcd87e626a91dc8799c8dc5edc2a5d12752fa0658e5f06651')
    eq('first stop',b'STOP REVIEW TypeError 180 196' in stop and b'actual=1 expected=0 post=450571535075adf1901308664798b6fc70851d1b340f075fd9ea20948b124e5b unchanged=True' in stop,True)
    with port.available(ENTRY) as (dest,user):
        eq('same instance',dest==port.home(u) and u==user,True)
        former=dest/'records'
        prior=json.loads(port.x.read(former,u,'before.json'))
        eq('prior caller',prior['pre'],'450571535075adf1901308664798b6fc70851d1b340f075fd9ea20948b124e5b')
        old=json.loads(port.x.read(former,u,'ledger.json'))
        eq('prior ledger',old['driver'][-2:]==['450571535075adf1901308664798b6fc70851d1b340f075fd9ea20948b124e5b','e86a993be0286e59c01fe62134052152816b22aaf259a703244329a778c359ed'],True)
        eq('no intent or review',all(absent(former/n) for n in ('intent.json','accepted.json','review.sh','access.md','CLAIMS_access.txt','gate.exit','gate.out','gate.err','before_r2.json','ledger_r2.json','after_r2.json')),True)
    with port.held_tree(u) as (root,ids),p.held(root/'records',u),p.held(support,u),p.held(safe,u):
        rec=root/'records'
        p.write(rec/'before_r2.json',p.jsonb(dict(time=clock(),checks=checks,pre=sha(Path(__file__).read_bytes()),
                  plan=(D/'EXIT_31B_r2.plan').read_text('utf8'))),u)
        try:
            result=go(ctx,port,scope,safe,support,root,u)
            file(Path(__file__),sys.argv[1]);file(D/'page_exit31b_r2.py',NOTES)
            return result
        except BaseException:
            traceback.print_exc(file=log)
            raise
        finally:
            p.write(rec/'after_r2.json',p.jsonb(dict(time=clock(),checks=checks,stage=stage,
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

