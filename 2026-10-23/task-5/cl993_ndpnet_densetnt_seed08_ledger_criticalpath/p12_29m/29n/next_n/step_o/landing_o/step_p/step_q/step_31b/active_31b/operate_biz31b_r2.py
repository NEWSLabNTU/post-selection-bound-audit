"""Single original DenseTNT registered duty. Current administrator handover only.
Blocked old assignment is history, not a route. No external signer or alternate port.
"""
import ast,contextlib,datetime,hashlib,importlib.util,io,json,re,sys,time,traceback
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[9]
A=T/'cl_mainline_coord_resume_20261226/takeover'
ORDER=A/'DT_BUSINESS_31B_r2.md'
ACK=A/'CLAIMS_DT_BUSINESS_31B_r2.txt'
GRANT='dd03791fbece2616ef646a6f5995a6d34f46b5405369010c1a79ae108d50aa22'
RC='26d83b4ca8433d28c73f9f485722171ee8a0744ce5cd4317867840260d3d76eb'
BOOK='33f5b05bbaba93453ce206f01819470a5ec749f05cd50a963bbcb7438fb8549b'
PAGE='340ed04ba7c973ae241361a7d7dae9997e1d0ac3217855f7025cb84844cd49e2'
PLAN='c5eb1014dc0c213a8f12a35b034ca6062e9cca194173634ebbcdca6e34b61ec3'
PC_PIN='c76e005bcadeb1dbfca500ea5e3614e53fea250da10645403db4d98e45a43a09'
PC_DOC='835e3ca0fcdeb6026734a41452058adad203eeb84f348a82ef75df0ca0afa556'
PC_RC='7af682f7974f845ca813cc05466ef9c0ac6c6159cef58120bf4ef83324ec02d9'
PCO=A/'DT_PC_31B_r4.md'
PCA=A/'CLAIMS_DT_PC_31B_r4.txt'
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
    eq('window','2026-12-31T03:31:00'<=t<'2026-12-31T08:30:00',True)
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
    cp=file(PCA,PC_RC)
    cl=cp.decode('utf-8-sig').splitlines()
    eq('pc correspondence',cl[1],'draft sha256 after fill: '+PC_DOC)
    eq('pc result',cl[-1],'RESULT: PASS')
    cd=file(PCO,PC_DOC)
    pc=dict(doc=cd,proof=cp,order_pin=PC_DOC,proof_pin=PC_RC,entry_pin=PC_PIN)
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
    eq('premises',len(names),75)
    eq('executors',sum(mode=='exec' for f,h,mode in names.values()),26)
    eq('coordinator issuer',names['C7954'][1],BOOK)
    eq('exact issuer',(T/names['C7954'][0])==A/'records/dt_book_31b.py',True)
    plan=file(D/'PLAN_BIZ31B_r2.txt',PLAN)
    file(D/'scope_biz31b_r2.py',PAGE)
    data={key:file(T/f,h) for key,(f,h,mode) in names.items()}
    for first,second in [('C7186','C7187'),('C7296','C7297'),('C7691','C7692'),('C7795','C7796'),
                         ('C7286','C7287'),('C7171','C7172'),('C7761','C7762'),('C7828','C7829'),('C7839','C7840')]:
        rows=data[second].decode('utf-8-sig').splitlines()
        eq('pair '+second,rows[1],'draft sha256 after fill: '+names[first][1])
        eq('source '+first,rows[-1],'RESULT: PASS')
    checks.append(dict(source='earlier window and 29Q05',use='retained history only, never executable'))
    eq('separate authority',GRANT not in (names['C7828'][1],names['C7839'][1]) and GRANT!='e95d889f63fdba8594a332c6179ffc037675b65c5ceff40284acddc0d45611b2',True)
    eq('latest order',b'DT_CONTROL_ACCESS_31B1.md' in order and b'CLAIMS_DT_CONTROL_ACCESS_31B1.txt' in order,True)
    eq('control build',b'5bd32e0da43f7a4ef5f8456ec5701f3becf7eff570d93976537cdd0d3441f397' in data['C8219'] and
        b'actual=0 expected=0 post=5bd32e0da43f7a4ef5f8456ec5701f3becf7eff570d93976537cdd0d3441f397 unchanged=True' in data['C8222'],True)
    dt=data['C8213'].decode('utf8').rstrip().splitlines()
    eq('orthogonal source',dt[0],'DenseTNT '+sha(data['C8221']))
    eq('orthogonal checks',dt[-2:],['RESULT: PASS','EXIT=0 VERIFIED=True SHA256='+sha(data['C8214']).upper()])
    eq('workers',dt[1],'worker-count observed 6 expected 6')
    eq('owner reference',b'call_06b8e2de4e694804a4d0a2365cbb0ae7' in data['C7958'],True)
    eq('non-reused issue',GRANT!='a69d760d630416e230055f0699da80316cc7971faa175254565421b57af137c0',True)
    eq('prior return',b'P12_DT_INSTALL_31B01 1 2026-12-31T03:33:29+08:00 2026-12-31T03:33:34+08:00 outer=0 inner=0 verified software only' in data['C8264'] and b'actual=0 expected=0' in data['C8264'],True)
    live=json.loads(data['C7841'])
    meta=json.loads(data['C8243'])
    eq('actual sample',(meta['n'],meta['rc'],meta['stdout_sha256']),(12991,0,sha(data['C7841'])))
    eq('witness',(live['state'],live['usable_bytes'],live['quota_microcores']),('sample_only',85339758592,24000000))
    eq('baseline',json.loads(data['C7700'])['n'],12876)
    debit=json.loads(file(A/'records/P12_DT_31B01_debit.json','7be4270c3960feb5a8215b42c678636297c6c56aea73f94d35fc4bfc02bdcdda'))
    names['C9011']=(str((A/'records/P12_DT_31B01_debit.json').relative_to(T)),'7be4270c3960feb5a8215b42c678636297c6c56aea73f94d35fc4bfc02bdcdda','sha')
    pf=D.parent/'work/landing_o/step_p/port_31b_r2.py'
    file(pf,PC_PIN)
    names.update(C9012=(str(pf.relative_to(T)),PC_PIN,'exec'),C9013=(str(PCO.relative_to(T)),PC_DOC,'sha'),C9014=(str(PCA.relative_to(T)),PC_RC,'sha'))
    eq('reserved actual',debit['reserved'],json.loads(data['C7868']))
    eq('separate echo',sha(data['C7868']),'1c48f92b354c7068cd006cdc63690befe49239361be7eac6c87896b6475f8cce')
    eq('current issue',sha(data['C7828']),'f6cd3ad049858f98d66daaa5027cd7695fcd28abb410f419bb4931b83dc068f8')
    eq('current receipt',sha(data['C7829']),'a3843e1597e65fddcb7c328ec886cf35e656cea3406d6af5778b3abd2ed65bbe')
    eq('altered grant refused',sha(order+b' ')==GRANT,False)
    eq('help writes only to device',order.count(b'WRITE | 241 | /dev/null ')==1 and b'NOWRITE | 241 | /dev/null' not in order,True)
    eq('terminal cwd',Path.cwd()==T,True)
    file(D/'notice_biz31b.py','95089a096b9345bc171fb24b527c456d48f78288441ae1ded139cf444f546fe2')
    return dict(doc=order,proof=proof,order=ORDER,ack=ACK,grant=GRANT,rc=RC,pairs=names,
                data=data,plan=PLAN,pc=pc,exec_count=27,plan_row='C7600 | plan | DT31B.P1-P5',
                premises='C7012 C7013 C7790 C7870 C7171 C7172 C7296 C7297 C7828 C7829 C7839 C7840 C7868 C7958 C8264 C8219 C8222 C8221 C7841 C8243 C8213 C8214 C8254 C8255 C9011 C9013 C9014'.split()),plan

def record_commands(p,rec,user):
    log=json.loads(file(D/'records'/'commands_biz31b_r2.json',sys.argv[2]))
    log['final']=[sys.executable,'-IB','-X','utf8',*sys.argv]
    pattern=re.compile(r'(?i)(?:\b(?:rm|del|erase|rmdir|remove-item|move-item|copy-item|sudo|ssh|taskkill|kill|chmod|chown|format-volume|shutdown|reboot)\b|>\s*[^&])')
    log['matches']=[[n,m.group()] for n,c in log['commands'] for m in pattern.finditer(c)]
    log['tool scan']={q.name:[m.group() for m in pattern.finditer(q.read_text('utf8'))]
                       for q in (Path(__file__),D/'scope_biz31b_r2.py')}
    log['source']='current Codex duty covered through the named wrapper. Real commands retained in the enclosed journal'
    p.write(rec/'scope.json',p.jsonb(log),user)

def act(ctx,plan,p,base,user,support,safe):
    global stage
    rec=safe/'records'
    pairs=ctx['pairs']
    helper=D/'scope_biz31b_r2.py'
    driver=Path(__file__)
    page=module(helper,PAGE)
    book=module(T/pairs['C7954'][0],BOOK)
    stage='ISSUER'
    time_ok()
    echo=json.loads(ctx['data']['C7868'])
    eq('independent committed echo',json.loads(json.dumps(book.reservation())),echo)
    eq('assignment',book.ATTEMPT=='P12_DT_31B01' and book.AUDIT=='P12_DT_31B_AUDIT01' and book.T==T,True)
    b,terms=book.for_holder(GRANT)
    original=b.port
    a=module(T/pairs['C9012'][0],PC_PIN)
    eq('shared classes',(a.dt is original.dt and a.x is original.x and a.j is original.j and a.p is original.p),True)
    eq('supplemental authority',a.line(a.page(ctx['pc']['doc'],ctx['pc']['proof'],PC_DOC,PC_RC),'DT31B1_PC',5),
        [GRANT,b.ENTRY,PC_PIN,a.PAGE,a.ACK])
    ctx['local_port']=a
    page.layout(a)
    eq('current filenames',(a.PAGE,a.ACK),('DT_CONTROL_ACCESS_31B1_r2.md','CLAIMS_DT_CONTROL_ACCESS_31B1_r2.txt'))
    eq('reader origin',Path(b.__file__)==T/pairs['C7956'][0],True)
    eq('actual port',Path(original.__file__)==T/pairs['C7955'][0] and Path(a.__file__)==T/pairs['C9012'][0],True)
    eq('same holder',p is a.p and p.s.owner()==user,True)
    eq('linked',a.EXPECTED,('DenseTNT','control-supervise','P12_DT_31B01','P12_DT_31B_AUDIT01',2))
    eq('actual projection',a.j.wire(terms['echo']),a.j.wire(echo))
    eq('reference entry',Path(original.__file__)==a.D/'port_31b.py' and a.D/'step_q'/'dt_terms_31b.py'==T/pairs['C7957'][0],True)
    eq('actual program set',a.code()==a.pins and a.T==T and a.O==D.parent/'work',True)
    eq('signed size declaration',b.FILES==pairs['C7870'][1] and b.ENTRY==pairs['C7955'][1] and b.WRAPPER==pairs['C7189'][1],True)
    eq('code line',b.CODE_LINE in ctx['doc'].decode('utf8'),True)
    eq('allocator',terms['echo']==terms['choice'][2]['DenseTNT'] and len(terms['echo'])==9,True)
    eq('control',sha(terms['approved']),terms['control_pin'])
    eq('grant',terms['grant'],GRANT)
    eq('row',terms['echo']['cpu']==10 and terms['echo']['generation']==book.gen,True)
    resources=terms['echo']['resources']
    eq('limits',[resources[k] for k in ('tasks','threads','allocated_bytes','wall_ns','scratch','inodes','free_inodes')],
       [16,16,32<<30,86400*10**9,64<<20,64,128])
    eq('six reserved CPUs',tuple(terms['choice'][0].cpu_ids),tuple(range(10,16)))
    eq('quota in microcores',resources['cores'],6000000)
    eq('binding frame',resources['available'],58473353216)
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
    cmd,body=original.for_private_review(terms=terms)
    eq('request',cmd.isascii() and b'\r' not in cmd and cmd.count(b'\nexec ')==1,True)
    eq('ordered binding',a.j.wire(json.loads(body)),body)
    eq('command pin',json.loads(body)['request'],sha(cmd))
    eq('issuer control',json.loads(body)['control'],ctx['control'])
    eq('request activation',a.j.sha(cmd)!=a.j.PIN,True)
    eq('wrapper first help',cmd.startswith(b'nvidia-smi --help >/dev/null 2>&1 || exit $?\n'),True)
    stage='ATTACHMENT'
    with a.x.locked() as (root,u):
        eq('same domain',root==base and u==user,True)
        stage='UNUSED'
        former=support/'business31b'
        with p.held(former,user),p.held(former/'records',user):
            for k,w in (('driver.post','V6'),('inflight.post','PRESERVE')):
                prior=json.loads(a.x.read(former/'records',user,k))
                eq('prior stop '+k,prior['stage'],w)
            eq('no earlier intent',not (former/'records'/'receipt.intent').exists(),True)
            eq('original simultaneous review',all(a.x.read(former,user,n)==v for n,v in (
                ('reviewed_command.sh',cmd),('ordered_binding.json',body),('approved_control.json',terms['approved']))),True)
        stage='ATTACHMENT'
        for name,val in [('approved_control.json',terms['approved']),('ordered_binding.json',body),
                         ('reviewed_command.sh',cmd),('review_plan.txt',plan)]:
            p.write(safe/name,val,user)
        raw,executions,rows=page.compose(ctx=ctx,book=book,b=b,root=root,support=support,safe=safe,
                          cmd=cmd,body=body,driver=(driver,sys.argv[1]),me=(helper,PAGE))
        eq('roles',executions,31)
        stage='V6'
        with p.held(safe/'approved_control.json',user,False),p.held(safe/'reviewed_command.sh',user,False),\
                p.held(safe/'ordered_binding.json',user,False):
            pin,ack=page.gate(a=a,root=root,support=support,safe=safe,user=user,raw=raw,nexec=executions,naccess=rows)
            eq('command readback',(safe/'reviewed_command.sh').read_bytes()==cmd,True)
            eq('body readback',(safe/'ordered_binding.json').read_bytes()==body,True)
            eq('control readback',(safe/'approved_control.json').read_bytes()==terms['approved'],True)
        stage='BOUND'
        request_pin=sha(cmd)
        args=b.arguments(terms=terms,doc=ctx['doc'],proof=ctx['proof'],order_pin=GRANT,proof_pin=RC,
                         annex_pin=pin,ack_pin=ack,request_pin=request_pin)
        args['release']['pc']=ctx['pc']
        eq('both bounds',a.slot(args['release']),tuple(int(datetime.datetime(2026,12,31,h,m,tzinfo=WHEN).timestamp())*10**9 for h,m in ((3,31),(8,30))))
        registration=a._annex(root,user,args['release'],body)
        eq('order binding',json.loads(registration)['order'],GRANT)
        p.write(safe/'verified.json',a.j.wire(dict(pin=pin,ack=ack,request=request_pin,
                control=ctx['control'],order=GRANT,entry=b.ENTRY,rows=rows,executions=executions,
                registration=sha(registration),time=clock())),user)
        for k in ('C9012','C9013','C9014','C7954','C7956','C7955','C7870','C7846','C7957','C7864','C7865','C7868','C7828','C7829'):
            f,h,_=pairs[k]
            file(T/f,h)
        file(ORDER,GRANT)
        file(ACK,RC)
        file(driver,sys.argv[1])
        file(helper,PAGE)
        p.write(rec/'context.json',p.jsonb(dict(checks=checks,fit=fit,
            observation='not collected',admin_projection='separate permit only',approved_source='C7954')),user)
        notice('ANNEX PASS V6 OWNER_VERIFIED '+str(rows)+' '+str(executions))
    file(A/'records/P12_DT_31B01_debit.json','7be4270c3960feb5a8215b42c678636297c6c56aea73f94d35fc4bfc02bdcdda')
    stage='SUBMIT'
    time_ok()
    p.write(rec/'receipt.intent',p.jsonb(dict(at=clock(),role=a.EXPECTED,
                                       grant=GRANT,request=request_pin,entry=b.ENTRY)),user)
    notice('ENTERING ORIGINAL FOREGROUND '+clock())
    try:
        result=a.on_shift(**args)
    except a.DiagnosticStop as stopped:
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
            safe=support/'business31b_r2'
            for n in (support/'DT_CONTROL_ACCESS_31B1_r2.md',support/'CLAIMS_DT_CONTROL_ACCESS_31B1_r2.txt',safe):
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
        notice('STOP '+stage+' '+type(exc).__name__+' '+clock()+' at '+str(loc.lineno)+' in '+loc.name)
        sys.exit(1)
    notice('FOREGROUND RETURNED RECONCILIATION SEPARATE')

