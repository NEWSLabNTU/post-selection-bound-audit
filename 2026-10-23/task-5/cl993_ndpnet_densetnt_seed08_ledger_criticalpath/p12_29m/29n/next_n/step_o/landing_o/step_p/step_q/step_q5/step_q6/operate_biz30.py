"""Single original DenseTNT registered duty. Current administrator handover only.
Blocked old assignment is history, not a route. No external signer or alternate port.
"""
import ast,contextlib,datetime,hashlib,importlib.util,io,json,re,sys,time,traceback
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[9]
A=T/'cl_mainline_coord_resume_20261226/takeover'
ORDER=A/'DT_BUSINESS_30A_r2.md'
ACK=A/'CLAIMS_DT_BUSINESS_30A_r2.txt'
GRANT='e95d889f63fdba8594a332c6179ffc037675b65c5ceff40284acddc0d45611b2'
RC='fbc07659edeb68208f310abdf9d09bf5c92f0dce4deebb917a7ebaa65c935fdd'
BOOK='a32c880d453b714b4c5d29ebdecaeebe242c3188af4ac8312f198721d27ecc82'
PAGE='91880f15403c6e960b513605b479286af90d429ae3118f61d9e59142cd2d96a2'
PLAN='cd3dd7318f5d42e40fd459e1a21ec9bdc83c5fc5f029a4fdb452cfbf9e03243d'
WHEN=datetime.timezone(datetime.timedelta(hours=8))
stage='ORDER'
checks=[]
def sha(b):return hashlib.sha256(b).hexdigest()
def exact(v):
    if type(v) is not bytes:return v
    t={'codec':'bytes-hex','length':len(v),'hex':v.hex()}
    r=json.loads(json.dumps(t))
    d=bytes.fromhex(r['hex'])
    if not (r['codec']=='bytes-hex' and type(d) is bytes and r['length']==len(d) and d==v):
        raise ValueError('loss')
    return t
def eq(k,u,v):
    checks.append(dict(field=k,observed=exact(u),expected=exact(v)))
    if type(u)!=type(v) or u!=v:raise ValueError(k)
def file(path,h):
    eq('absolute '+path.name,path==path.resolve(),True)
    b=path.read_bytes()
    eq('source '+path.name,sha(b),h)
    return b
def clock():return datetime.datetime.now(WHEN).isoformat()
def time_ok():
    t=clock()
    checks.append(dict(at=t))
    eq('window','2026-12-30T10:31:00'<=t<'2026-12-30T16:30:00',True)
def notice(code):
    print(code,file=sys.__stdout__,flush=True)
def module(path,pin):
    source=file(path,pin)
    spec=importlib.util.spec_from_file_location(path.stem,path)
    obj=importlib.util.module_from_spec(spec)
    exec(compile(source,str(path),'exec'),obj.__dict__)
    eq('origin '+path.name,Path(obj.__file__)==path,True)
    return obj
def papers():
    proof=file(ACK,RC)
    lines=proof.decode('utf-8-sig').splitlines()
    eq('adjacent',lines[1],'draft sha256 after fill: '+GRANT)
    eq('result',lines[-1],'RESULT: PASS')
    order=file(ORDER,GRANT)
    time_ok()
    eq('prefix',len(sys.argv),3)
    file(Path(__file__),sys.argv[1])
    eq('runtime',Path(sys.executable)==A/'p12_dt_runtime_29n/py312/Scripts/python.exe',True)
    eq('modes',bool(sys.platform=='win32' and sys.version_info[:2]==(3,12) and sys.flags.isolated and
          __debug__ and sys.dont_write_bytecode and sys.flags.utf8_mode),True)
    names={}
    for line in order.decode('utf-8-sig').split(chr(96)*3+'claims\n')[1].splitlines():
        if ' | sha | ' not in line and ' | exec | ' not in line:continue
        key,kind,path,digest=line.split(' | ')
        eq('literal '+key,path.startswith('T5\\') and key not in names,True)
        names[key]=(path[3:],digest,kind)
    eq('premises',len(names),83)
    eq('executors',sum(mode=='exec' for f,h,mode in names.values()),26)
    eq('coordinator issuer',names['C7954'][1],BOOK)
    eq('exact issuer',(T/names['C7954'][0])==A/'records/dt_book_30a.py',True)
    plan=file(D/'PLAN_BIZ30.txt',PLAN)
    file(D/'scope_biz30.py',PAGE)
    data={key:file(T/f,h) for key,(f,h,mode) in names.items()}
    for first,second in [('C7186','C7187'),('C7296','C7297'),('C7691','C7692'),('C7795','C7796'),
                         ('C7286','C7287'),('C7171','C7172'),('C7761','C7762'),('C7828','C7829'),('C7839','C7840'),('C7873','C7874'),('C7916','C7917'),('C8108','C8109'),('C8102','C8103')]:
        rows=data[second].decode('utf-8-sig').splitlines()
        eq('pair '+second,rows[1],'draft sha256 after fill: '+names[first][1])
        eq('source '+first,rows[-1],'RESULT: PASS')
    checks.append(dict(source='C7871 C7971',use='historical evidence only, retained'))
    eq('retired is distinct',GRANT not in (names['C7873'][1],names['C8108'][1]),True)
    eq('latest order',b'DT_CONTROL_ACCESS_Q5_r3.md' in order and b'CLAIMS_DT_CONTROL_ACCESS_Q5_r3.txt' in order,True)
    eq('independent software fixture','six rejected' in data['C7970'].decode('utf8') and b'rc=0' in data['C7970'],True)
    eq('allocation witness',b'rc=0' in data['C7841'] and b'12873 Q05' in data['C7841'],True)
    eq('current issue',sha(data['C7828']),'5e419838a37668c4c83f02094a42d8732f251cf4b2dd6003e5b97f56e592f282')
    eq('current receipt',sha(data['C7829']),'5ceafe265ac51a0a0278c618c43d17d243b74fc89f39f5546868c68231154e2a')
    eq('altered grant refused',sha(order+b' ')==GRANT,False)
    eq('help writes only to device',order.count(b'WRITE | 241 | /dev/null ')==1 and b'NOWRITE | 241 | /dev/null' not in order,True)
    eq('terminal cwd',Path.cwd()==T,True)
    file(D/'notice_biz30.py','c503c2065815592977eeea5bf4a7f1a1865e60d1a408eb22ca9fd43636aaeba1')
    return dict(doc=order,proof=proof,order=ORDER,ack=ACK,grant=GRANT,rc=RC,pairs=names,
                data=data,plan=PLAN),plan

def record_commands(p,rec,user):
    log=json.loads(file(D/'records'/'commands_biz30.json',sys.argv[2]))
    log['final']=[sys.executable,'-IB','-X','utf8',*sys.argv]
    pattern=re.compile(r'(?i)(?:\b(?:rm|del|erase|rmdir|remove-item|move-item|copy-item|sudo|ssh|taskkill|kill|chmod|chown|format-volume|shutdown|reboot)\b|>\s*[^&])')
    log['matches']=[[n,m.group()] for n,c in log['commands'] for m in pattern.finditer(c)]
    log['tool scan']={q.name:[m.group() for m in pattern.finditer(q.read_text('utf8'))]
                       for q in (Path(__file__),D/'scope_biz30.py')}
    log['source']='current Codex duty covered through the named wrapper. Real commands retained in the enclosed journal'
    p.write(rec/'scope.json',p.jsonb(log),user)

def act(ctx,plan,p,base,user,support,safe):
    global stage
    rec=safe/'records'
    pairs=ctx['pairs']
    helper=D/'scope_biz30.py'
    driver=Path(__file__)
    page=module(helper,PAGE)
    book=module(T/pairs['C7954'][0],BOOK)
    stage='ISSUER'
    time_ok()
    echo=json.loads(ctx['data']['C7868'])
    eq('independent committed echo',json.loads(json.dumps(book.reservation())),echo)
    eq('assignment',book.ATTEMPT=='P12_DT_29Q05' and book.AUDIT=='P12_DT_29Q_AUDIT05' and book.T==T,True)
    b,terms=book.for_holder(GRANT)
    a=b.port
    page.layout(a)
    eq('current filenames',(a.PAGE,a.ACK),('DT_CONTROL_ACCESS_Q5_r3.md','CLAIMS_DT_CONTROL_ACCESS_Q5_r3.txt'))
    eq('reader origin',Path(b.__file__)==T/pairs['C7956'][0],True)
    eq('actual port',Path(a.__file__)==T/pairs['C7955'][0],True)
    eq('same holder',p is a.p and p.s.owner()==user,True)
    eq('linked',a.EXPECTED,('DenseTNT','control-supervise','P12_DT_29Q05','P12_DT_29Q_AUDIT05',2))
    eq('actual projection',a.j.wire(terms['echo']),a.j.wire(echo))
    eq('reference entry',Path(a.__file__)==a.D/'port_q8.py' and a.D/'step_q'/'dt_terms_q8.py'==T/pairs['C7957'][0],True)
    eq('actual program set',a.code()==a.pins and a.T==T and a.O==D.parent/'work',True)
    eq('signed size declaration',b.FILES==pairs['C7870'][1] and b.ENTRY==pairs['C7955'][1] and b.WRAPPER==pairs['C7189'][1],True)
    eq('code line',b.CODE_LINE in ctx['doc'].decode('utf8'),True)
    eq('allocator',terms['echo']==terms['choice'][2]['DenseTNT'] and len(terms['echo'])==9,True)
    eq('control',sha(terms['approved']),terms['control_pin'])
    eq('grant',terms['grant'],GRANT)
    eq('row',terms['echo']['cpu']==22 and terms['echo']['generation']==book.gen,True)
    resources=terms['echo']['resources']
    eq('limits',[resources[k] for k in ('tasks','threads','allocated_bytes','wall_ns','scratch','inodes','free_inodes')],
       [8,8,32<<30,86400*10**9,64<<20,64,128])
    eq('cost basis',[terms[k] for k in ('frsize','other_bytes','other_inodes')],[4096,32<<20,32])
    fit=a.k.compare(frsize=terms['frsize'],extra_bytes=terms['other_bytes'],extra_nodes=terms['other_inodes'],
              ceiling_bytes=a.MAX_BYTES,ceiling_nodes=a.MAX_INODES,resources=resources,control_bytes=len(terms['approved']))
    eq('actual fit',fit['fit'],True)
    eq('node margins',[fit['margins'][k][1] for k in ('before_control','worker_lower_margin')],[63,29])
    eq('cost',fit['cost'],(42995712,42))
    ctx['control']=terms['control_pin']
    eq('reserved',fit['reserved'],(64<<20,64))
    stage='SOFTWARE_BIND'
    b.bind_signed_install(doc=ctx['data']['C7828'],proof=ctx['data']['C7829'],
                          order_pin=pairs['C7828'][1],proof_pin=pairs['C7829'][1])
    eq('prior signed',a.dt.bridge.ORDER==pairs['C7828'][1] and a.dt.bridge.PROOF==pairs['C7829'][1],True)
    stage='PRIVATE_REVIEW'
    cmd,body=a.for_private_review(terms=terms)
    eq('request',cmd.isascii() and b'\r' not in cmd and cmd.count(b'\nexec ')==1,True)
    eq('ordered binding',a.j.wire(json.loads(body)),body)
    eq('command pin',json.loads(body)['request'],sha(cmd))
    eq('issuer control',json.loads(body)['control'],ctx['control'])
    eq('request activation',a.j.sha(cmd)!=a.j.PIN,True)
    eq('wrapper first help',cmd.startswith(b'nvidia-smi --help >/dev/null 2>&1 || exit $?\n'),True)
    stage='ATTACHMENT'
    with a.x.locked() as (root,u):
        eq('same domain',root==base and u==user,True)
        for name,val in [('approved_control.json',terms['approved']),('ordered_binding.json',body),
                         ('reviewed_command.sh',cmd),('review_plan.txt',plan)]:
            p.write(safe/name,val,user)
        raw,executions,rows=page.compose(ctx=ctx,book=book,b=b,root=root,support=support,safe=safe,
                          cmd=cmd,body=body,driver=(driver,sys.argv[1]),me=(helper,PAGE))
        eq('roles',executions,30)
        stage='V6'
        with p.held(safe/'approved_control.json',user,False),p.held(safe/'reviewed_command.sh',user,False),\
                p.held(safe/'ordered_binding.json',user,False):
            pin,ack=page.gate(b=b,root=root,support=support,safe=safe,user=user,raw=raw,nexec=executions,naccess=rows)
            eq('command readback',(safe/'reviewed_command.sh').read_bytes()==cmd,True)
            eq('body readback',(safe/'ordered_binding.json').read_bytes()==body,True)
            eq('control readback',(safe/'approved_control.json').read_bytes()==terms['approved'],True)
        stage='BOUND'
        request_pin=sha(cmd)
        args=b.arguments(terms=terms,doc=ctx['doc'],proof=ctx['proof'],order_pin=GRANT,proof_pin=RC,
                         annex_pin=pin,ack_pin=ack,request_pin=request_pin)
        registration=a._annex(root,user,args['release'],body)
        eq('order binding',json.loads(registration)['order'],GRANT)
        p.write(safe/'verified.json',a.j.wire(dict(pin=pin,ack=ack,request=request_pin,
                control=ctx['control'],order=GRANT,entry=b.ENTRY,rows=rows,executions=executions,
                registration=sha(registration),time=clock())),user)
        for k in ('C7954','C7956','C7955','C7870','C7846','C7957','C7864','C7865','C7868','C7828','C7829'):
            f,h,_=pairs[k]
            file(T/f,h)
        file(ORDER,GRANT)
        file(ACK,RC)
        file(driver,sys.argv[1])
        file(helper,PAGE)
        p.write(rec/'context.json',p.jsonb(dict(checks=checks,fit=fit,
            observation='not collected',admin_projection='separate permit only',approved_source='C7954')),user)
        notice('ANNEX PASS V6 OWNER_VERIFIED '+str(rows)+' '+str(executions))
    stage='SUBMIT'
    time_ok()
    p.write(rec/'receipt.intent',p.jsonb(dict(at=clock(),role=a.EXPECTED,
                                       grant=GRANT,request=request_pin,entry=b.ENTRY)),user)
    notice('ENTERING ORIGINAL FOREGROUND '+clock())
    try:
        result=a.on_shift(**args)
    except b.DiagnosticStop as stopped:
        stage='EXIT_INNER_1'
        p.write(rec/'admission.post',p.jsonb(dict(at=clock(),phase=stopped.phase,category=stopped.category)),user)
        notice('ACTUAL EXIT wrapper=0 inner=1 '+stopped.phase+' '+stopped.category+' '+clock())
        raise
    stage='RETURN'
    retained=json.loads(a.x.read(base,user,'retained2.json'))
    row=retained['evidence'][1]
    eq('wrapper and actual',[retained['outer'],row['number'],row['exit']],[0,2,0])
    notice('ACTUAL EXIT wrapper=0 inner=0 '+row['start']+' '+row['end'])
    eq('foreground returned',result,(a.EXPECTED,'PRIVATE_RECONCILIATION_REQUIRED'))
    eq('driver after',sha(driver.read_bytes()),sys.argv[1])
    eq('annex program after',sha(helper.read_bytes()),PAGE)
    stage='RETURNED'

def run(out,err):
    global stage
    ctx,plan=papers()
    stage='PROTECTION'
    sys.path.insert(0,str(D.parent/'work'))
    import private_o as p
    eq('owner origin',Path(p.__file__)==T/ctx['pairs']['C7865'][0],True)
    user=p.s.owner()
    with p.chain(user) as (base,seq):
        support=base.with_name(base.name+'_support')
        with p.held(support,user):
            safe=support/'d3'
            for n in (support/'DT_CONTROL_ACCESS_Q5_r3.md',support/'CLAIMS_DT_CONTROL_ACCESS_Q5_r3.txt',safe):
                try:n.lstat()
                except FileNotFoundError:continue
                raise ValueError('occupied')
            p.folder(safe,user)
            with p.held(safe,user):
                rec=safe/'records'
                p.folder(rec,user)
                with p.held(rec,user):
                    p.write(rec/'driver.pre',p.jsonb(dict(at=clock(),checks=checks,
                            authority=GRANT,plan=plan.decode(),pre=sha(Path(__file__).read_bytes()))),user)
                    try:
                        stage='COMMANDS'
                        record_commands(p,rec,user)
                        act(ctx,plan,p,base,user,support,safe)
                    except BaseException:
                        traceback.print_exc(file=err)
                        raise
                    finally:
                        p.write(rec/'driver.post',p.jsonb(dict(at=clock(),stage=stage,checks=checks,
                               stdout=out.getvalue(),stderr=err.getvalue(),after=sha(Path(__file__).read_bytes()))),user)
if __name__=='__main__':
    out,err=io.StringIO(),io.StringIO()
    try:
        with contextlib.redirect_stdout(out),contextlib.redirect_stderr(err):
            run(out,err)
    except BaseException as exc:
        loc=traceback.extract_tb(exc.__traceback__)[-1]
        notice('STOP '+stage+' '+type(exc).__name__+' '+clock()+' at '+str(loc.lineno))
        sys.exit(1)
    notice('FOREGROUND RETURNED RECONCILIATION SEPARATE')

