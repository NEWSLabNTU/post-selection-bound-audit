"""Single original DenseTNT registered duty. Current administrator handover only.
Blocked old assignment is history, not a route. No external signer or alternate port.
"""
import ast,contextlib,datetime,hashlib,importlib.util,io,json,re,sys,time,traceback
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[9]
A=T/'cl_mainline_coord_resume_20261226/takeover'
ORDER=A/'DT_BUSINESS_29Q05_r2.md'
ACK=A/'CLAIMS_DT_BUSINESS_29Q05_r2.txt'
GRANT='8330c8c471c491f534a82668ddd8be5f09d29cb1df6f0707738d2902973dcd84'
RC='11b44f15a8c2d54076a27e3ba9a55c198107f981627350367be6e225a53872a6'
BOOK='24d17f3e2024e1573f0744f1abea7fbd53fbb1526dfa3c049363b31fd127a15f'
PAGE='6f20ee0c7067c102d13c75d4ed2a4f470c1292bfce81f0441afb61956bd07118'
PLAN='61d3bab9cb35cb2ff1708eae56cb3004db209c106d436d87b87009a1d19b2e70'
WHEN=datetime.timezone(datetime.timedelta(hours=8))
stage='ORDER'
checks=[]
FIRST='f6f7f6890176f244feac01eb2d7ed7ca159cdd05b9b90d5f6a5169683f885b3f'
RENAME='836ce845526d244771256f93339856b866c3fd044954ff79cfc672bd41612ce3'
FIXPLAN='c45fc92343351d1793a8925d3610af2681304310ff0638f185203c2371e16e89'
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
    eq('window','2026-12-29T23:34:00'<=t<'2026-12-30T00:30:00',True)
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
    file(D/'operate_biz5.py',FIRST)
    file(D/'PLAN_CITE_BIZ5.txt',FIXPLAN)
    file(D/'save_refusal_q5.ps1',RENAME)
    eq('runtime',Path(sys.executable)==A/'p12_dt_runtime_29n/py312/Scripts/python.exe',True)
    eq('modes',bool(sys.platform=='win32' and sys.version_info[:2]==(3,12) and sys.flags.isolated and
          __debug__ and sys.dont_write_bytecode and sys.flags.utf8_mode),True)
    names={}
    for line in order.decode('utf-8-sig').split(chr(96)*3+'claims\n')[1].splitlines():
        if ' | sha | ' not in line and ' | exec | ' not in line:continue
        key,kind,path,digest=line.split(' | ')
        eq('literal '+key,path.startswith('T5\\') and key not in names,True)
        names[key]=(path[3:],digest,kind)
    eq('premises',len(names),61)
    eq('executors',sum(mode=='exec' for f,h,mode in names.values()),26)
    eq('coordinator issuer',names['C7842'][1],BOOK)
    eq('exact issuer',(T/names['C7842'][0])==A/'records/dt_book_29q5.py',True)
    plan=file(D/'PLAN_BIZ5.txt',PLAN)
    file(D/'scope_biz5.py',PAGE)
    data={key:file(T/f,h) for key,(f,h,mode) in names.items()}
    for first,second in [('C7186','C7187'),('C7296','C7297'),('C7691','C7692'),('C7795','C7796'),
                         ('C7286','C7287'),('C7171','C7172'),('C7761','C7762'),('C7828','C7829'),('C7839','C7840')]:
        rows=data[second].decode('utf-8-sig').splitlines()
        eq('pair '+second,rows[1],'draft sha256 after fill: '+names[first][1])
        eq('source '+first,rows[-1],'RESULT: PASS')
    checks.append(dict(source='C7871',use='historical evidence only, retained'))
    eq('current issue',sha(data['C7828']),'5e419838a37668c4c83f02094a42d8732f251cf4b2dd6003e5b97f56e592f282')
    eq('current receipt',sha(data['C7829']),'5ceafe265ac51a0a0278c618c43d17d243b74fc89f39f5546868c68231154e2a')
    eq('altered grant refused',sha(order+b' ')==GRANT,False)
    eq('help writes only to device',order.count(b'WRITE | 241 | /dev/null ')==1 and b'NOWRITE | 241 | /dev/null' not in order,True)
    eq('terminal cwd',Path.cwd()==T,True)
    file(D/'notice_biz5.py','5e95925a391ce1941a8597b7e2ad382a608bf40ec4d7fb7a7edf6537e0f2f563')
    return dict(doc=order,proof=proof,order=ORDER,ack=ACK,grant=GRANT,rc=RC,pairs=names,
                data=data,plan=PLAN),plan

def record_commands(p,rec,user):
    log=json.loads(file(D/'records'/'commands_biz5.json','9e643d924d7f69401eb577c92f1d1be214d310ad4d7c195d36449457aabae5e6'))
    log['native']=['pwsh.exe','-NoLogo','-NoProfile','-NonInteractive','-File','save_refusal_q5.ps1']
    log['final']=[sys.executable,'-IB','-X','utf8',*sys.argv]
    pattern=re.compile(r'(?i)(?:\b(?:rm|del|erase|rmdir|rename-item|remove-item|move-item|copy-item|sudo|ssh|taskkill|kill|chmod|chown|format-volume|shutdown|reboot)\b|>\s*[^&])')
    log['matches']=[[n,m.group()] for n,c in log['commands'] for m in pattern.finditer(c)]
    log['tool scan']={q.name:[m.group() for m in pattern.finditer(q.read_text('utf8'))]
                       for q in (Path(__file__),D/'scope_biz5.py',D/'save_refusal_q5.ps1')}
    log['source']='current Codex duty covered through the named wrapper. Real commands retained in the enclosed journal'
    p.write(rec/'scope.json',p.jsonb(log),user)


def keep_and_cite(a,p,user,root,support,safe,fixdir,raw):
    global stage
    import subprocess,os,difflib
    rec=fixdir/'records'
    x=a.x
    stage='VERIFY_REFUSED'
    with p.held(safe/'records',user):
        d=json.loads(x.read(safe/'records',user,'driver.post'))
        eq('previous stage',d['stage'],'V6')
        eq('previous runner',d['after'],FIRST)
        eq('v6 first outcome',x.read(safe/'records',user,'v6.exit'),b'1')
        eq('first stderr',x.read(safe/'records',user,'v6.err'),b'')
        before=x.read(safe/'records',user,'v6.out').decode('utf-8-sig').splitlines()
        eq('original access count','SUMMARY entries=464 refusals=0' in before,True)
    def gone(q):
        try:q.lstat()
        except FileNotFoundError:return True
        return False
    eq('no issuance or pending',all(gone(root/n) for n in ('issued2.json','registration2.json','CONTROL_AND_RUN.sh',
        'wait2.json','unresolved2.json','retained2.json','outer2.err','outer2.out','ssh_log/'+a.j.serial(2))),True)
    eq('unused before submission',gone(safe/'records'/'receipt.intent') and gone(safe/'verified.json'),True)
    eq('record domain',support.resolve(strict=True)==support==root.with_name(root.name+'_support')
            and root.parent==D.parent/'work' and root==p.private_root(user),True)
    before_names=(a.PAGE,a.ACK)
    after_names=('REJECT_P10_Q5.md','CLAIMS_REJECT_P10_Q5.txt')
    eq('old file names',before_names,('DT_CONTROL_ACCESS_Q5.md','CLAIMS_DT_CONTROL_ACCESS_Q5.txt'))
    eq('unused refusal filenames',all(gone(support/f) for f in after_names),True)
    def identity(pair):
        with p.held(support/pair[0],user,False) as h1,x.inherited(support/pair[1],user,False) as h2:
            return [h1,h2],[(support/n).read_bytes() for n in pair]
    orig,files=identity(before_names)
    eq('old page matched',files[0]==raw,True)
    proof=files[1].decode('utf-8-sig').splitlines()
    eq('approved first page identity',proof[1],'draft sha256 after fill: '+sha(raw))
    eq('receipt status',proof[-1],'RESULT: REFUSE')
    eq('receipt output',all(row in before for row in proof[-14:]),True)
    eq('number of flags',proof[-14],'flags: 12')
    flags=proof[-13:-1]
    which=[17,272,278,*range(280,288),462]
    eq('cause',all('P10' in ln and re.search(r'\bline '+str(n)+r'\b',ln) for n,ln in zip(which,flags,strict=True)),True)
    eq('native helper',sha((D/'save_refusal_q5.ps1').read_bytes()),RENAME)
    shell=Path(sys.argv[2])
    eq('native engine',shell.is_absolute() and shell.name.lower()=='pwsh.exe' and shell.is_file(),True)
    pins=[sha(v) for v in files]
    plan=b'C7600 | plan | DTQ5.P1-P5'
    eq('actual plan reference',plan in ORDER.read_bytes().splitlines(),True)
    old=raw.splitlines(keepends=True)
    lines=old.copy()
    for n in which:
        row=lines[n-1]
        eq('literal '+str(n),b'only' in row.lower() and row.count(b'[C')==1 and row.endswith(b'\n'),True)
        lines[n-1]=row.replace(b'[C',b'[C7600][C',1)
    eq('last claim fence',lines[-1],b'\x60\x60\x60\n')
    lines.insert(-1,plan+b'\n')
    candidate=b''.join(lines)
    eq('reversible',candidate.replace(b'[C7600]',b'').replace(plan+b'\n',b'')==raw,True)
    delta=b''.join(difflib.diff_bytes(difflib.unified_diff,old,lines,fromfile=b'first',tofile=b'cited'))
    p.write(rec/'cite.diff',delta,user)
    p.write(rec/'source.before',p.jsonb(dict(at=clock(),names=before_names,identity=orig,hashes=pins,
        delta=sha(delta),remaining=sha(candidate),native=RENAME)),user)
    stage='PRESERVE'
    with p.held(D/'save_refusal_q5.ps1',None,False):
        eq('script held',sha((D/'save_refusal_q5.ps1').read_bytes()),RENAME)
        ps=subprocess.run([str(shell),'-NoLogo','-NoProfile','-NonInteractive','-File',str(D/'save_refusal_q5.ps1')],
              input=p.jsonb(dict(dir=str(support),owner=user,pins=pins)),capture_output=True,shell=False,check=False)
    p.write(rec/'native.out',ps.stdout,user)
    p.write(rec/'native.err',ps.stderr,user)
    eq('native status',ps.returncode,0)
    eq('native errors',ps.stderr,b'')
    logged=[json.loads(row) for row in ps.stdout.splitlines()]
    eq('native moves',len(logged),2)
    eq('same ACL',all(z['ordinal']==i and z['before']==z['after'] and z['before']['sha']==pins[i]
          for i,z in enumerate(logged)),True)
    eq('former locations vacant',all(gone(support/n) for n in before_names),True)
    orig2,files2=identity(after_names)
    eq('volume identity',orig2,orig)
    eq('unchanged bytes',files2==files,True)
    eq('preserved hashes',[sha(v) for v in files2],pins)
    p.write(rec/'source.after',p.jsonb(dict(at=clock(),names=after_names,identity=orig2,hashes=pins,acl=True)),user)
    return candidate

def act(ctx,plan,p,base,user,support,safe,fixdir):
    global stage
    rec=fixdir/'records'
    pairs=ctx['pairs']
    helper=D/'scope_biz5.py'
    driver=Path(__file__)
    page=module(helper,PAGE)
    book=module(T/pairs['C7842'][0],BOOK)
    stage='ISSUER'
    time_ok()
    echo=json.loads(ctx['data']['C7868'])
    eq('independent committed echo',json.loads(json.dumps(book.reservation())),echo)
    eq('assignment',book.ATTEMPT=='P12_DT_29Q05' and book.AUDIT=='P12_DT_29Q_AUDIT05' and book.T==T,True)
    b,terms=book.for_holder(GRANT)
    a=b.port
    eq('reader origin',Path(b.__file__)==T/pairs['C7844'][0],True)
    eq('actual port',Path(a.__file__)==T/pairs['C7845'][0],True)
    eq('same holder',p is a.p and p.s.owner()==user,True)
    eq('linked',a.EXPECTED,('DenseTNT','control-supervise','P12_DT_29Q05','P12_DT_29Q_AUDIT05',2))
    eq('actual projection',a.j.wire(terms['echo']),a.j.wire(echo))
    eq('actual program set',a.code()==a.pins and a.T==T and a.O==D.parent/'work',True)
    eq('signed size declaration',b.FILES==pairs['C7870'][1] and b.ENTRY==pairs['C7845'][1] and b.WRAPPER==pairs['C7189'][1],True)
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
            eq('retained '+name,a.x.read(safe,user,name)==val,True)
        raw,executions,rows=page.compose(ctx=ctx,book=book,b=b,root=root,support=support,safe=safe,
                          cmd=cmd,body=body,driver=(D/'operate_biz5.py',FIRST),me=(helper,PAGE))
        eq('roles',executions,30)
        eq('unchanged access',rows,464)
        raw=keep_and_cite(a,p,user,root,support,safe,fixdir,raw)
        stage='V6_SECOND'
        with p.held(safe/'approved_control.json',user,False),p.held(safe/'reviewed_command.sh',user,False),\
                p.held(safe/'ordered_binding.json',user,False):
            pin,ack=page.gate(b=b,root=root,support=support,safe=fixdir,user=user,raw=raw,nexec=executions,naccess=rows)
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
        for k in ('C7842','C7844','C7845','C7870','C7846','C7848','C7864','C7865','C7868','C7828','C7829'):
            f,h,_=pairs[k]
            file(T/f,h)
        file(ORDER,GRANT)
        file(ACK,RC)
        file(driver,sys.argv[1])
        file(helper,PAGE)
        file(D/'operate_biz5.py',FIRST)
        file(D/'save_refusal_q5.ps1',RENAME)
        p.write(rec/'context.json',p.jsonb(dict(checks=checks,fit=fit,
            observation='not collected',admin_projection='separate permit only',approved_source='C7842')),user)
        notice('ANNEX PASS V6 OWNER_VERIFIED')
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
            safe=support/'d2'
            fixdir=support/'c2'
            p.folder(fixdir,user)
            with p.held(safe,user),p.held(fixdir,user):
                rec=fixdir/'records'
                p.folder(rec,user)
                with p.held(rec,user):
                    p.write(rec/'driver.pre',p.jsonb(dict(at=clock(),checks=checks,
                            authority=GRANT,plan=plan.decode(),pre=sha(Path(__file__).read_bytes()))),user)
                    try:
                        stage='COMMANDS'
                        record_commands(p,rec,user)
                        act(ctx,plan,p,base,user,support,safe,fixdir)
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
        notice('STOP '+stage+' '+type(exc).__name__+' '+clock()+' at '+str(loc.lineno)+' last '+str(len(checks)))
        sys.exit(1)
    notice('FOREGROUND RETURNED RECONCILIATION SEPARATE')
