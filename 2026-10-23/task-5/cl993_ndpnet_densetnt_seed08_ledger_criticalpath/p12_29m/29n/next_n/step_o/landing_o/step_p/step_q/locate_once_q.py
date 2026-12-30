"""Single assigned administration after the original return. No CLI choice of
host, program, account, purpose, wait, result, issue number or replacement. No retry.
"""
from pathlib import Path
import datetime, json, traceback, contextlib, io, hashlib, time, sys, re
D=Path(__file__).resolve().parent
T=D.parents[7]
A=T/'cl_mainline_coord_resume_20261226/takeover'
ORDER=A/'DT_STOP_LOCATE_29Q_r2.md'
ACK=A/'CLAIMS_DT_STOP_LOCATE_29Q_r2.txt'
G='cb4dd5cc0a27855378c406a693a9607868996c3a05b57cd90bed09aea51035f7'
R='1ea0307e57c8fba206210ed583eebd8beb89fd708b97e304c34b9eb9a1349fef'
ENTRY='db6909a1b8b2b712179106820cd42c86abe48a2e8a4d014cffc763c92cea92be'
NOTES='bde59dff766669538a5fce3fa3793f911746784c571eede8c62f1c4b7b995ebc'
PLAN='77ee638d97f780479fe6bb00ffd7ffd50721488c868022a0b3c06492b144e31e'
PRIOR='3bb94762a04d126914dfda154046d340f85136095bf8546589148042774f9450'
TREE='66b29606e13fe8ef9e352949302038fbb23d31151c5caf30f4845d2ad234fc61'
BUS='81bf0e9501bbdd6714e5318fac73eb287397810269828217b165e7a444407fcf'
TZ=datetime.timezone(datetime.timedelta(hours=8))
LO=int(datetime.datetime(2026,12,29,22,59,tzinfo=TZ).timestamp())*10**9
HI=LO+3600*10**9
stage='PAPERS'
checks=[]
def sha(v):return hashlib.sha256(v).hexdigest()
def clock():return datetime.datetime.now(TZ).isoformat()
def eq(name,x,y):
    checks.append(dict(field=name,observed=x,expected=y))
    if type(x)!=type(y) or x!=y:raise ValueError(name)
def active():
    t=time.time_ns()
    checks.append(dict(clock=t,low=LO,high=HI))
    eq('time',LO<=t<HI,True)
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
    for field in ('2026-12-29 22:59','P12_DT_29P01_STOP','P12_DT_29Q_STOP_AUDIT01','--timeout 90'):
        eq('literal '+field,field in text,True)
    eq('interpreter',Path(sys.executable)==A/'p12_dt_runtime_29n/py312/Scripts/python.exe',True)
    eq('runtime',bool(sys.platform=='win32' and __debug__ and sys.version_info[:2]==(3,12) and
         sys.dont_write_bytecode and sys.flags.isolated and sys.flags.utf8_mode),True)
    eq('argv',len(sys.argv),2)
    file(Path(__file__),sys.argv[1])
    file(D/'locate_authorized.plan',PLAN)
    file(D/'status_after_return.plan',PRIOR)
    file(D/'stop_scope_q.py',NOTES)
    file(D.parents[2]/'tree_o.py',TREE)
    names={};data={}
    for row in text.split(chr(96)*3+'claims\n')[1].splitlines():
        if ' | sha | ' not in row and ' | exec | ' not in row:continue
        k,t,n,h=row.split(' | ')
        eq('claim '+k,n.startswith('T5\\') and k not in names,True)
        names[k]=(n[3:],h,t)
        data[k]=file(T/n[3:],h)
    eq('claims',len(names),35)
    eq('exec',sum(q[2]=='exec' for q in names.values()),20)
    eq('signed port',names['C7639'][1],ENTRY)
    eq('returned grant',names['C7554'][1],BUS)
    for x,y in [('C7554','C7555'),('C7296','C7297'),('C7286','C7287')]:
        r=data[y].decode('utf-8-sig').splitlines()
        eq('approved '+x,r[1],'draft sha256 after fill: '+names[x][1])
        eq('result '+y,r[-1],'RESULT: PASS')
    return dict(order=ORDER,ack=ACK,doc=doc,proof=proof,grant=G,rc=R,plan=PLAN,first=PRIOR,tree=TREE,names=names)
def prepare(port,safe,u):
    x,p=port.x,port.p
    def val(n):return x.read(safe,u,n)
    with p.held(safe/'records',u),p.held(safe/'records'/'class1',u),p.held(safe/'records'/'status1',u):
        failed=json.loads(x.read(safe/'records'/'class1',u,'check.post'))
        reviewed=json.loads(x.read(safe/'records'/'status1',u,'build.post'))
        eq('prior review',reviewed['after'],'f2e828428fe6e139dc121c8be2f54262144ab0ce13e9f0ed560a7e2b964c3117')
        eq('prior class',failed['after'],'4ecd97203f4af0bc1d6d5f2bc0da581f836fc615beb2c36f99d1a0003bc54412')
        eq('prior failure details',[failed['details'][f] for f in ('rc','stdout_shape','echo_only')],[1,'EMPTY',True])
        eq('error bytes',failed['details']['lengths'][1],0)
        eq('prior count',len(reviewed['checks']),50)
        eq('complete',all('error' not in x0 for x0 in (failed,reviewed)),True)
    v=json.loads(val('verified.json'))
    ctrl=val('approved_control.json')
    bind=json.loads(val('ordered_binding.json'))
    c=json.loads(ctrl)
    eq('same original key',bind['key'],port.a.index())
    eq('prior grant',[bind['grant'],c['grant'],v['order']],[BUS]*3)
    eq('control',[bind['control'],sha(ctrl)],[v['control']]*2)
    eq('python',bind['python'],c['interpreter'])
    eq('generation',bind['echo']['generation'],c['generation'])
    return dict(approved=ctrl,control_pin=v['control'],python_pin=c['interpreter'],generation=c['generation']),reviewed['request']
def scans(port,rec,user):
    reg=json.loads(sys.stdin.buffer.read().decode('utf-8-sig'))
    pat=re.compile(r'(?i)\b(?:sudo|ssh|del|erase|rm|remove-item|move-item|copy-item|kill|shutdown|chmod|chown|reboot)\b|>\s*[^&]')
    reg['hits']=[[n,m.group()] for n,c in reg['commands'] for m in pat.finditer(c)]
    reg['driver']=[sys.executable,'-IB','-X','utf8',*sys.argv]
    reg['tools']={f.name:[m.group() for m in pat.finditer(f.read_text('utf8'))] for f in (
        Path(__file__),D/'stop_scope_q.py',D/'post_port_q.py',D/'stop_reader_q.py',D/'stop_state_q.py.in')}
    port.p.write(rec/'ledger.json',port.p.jsonb(reg),user)
def go(ctx,port,scope,safe,support,root,u):
    global stage
    p,x=port.p,port.x
    rec=root/'records'
    stage='SCAN'
    scans(port,rec,u)
    stage='REVIEW'
    inputs,last=prepare(port,safe,u)
    cmd=port.review(entry=ENTRY,inputs=inputs)
    eq('exact original reviewed request',sha(cmd),last)
    eq('distinct request shape',cmd.count(b'\nexec ')==1 and b'\r' not in cmd and cmd.isascii(),True)
    stage='APPENDIX'
    with port.available(ENTRY) as (place,user):
        eq('held',place==root and user==u,True)
        p.write(rec/'review.sh',cmd,u)
        with p.held(rec/'review.sh',u,False):
            raw,nexec,naccess=scope.page(port=port,ctx=ctx,support=support,safe=safe,root=root,
                driver=(Path(__file__),sys.argv[1]),me=(D/'stop_scope_q.py',NOTES),cmd=cmd,inputs=inputs)
            eq('roles',nexec,24)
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
        active()
        p.write(rec/'intent.json',p.jsonb(dict(at=clock(),order=G,original=BUS,request=last,
                 instance='P12_DT_29Q_STOP_AUDIT01',ordinal=1,ttl=[LO,HI])),u)
        stage='CONTACT'
        receipt=port.on_shift(entry=ENTRY,inputs=inputs,doc=ctx['doc'],proof=ctx['proof'],order_pin=G,
             proof_pin=R,request_pin=last,timeout=90,from_ns=LO,until_ns=HI)
    stage='AFTER'
    eq('retained',receipt,(port.LABEL,'STATE_RETAINED_IN_CUSTODY'))
    eq('no ambiguity',absent(root/'unresolved.json'),True)
    eq('wait',json.loads(x.read(root,u,'wait.json')),dict(outer=0))
    data=json.loads(x.read(root,u,'status.json'))
    issued=json.loads(x.read(root,u,'issued.json'))
    eq('dispatch',[issued[k] for k in ('order','claims','request','timeout')],[G,R,last,90])
    eq('issued content',sha(x.read(root,u,'REQUEST_STOP.sh')),last)
    place=root/'ssh_log'/port.j.serial(1)
    with x.inherited(place,u,True),x.inherited(place/'meta.json',u,False):
        meta=json.loads((place/'meta.json').read_bytes())
    eq('inner',meta['rc'],0);eq('serial',meta['n'],1)
    eq('status SHA',sha(port.j.wire(data)+b'\n'),meta['stdout_sha256'])
    t=[datetime.datetime.fromisoformat(meta[k]).astimezone(TZ).strftime('%H%M%S') for k in ('start','end')]
    eq('state vocabulary',data['control'] in ('exact','different','absent') and data['wait'] in ('zero','nonzero','unknown'),True)
    bits='NA' if data['present'] is None else ''.join(str(int(data['present'][k])) for k in
         ('start','claim','opened','returned','wait','failed','incomplete','administrative'))
    stage='DONE'
    return ' '.join(['ADMIN','BOTH_ZERO',*t,data['control'],str(int(data['once'])),bits,str(int(data['start'])),str(int(data['claim'])),data['wait']])
def main(log):
    global stage
    ctx=papers()
    stage='ORIGIN'
    sys.path.insert(0,str(D))
    import post_port_q as port,stop_scope_q as scope
    eq('local origin',Path(port.__file__)==D/'post_port_q.py' and Path(scope.__file__)==D/'stop_scope_q.py',True)
    eq('linked',port.ADAPTER==ctx['names']['C7637'][1] and port.reader.REMOTE==ctx['names']['C7638'][1],True)
    p=port.p;u=p.s.owner()
    base=p.private_root(u)
    support=base.with_name(base.name+'_support')
    safe=support/'control_r4'
    eq('unused',absent(port.home(u)),True)
    eq('dedicated',port.home(u) not in {base,support,base.with_name(base.name+'_pid_29q')},True)
    stage='STAGE'
    active()
    port.stage_local(ENTRY)
    with port.held_tree(u) as (root,ids),p.held(root/'records',u),p.held(support,u),p.held(safe,u):
        rec=root/'records'
        p.write(rec/'before.json',p.jsonb(dict(time=clock(),checks=checks,pre=sha(Path(__file__).read_bytes()),
                  plan=(D/'locate_authorized.plan').read_text('utf8'))),u)
        try:
            result=go(ctx,port,scope,safe,support,root,u)
            file(Path(__file__),sys.argv[1]);file(D/'stop_scope_q.py',NOTES)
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