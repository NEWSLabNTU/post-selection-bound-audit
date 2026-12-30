"""Authorised same-grant local record repair, no new reservation, no repeated prior gate.
Blocked old assignment is history, not a route. No external signer or alternate port.
"""
import ast,contextlib,datetime,hashlib,importlib.util,io,json,re,sys,time,traceback
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[7]
A=T/'cl_mainline_coord_resume_20261226/takeover'
ORDER=A/'DT_CONTROL_ONCE_29Q_r4.md'
ACK=A/'CLAIMS_DT_CONTROL_ONCE_29Q_r4.txt'
GRANT='81bf0e9501bbdd6714e5318fac73eb287397810269828217b165e7a444407fcf'
RC='51b220d2e473390533d9ea7aa9c6b5558a7e810eb2644f7bd758834175567cf3'
BOOK='497eeeb7a5c084ec0c5a36bb234b319dafc7933d3a116f1d4a16d859f955afd0'
PAGE='61505b39fe8c2e6676d7560705b9a1879946ad546df8ef9c0581308f1635cd76'
PLAN='d2653819985d5dab6075961e2bbc1622c67cadb01da1abca4efe215a7aa5a5b0'
WHEN=datetime.timezone(datetime.timedelta(hours=8))
stage='ORDER'
checks=[]
def sha(b):return hashlib.sha256(b).hexdigest()
EARLY="bd99dd121ea2d70014c5e6842030123824a7cb0e7aa0c42bc2b5c19a2fcab58f"
NEWPLAN="c4e6188ee2fb2856f3b9cae1c676d45a4a82150a083d0fac59c4bd5746931eab"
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
def extra(p,x,rec,safe,user,docsha):
    import subprocess
    old=safe/'records'
    stopped=json.loads(x.read(old,user,'observed_stop.post'))
    eq('first messages',stopped['message'],['STOP BOUND','STOP RECORD'])
    eq('first stop',stopped['observed'],dict(zip(['verified.json','driver.pre','v6.exit','context.json','receipt.intent',
                        'driver.post','diagnose_bound.pre','diagnose_bound.post'],[True,True,True,False,False,False,True,False],strict=True)))
    eq('old v6',x.read(old,user,'v6.exit'),b'0')
    for n in ('context.json','receipt.intent','driver.post'):
        try:(old/n).lstat()
        except FileNotFoundError:absent=True
        else:absent=False
        eq(n+' unused',absent,True)
    v=bytes(range(256))
    eq('lossless',bytes.fromhex(exact(v)['hex']),v)
    eq('difference',exact(v)==exact(v[:-1]+b'\xfe'),False)
    olddriver=D/'active_duty_q4.py'
    file(olddriver,EARLY)
    earlier=file(D/'diagnose_bound_q4.py','979a5a118eb4ba63d45860305c864444800611b97b4fac4e83b4388697079b16')
    file(D/'markers_status_q4.py','09c42cf40543a627916a54e6a8a775a3f1171cdb019bb0509e82c17aefce9139')
    files=[('C01','exec',Path(__file__),sys.argv[1]),('C02','sha',olddriver,EARLY),
        ('C03','sha',D/'continue_q.plan',NEWPLAN),('C04','sha',ORDER,GRANT),('C05','sha',ACK,RC),
        ('C06','sha',old/'observed_stop.post',sha(x.read(old,user,'observed_stop.post'))),
        ('C07','sha',safe/'verified.json',docsha)]
    pc=lambda name:'T5\\'+str(name.relative_to(T))
    fence=chr(96)*3
    text=['# Local record continuation for the same approved request [C04][C05]',
        'Tier 1 - Record integrity for the existing assignment [C03][C04].',
        'Action: run','The original scope and receipt remain in effect [C04][C05][C07].',
        'The old recorder stopped before submission and remains unchanged [C06][C02].',
        'Additional local encoding and continuation of the same grant under original authority [C01][C03][C04].',
        fence+'access']
    for tag,mode,f,h in files:
        for role in (['RUN'] if mode=='exec' else [])+['READ','CHECK']:
            text.append(role+' | pc | '+pc(f)+' # Local administrative evidence ['+tag+']')
    for d in ('driver.pre','driver.post','scope.json','context.json','receipt.intent','NOTE.md','CLAIMS_NOTE.txt',
              'v6.out','v6.err','v6.exit','diff.txt','admission.post','admission.pre'):
        for op in ['READ','WRITE']:text.append(op+' | pc | '+pc(rec/d)+' # Custody records [C01][C03]')
    text.extend([fence,fence+'claims'])
    text.extend(' | '.join([k,mode,pc(f),h]) for k,mode,f,h in files)
    raw=('\n'.join(text+[fence])+'\n').encode()
    note=rec/'NOTE.md'
    p.write(note,raw,user)
    import difflib
    patch=difflib.unified_diff(olddriver.read_text('utf8').splitlines(True),Path(__file__).read_text('utf8').splitlines(True),
                              fromfile=olddriver.name,tofile=Path(__file__).name)
    p.write(rec/'diff.txt',''.join(patch).encode(),user)
    with p.held(note,user,False):
        run=subprocess.run([sys.executable,'-B','-X','utf8',str(T/'cl958_reviewer_tools_v6/r3/gate_all.py'),
                    str(note),'--t5',str(T),'--expect-sha',sha(raw)],stdin=subprocess.DEVNULL,capture_output=True)
        for suffix,content in [('out',run.stdout),('err',run.stderr),('exit',str(run.returncode).encode('ascii'))]:
            p.write(rec/('v6.'+suffix),content,user)
        eq('local supplement',run.returncode,0)
        with x.inherited(rec/'CLAIMS_NOTE.txt',user,False):
            lines=(rec/'CLAIMS_NOTE.txt').read_text('utf-8-sig').splitlines()
        eq('supplement hash',lines[1],'draft sha256 after fill: '+sha(raw))
        eq('supplement pass',lines[-1],'RESULT: PASS')
        eq('retained',sha(note.read_bytes()),sha(raw))
def file(path,h):
    eq('absolute '+path.name,path==path.resolve(),True)
    b=path.read_bytes()
    eq('source '+path.name,sha(b),h)
    return b
def clock():return datetime.datetime.now(WHEN).isoformat()
def time_ok():
    t=clock()
    checks.append(dict(at=t))
    eq('window','2026-12-29T22:37:00'<=t<'2026-12-29T23:25:00',True)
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
    eq('prefix',len(sys.argv),2)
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
    eq('premises',len(names),70)
    eq('executors',sum(mode=='exec' for f,h,mode in names.values()),26)
    eq('coordinator issuer',names['C7541'][1],BOOK)
    eq('exact issuer',(T/names['C7541'][0])==A/'records/dt_book_29q_r2.py',True)
    plan=file(D/'duty_29q4.plan',PLAN)
    file(D/'annex_control_q4.py',PAGE)
    file(D/'continue_q.plan',NEWPLAN)
    data={key:file(T/f,h) for key,(f,h,mode) in names.items()}
    for first,second in [('C7186','C7187'),('C7296','C7297'),('C7098','C7099'),('C7228','C7229'),
                         ('C7286','C7287'),('C7171','C7172'),('C7096','C7097'),('C7531','C7532')]:
        rows=data[second].decode('utf-8-sig').splitlines()
        eq('pair '+second,rows[1],'draft sha256 after fill: '+names[first][1])
        eq('source '+first,rows[-1],'RESULT: PASS')
    # Coordinator explicitly designates the 118 document and its first refusal
    # as existing provenance only. Neither approves the current request.
    checks.append(dict(source='C7292 C7293 C7529',use='historical evidence; no approval'))
    eq('original budget source',data['C7552'].count(b'corrected 63/29'),2)
    eq('original projection',b'exact_echo True' in data['C7552'],True)
    return dict(doc=order,proof=proof,order=ORDER,ack=ACK,grant=GRANT,rc=RC,pairs=names,
                data=data,plan=PLAN),plan

def record_commands(p,rec,user):
    log=json.loads(sys.stdin.buffer.read().decode('utf-8-sig'))
    log['final']=[sys.executable,'-IB','-X','utf8',*sys.argv]
    pattern=re.compile(r'(?i)(?:\b(?:rm|del|erase|rmdir|remove-item|move-item|copy-item|sudo|ssh|taskkill|kill|chmod|chown|format-volume|shutdown|reboot)\b|>\s*[^&])')
    log['matches']=[[n,m.group()] for n,c in log['commands'] for m in pattern.finditer(c)]
    log['tool scan']={q.name:[m.group() for m in pattern.finditer(q.read_text('utf8'))]
                       for q in (Path(__file__),D/'annex_control_q4.py')}
    p.write(rec/'scope.json',p.jsonb(log),user)

def act(ctx,plan,p,base,user,support,safe):
    global stage
    rec=safe/'records'/'resume'
    pairs=ctx['pairs']
    helper=D/'annex_control_q4.py'
    driver=Path(__file__)
    page=module(helper,PAGE)
    book=module(T/pairs['C7541'][0],BOOK)
    stage='UNAFFECTED'
    file(D.parents[2]/'custody_o.py',pairs['C7517'][1])
    import custody_o as x
    eq('custody local',Path(x.__file__)==D.parents[2]/'custody_o.py',True)
    with x.locked() as (root,u):
        eq('real holder',root==base and u==user,True)
        for name in ('issued2.json','registration2.json','CONTROL_AND_RUN.sh','wait2.json','retained2.json',
                     'unresolved2.json','outer2.out','outer2.err','ssh_log/'+x.j.serial(2)):
            try:(root/name).lstat()
            except FileNotFoundError:missing=True
            else:missing=False
            eq('unused '+name,missing,True)
        vraw=x.read(safe,user,'verified.json')
        verified=json.loads(vraw)
        eq('valid first registration',x.j.wire(verified),vraw)
        stage='LOCAL_RECORD'
        extra(p,x,rec,safe,user,sha(vraw))
    stage='ISSUER'
    time_ok()
    b,terms=book.for_holder(GRANT)
    a=b.port
    eq('reader origin',Path(b.__file__)==T/pairs['C7219'][0],True)
    eq('actual port',Path(a.__file__)==T/pairs['C7222'][0],True)
    eq('same holder',p is a.p and p.s.owner()==user,True)
    eq('linked',a.EXPECTED,('DenseTNT','control-supervise','P12_DT_29P01','P12_DT_29O_AUDIT01',2))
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
    stage='COMPARE_REVIEWED_BYTES'
    cmd,body=a.for_private_review(terms=terms)
    eq('request',cmd.isascii() and b'\r' not in cmd and cmd.count(b'\nexec ')==1,True)
    eq('ordered binding',a.j.wire(json.loads(body)),body)
    eq('command pin',json.loads(body)['request'],sha(cmd))
    eq('issuer control',json.loads(body)['control'],ctx['control'])
    eq('request activation',a.j.sha(cmd)!=a.j.PIN,True)
    stage='ATTACHMENT'
    with a.x.locked() as (root,u):
        eq('same domain',root==base and u==user,True)
        eq('verified unchanged',a.x.read(safe,user,'verified.json'),vraw)
        for name,val in [('approved_control.json',terms['approved']),('ordered_binding.json',body),
                         ('reviewed_command.sh',cmd),('review_plan.txt',plan)]:
            eq('byte exact '+name,a.x.read(safe,user,name),val)
        pin,ack=verified['pin'],verified['ack']
        eq('original rows',verified['executions'],30)
        eq('original v6 roles',verified['rows']>0,True)
        eq('original order',verified['order'],GRANT)
        eq('original control',verified['control'],ctx['control'])
        eq('original request',verified['request'],sha(cmd))
        eq('original port',verified['entry'],b.ENTRY)
        stage='BOUND'
        request_pin=sha(cmd)
        args=b.arguments(terms=terms,doc=ctx['doc'],proof=ctx['proof'],order_pin=GRANT,proof_pin=RC,
                         annex_pin=pin,ack_pin=ack,request_pin=request_pin)
        registration=a._annex(root,user,args['release'],body)
        eq('order binding',json.loads(registration)['order'],GRANT)
        eq('same registration',sha(registration),verified['registration'])
        for k in ('C7541','C7219','C7222','C7223','C7279','C7282','C7095','C7224'):
            f,h,_=pairs[k]
            file(T/f,h)
        file(ORDER,GRANT)
        file(ACK,RC)
        file(driver,sys.argv[1])
        file(helper,PAGE)
        p.write(rec/'context.json',p.jsonb(dict(checks=checks,fit=fit,
            observation='not collected',admin_projection='separate permit only',approved_source='C7541')),user)
        notice('ANNEX PASS V6 OWNER_VERIFIED')
    stage='SUBMIT'
    time_ok()
    p.write(rec/'receipt.intent',p.jsonb(dict(at=clock(),role=a.EXPECTED,
                                       grant=GRANT,request=request_pin,entry=b.ENTRY)),user)
    notice('ENTERING ORIGINAL FOREGROUND')
    result=a.on_shift(**args)
    stage='RETURN'
    eq('foreground returned',result,(a.EXPECTED,'PRIVATE_RECONCILIATION_REQUIRED'))
    eq('driver after',sha(driver.read_bytes()),sys.argv[1])
    eq('annex program after',sha(helper.read_bytes()),PAGE)
    stage='RETURNED'

def run(out,err):
    global stage
    ctx,plan=papers()
    stage='PROTECTION'
    sys.path.insert(0,str(D.parents[2]))
    import private_o as p
    eq('owner origin',Path(p.__file__)==T/ctx['pairs']['C7518'][0],True)
    user=p.s.owner()
    with p.chain(user) as (base,seq):
        support=base.with_name(base.name+'_support')
        with p.held(support,user):
            safe=support/'control_r4'
            with p.held(safe,user),p.held(safe/'records',user):
                rec=safe/'records'/'resume'
                p.folder(rec,user)
                with p.held(rec,user):
                    p.write(rec/'driver.pre',p.jsonb(dict(at=clock(),checks=checks,
                            authority=GRANT,plan=plan.decode(),supplement=(D/'continue_q.plan').read_text('utf8'),pre=sha(Path(__file__).read_bytes()))),user)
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
    except BaseException:
        notice('STOP '+stage)
        sys.exit(1)
    notice('FOREGROUND RETURNED RECONCILIATION SEPARATE')
