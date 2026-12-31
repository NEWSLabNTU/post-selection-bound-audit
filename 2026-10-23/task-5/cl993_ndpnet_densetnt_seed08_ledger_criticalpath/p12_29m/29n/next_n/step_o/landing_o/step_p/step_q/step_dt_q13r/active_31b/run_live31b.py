"""Original holder, second operation still pending. One independent observation."""
from pathlib import Path
import datetime, json, traceback, contextlib, io, hashlib, time, sys, re
D=Path(__file__).resolve().parent
T=D.parents[9]
A=T/'cl_mainline_coord_resume_20261226/takeover'
ORDER=A/'DT_OBSERVE_31B3.md'
ACK=A/'CLAIMS_DT_OBSERVE_31B3.txt'
G='6bb7f54bbfff5738a9c673517806eaa1323d79b2f1dc8898a8f21f91c6b4c296'
R='864ec5c0799abfd40f1bf37db79439f54fee7fce2f35495d3b119e9713163acc'
NOTES='6279302987d04b3e61fb84c64a1748bac91a960ea863866b46d83d1db68dc8b9'
PLAN='d36e64849ba87973fd190f605b73c0bfc8e7669adb52dfce48388a9e4e95e152'
LO='2026-12-31T15:37:08'
HI='2026-12-31T18:40:00'
ENTRY='368873d5e07c1b9892ddaac4583ad905a28bececa4857c6c89316599dbcc29cb'
PRIOR='d5f6658d5c6713427777d0d23882f423b3d62e4fe57ce3f12c009d14f89f39d8'
TREE='5d470e2fae83b6259fa6bd9922b1ff2d3a584486f31bcb508aa9fedcb0eb0b42'
BUS='5bf7dffa8c9f0faca5ba7ea73039c9e9069efa52e7b59813b28f77671c90d607'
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
    eq('dispatch timing','2026-12-31T16:40:00'<=clock()<'2026-12-31T16:48:00',True)
    eq('pending',sha((D/'records'/'biz31b.post').read_bytes()),'18be9cda3b7da2785261b18b8daf65d62d53db6d8edb95aed1230a2294f873b3')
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
    for field in ('P12_DT_31B03_LIVE','P12_DT_31B_PID_AUDIT03','1 180','60','live-PID'):
        eq('literal '+field,field in text,True)
    eq('interpreter',Path(sys.executable)==A/'p12_dt_runtime_29n/py312/Scripts/python.exe',True)
    eq('runtime',bool(sys.platform=='win32' and __debug__ and sys.version_info[:2]==(3,12) and
         sys.dont_write_bytecode and sys.flags.isolated and sys.flags.utf8_mode),True)
    eq('argv',len(sys.argv),3)
    file(Path(__file__),sys.argv[1])
    file(D/'LIVE_31B.plan',PLAN)
    file(D/'instance_live31b.py',ENTRY)
    file(D/'page_live31b.py',NOTES)
    file(D.parent/'work'/'tree_o.py',TREE)
    prior=file(D/'records'/'biz31b_notice.post',PRIOR)
    eq('existing dispatch',prior.startswith(b'P12_DT_31B03 2 wrapper request exact observed=True expected=True ') and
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
    eq('business receipt',names['C7874'][1],'f8f560011954f743cab53247cb6d8e4a5d3ce2e62f4bd14f19629fae459a64bb')
    eq('control of scope',names['C7845'][1],'b4a2f128dd9516d5cf29f508b6a1e5cc08f3cdbab82d57e3851afaae1b4e340c')
    eq('origin',names['C7844'][1],'30b7ec3bceca43952710431cfb34a469e215bb6928cc1f6d4df50d884a3f9323')
    eq('signed entry',names['C9713'][1],ENTRY)
    eq('template',names['C7898'][1],'5477d0ff761b8794a3223ffde510dbc4ae2c77f5bfa9939a5ae4754ccc5959c7')
    eq('reader',names['C7897'][1],'aba10b98e9d2f479de4d219a7de68ad81425ec2b3df035a30c5e00b95d2e895f')
    eq('PC pair',(names['C9711'][1],names['C9712'][1]),('835e3ca0fcdeb6026734a41452058adad203eeb84f348a82ef75df0ca0afa556','7af682f7974f845ca813cc05466ef9c0ac6c6159cef58120bf4ef83324ec02d9'))
    eq('former procedure only',names['C9710'][1],'dca8f06db94bfc7f5101dc383b830b19b3a65a5568c3cb889334b4f369ebc107')
    plans=[t for t in text.splitlines() if ' | plan | ' in t]
    eq('plans',plans,['C7600 | plan | B03-LIVE.P1-P3','C7601 | plan | LOG.P1-local-only'])
    eq('changed mandate',sha(doc+b' ')==G,False)
    for x,y in [('C9711','C9712'),('C7873','C7874'),('C7296','C7297'),('C7286','C7287'),('C7839','C7840')]:
        r=data[y].decode('utf-8-sig').splitlines()
        eq('approved '+x,r[1],'draft sha256 after fill: '+names[x][1])
        eq('result '+y,r[-1],'RESULT: PASS')
    return dict(order=ORDER,ack=ACK,doc=doc,proof=proof,grant=G,rc=R,plan=PLAN,first=PRIOR,tree=TREE,entry=ENTRY,names=names,plans=plans,roles=set(["instance_live31b.py","launch_dense.py","reader_live31b.py","pair_live31b.py.in","fit_junction.py","binding_31b03.py","port_31b03.py","dense_ready.py","startup_room.py","run_approved.py","foreground_29n.py","joint_budget.py","render_n.py","journal_o.py","build_clean.py","pack_o.py","handoff_control_o.py","custody_o.py","private_o.py","contact_o.py","seal_o.py"]))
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
    ctx.update(previous={
       'C15':(A/'DT_BUSINESS_31B3.md',BUS),'C16':(A/'CLAIMS_DT_BUSINESS_31B3.txt','f8f560011954f743cab53247cb6d8e4a5d3ce2e62f4bd14f19629fae459a64bb'),
       'C17':(A/'DT_PC_31B_r4.md','835e3ca0fcdeb6026734a41452058adad203eeb84f348a82ef75df0ca0afa556'),'C18':(A/'CLAIMS_DT_PC_31B_r4.txt','7af682f7974f845ca813cc05466ef9c0ac6c6159cef58120bf4ef83324ec02d9')})
    for x,y in [('C15','C16'),('C17','C18')]:
        left,h=ctx['previous'][x]
        file(left,h)
        proof=file(*ctx['previous'][y]).decode('utf-8-sig').splitlines()
        eq('authority '+x,(proof[1],proof[-1]),('draft sha256 after fill: '+h,'RESULT: PASS'))
    return dict(approved=ctrl,control_pin=v['control'],python_pin=c['interpreter'],generation=c['generation'])
def scans(port,rec,user):
    reg=json.loads(file(D/'records'/'commands_live31b.json',sys.argv[2]))
    pat=re.compile(r'(?i)\b(?:sudo|ssh|del|erase|rm|remove-item|move-item|copy-item|kill|shutdown|chmod|chown|reboot)\b|>\s*[^&]')
    reg['hits']=[[n,m.group()] for n,c in reg['commands'] for m in pat.finditer(c)]
    reg['driver']=[sys.executable,'-IB','-X','utf8',*sys.argv]
    reg['tools']={f.name:[m.group() for m in pat.finditer(f.read_text('utf8'))] for f in (
        Path(__file__),D/'page_live31b.py',D/'instance_live31b.py',port.D/'reader_live31b.py',port.D/'pair_live31b.py.in')}
    port.p.write(rec/'ledger.json',port.p.jsonb(reg),user)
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
        eq('no driver exit',absent(safe/'records'/'driver.post'),True)
    live()
    cmd,accept=port.review(entry=ENTRY,inputs=inputs)
    a=port.a
    template=file(port.D/'pair_live31b.py.in',ctx['names']['C7898'][1]).decode('ascii')
    python=a.dt.r.PYTHON
    body=template+'\nraise SystemExit(once('+repr(inputs['control_pin'])+','+repr(inputs['generation'])+'))'
    check="printf '%s  %s\\n' "+inputs['python_pin']+' '+python+' | sha256sum -c --status -'
    expected=(a.dt.r.ENV+'\n'+check+'\nexec '+python+" -IBS - <<'DT31B3_LIVE'\n"+body+'\nDT31B3_LIVE\n').encode('ascii')
    eq('independent request',cmd==expected and cmd.startswith(b'nvidia-smi --help >/dev/null 2>&1 || exit $?\n'),True)
    eq('narrow',all(v in cmd for v in (b'/proc/',b"'/children'",b"'start'",b"'stat'",b'time.sleep(60)')) and
       all(v not in cmd for v in (b'cmdline',b'wchan',b"'io'",b'os.kill',b'os.listdir',b'os.scandir')),True)
    last=sha(expected)
    eq('distinct request shape',cmd.count(b'\nexec ')==1 and b'\r' not in cmd and cmd.isascii(),True)
    stage='APPENDIX'
    with port.available(ENTRY) as (place,user):
        eq('held',place==root and user==u,True)
        p.write(rec/'review.sh',cmd,u)
        with p.held(rec/'review.sh',u,False):
            raw,nexec,naccess=scope.page(port=port,ctx=ctx,support=support,safe=safe,root=root,
                driver=(Path(__file__),sys.argv[1]),me=(D/'page_live31b.py',NOTES),cmd=cmd,inputs=inputs)
            eq('roles',nexec,len(ctx['roles'])+4)
            eq('marker only',b'/once/start #' in raw,True)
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
             proof_pin=R,request_pin=last,timeout=180,cmd=cmd,accept=accept,live=live)
    stage='AFTER'
    eq('retained',receipt[:2],(port.LABEL,'PAIR_VERIFIED_IN_CUSTODY'))
    eq('no ambiguity',absent(root/'unresolved.json'),True)
    eq('wait',json.loads(x.read(root,u,'wait.json')),dict(outer=0))
    data=json.loads(x.read(root,u,'witness.json'))
    issued=json.loads(x.read(root,u,'issued.json'))
    eq('dispatch',[issued[k] for k in ('order','claims','request','timeout')],[G,R,last,180])
    eq('issued content',sha(x.read(root,u,'REQUEST_LIVE.sh')),last)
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
    values=port.reader.deltas(data)
    t=[datetime.datetime.fromtimestamp(f['at']/1e9,TZ).isoformat(timespec='milliseconds') for f in data['frames']]
    stage='DONE'
    return 'LIVE CHECK rc=0/0 '+json.dumps(dict(time=t,delta=values),sort_keys=True)
def main(log):
    global stage
    ctx=papers()
    stage='ORIGIN'
    sys.path.insert(0,str(D))
    import instance_live31b as port,page_live31b as scope
    eq('local origin',Path(port.__file__)==D/'instance_live31b.py' and Path(scope.__file__)==D/'page_live31b.py',True)
    eq('linked',port.ADAPTER==ctx['names']['C7897'][1] and port.reader.REMOTE==ctx['names']['C7898'][1],True)
    eq('observer',port.reader.OBSERVATION_KEY,('DenseTNT','live-PID','P12_DT_31B03_LIVE','P12_DT_31B_PID_AUDIT03',1))
    eq('current',port.a.EXPECTED,('DenseTNT','control-supervise','P12_DT_31B03','P12_DT_31B_AUDIT03',2))
    for code,f in [('C7897',port.reader),('C7844',port.reader.b),('C7845',port.a),('C7865',port.p),('C7864',port.x)]:
        eq('module '+code,Path(f.__file__)==T/ctx['names'][code][0],True)
    p=port.p;u=p.s.owner()
    base=p.private_root(u)
    support=base.with_name(base.name+'_support')
    safe=support/'business31b'
    eq('dedicated',port.home(u) not in (base,support),True)
    stage='STAGE'
    active()
    eq('unique instance',absent(port.home(u)),True)
    port.stage_local(ENTRY)
    with port.held_tree(u) as (root,ids),p.held(root/'records',u),p.held(support,u),p.held(safe,u):
        rec=root/'records'
        p.write(rec/'before.json',p.jsonb(dict(time=clock(),checks=checks,pre=sha(Path(__file__).read_bytes()),
                  plan=(D/'LIVE_31B.plan').read_text('utf8'))),u)
        try:
            result=go(ctx,port,scope,safe,support,root,u)
            file(Path(__file__),sys.argv[1]);file(D/'page_live31b.py',NOTES)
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
