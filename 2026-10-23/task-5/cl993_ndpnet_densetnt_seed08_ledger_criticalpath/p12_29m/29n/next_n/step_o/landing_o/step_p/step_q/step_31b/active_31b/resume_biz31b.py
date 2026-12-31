"""Administrative continuation. The two reviewed local modules and the authorized port remain unchanged."""
from pathlib import Path
import sys,contextlib,hashlib,datetime,json,traceback,io,os
D=Path(__file__).resolve().parent
T=D.parents[9]
DRIVER=D/'operate_biz31b.py'
def sha(b):return hashlib.sha256(b).hexdigest()
if (len(sys.argv)!=3 or sys.argv[1]!='bcb09728133d9aea75f664e88a76d4ebd095dad9ea6cf14a41c5595c28751fd5' or sha(DRIVER.read_bytes())!=sys.argv[1]
    or sys.argv[2]!='5104575ade06884a85830735943b74e8446964233ce544653723575879e96d65' or sys.platform!='win32'
    or sha((D/'CONTINUATION_31B.txt').read_bytes())!='e929ff6d1ed6ea757926de1211852c71a7073b7eeedf45524b2fc0ed717ab1e3'):
    raise SystemExit('local continuity')
sys.path.insert(0,str(D))
import operate_biz31b as op
from operate_biz31b import eq,file,clock,time_ok,notice,module,GRANT,RC,ORDER,ACK,PAGE,BOOK,A,checks
eq('actual operator',Path(op.__file__)==DRIVER,True)
stage='ORDERS'
def absent(path):
    try:os.lstat(path)
    except FileNotFoundError:return True
    return False
def safe_revision(a,p,root,u,support,safe,raw):
    global stage
    rec=safe/'records'
    stage='PRIOR_EVIDENCE'
    eq('no second request',all(absent(root/n) for n in ('issued2.json','registration2.json','unresolved2.json',
           'CONTROL_AND_RUN.sh','wait2.json','retained2.json','outer2.out','outer2.err')),True)
    eq('no second use',absent(root/'ssh_log'/a.j.serial(2)) and
          all(absent(rec/n) for n in ('receipt.intent','admission.post','context.json','active.json','inflight.post'))
          and absent(safe/'verified.json'),True)
    eq('prior only',len(a.x.history(root/'ssh_log',u,1)[0]),1)
    prev=json.loads(a.x.read(rec,u,'driver.post'))
    eq('former state',prev['stage'],'V6')
    eq('former driver',prev['after'],sys.argv[1])
    eq('first rejection',a.x.read(rec,u,'v6.exit'),b'1')
    eq('access return',b'SUMMARY entries=508 refusals=0' in a.x.read(rec,u,'v6.out'),True)
    candidates=[(support/a.PAGE,p.held),(support/a.ACK,a.x.inherited)]
    candidates.extend((rec/('v6.'+suffix),p.held) for suffix in ('out','err','exit'))
    saved=[]
    for src,guard in candidates:
        dst=src.with_name(src.name+'.first_reject')
        eq('same directory',src.parent in (rec,support) and dst.parent==src.parent and
              src.is_absolute() and src.resolve(strict=True)==src and dst.resolve()==dst and absent(dst),True)
        with guard(src,u,False) as identity:
            original=src.read_bytes()
        saved.append((src,dst,guard,identity,original))
    eq('original scope unchanged',saved[0][-1]==raw,True)
    ack=saved[1][-1].decode('utf-8-sig').splitlines()
    eq('original refusal',ack[-1].startswith('RESULT: REFUSE'),True)
    eq('original exec count',sum(' exec ' in row and row.endswith('MATCH') for row in ack),30)
    lines=raw.splitlines(keepends=True)
    eq('first line',lines[8].startswith(b'Only the metered process may set up the six direct numerical workers before input.'),True)
    eq('process line',lines[512].endswith(b'Current process and verified direct team only [C06][C7856].\n') or lines[512].endswith(b'Current process and verified direct team only [C06][C7856]\n'),True)
    lines[8]=lines[8].replace(b'before input.',b'before input [C7600].',1)
    lines[512]=lines[512].replace(b'only [C06][C7856]',b'only [C7600][C06][C7856]',1)
    new=b''.join(lines)
    eq('only changed rows',[i for i,(before,after) in enumerate(zip(raw.splitlines(True),lines,strict=True),1) if before!=after],[9,513])
    eq('citation only',len(new)==len(raw)+15 and new.replace(b'before input [C7600].',b'before input.',1).replace(
        b'direct team only [C7600][C06][C7856]',b'direct team only [C06][C7856]',1)==raw,True)
    time_ok()
    stage='PRESERVE'
    for src,dst,guard,identity,original in saved:
        with guard(src,u,False) as again:
            eq('prior intact',identity==again and src.read_bytes()==original,True)
        # On Windows os.rename rejects an existing destination. No cross-directory or replacement fallback.
        os.rename(src,dst)
        with guard(dst,u,False) as current:
            eq('preserved',identity==current and absent(src) and dst.read_bytes()==original,True)
            checks.append(dict(retained=dst.name,sha=sha(original),at=clock()))
    return new
def act(ctx,plan,p,base,user,support,safe):
    global stage
    rec=safe/'records'
    pairs=ctx['pairs']
    helper=D/'scope_biz31b.py'
    driver=DRIVER
    page=module(helper,PAGE)
    book=module(T/pairs['C7954'][0],BOOK)
    stage='ISSUER'
    time_ok()
    echo=json.loads(ctx['data']['C7868'])
    eq('independent committed echo',json.loads(json.dumps(book.reservation())),echo)
    eq('assignment',book.ATTEMPT=='P12_DT_31B01' and book.AUDIT=='P12_DT_31B_AUDIT01' and book.T==T,True)
    b,terms=book.for_holder(GRANT)
    a=b.port
    page.layout(a)
    eq('current filenames',(a.PAGE,a.ACK),('DT_CONTROL_ACCESS_31B1.md','CLAIMS_DT_CONTROL_ACCESS_31B1.txt'))
    eq('reader origin',Path(b.__file__)==T/pairs['C7956'][0],True)
    eq('actual port',Path(a.__file__)==T/pairs['C7955'][0],True)
    eq('same holder',p is a.p and p.s.owner()==user,True)
    eq('linked',a.EXPECTED,('DenseTNT','control-supervise','P12_DT_31B01','P12_DT_31B_AUDIT01',2))
    eq('actual projection',a.j.wire(terms['echo']),a.j.wire(echo))
    eq('reference entry',Path(a.__file__)==a.D/'port_31b.py' and a.D/'step_q'/'dt_terms_31b.py'==T/pairs['C7957'][0],True)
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
                          cmd=cmd,body=body,driver=(driver,sys.argv[1]),me=(helper,PAGE))
        eq('roles',executions,30)
        eq('rows',rows,508)
        raw=safe_revision(a,p,root,u,support,safe,raw)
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
    file(A/'records/P12_DT_31B01_debit.json','7be4270c3960feb5a8215b42c678636297c6c56aea73f94d35fc4bfc02bdcdda')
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
    ctx,plan=op.papers()
    stage='PROTECTION'
    sys.path.insert(0,str(D.parent/'work'))
    import private_o as p
    eq('owner origin',Path(p.__file__)==T/ctx['pairs']['C7865'][0],True)
    user=p.s.owner()
    with p.chain(user) as (base,seq):
        support=base.with_name(base.name+'_support')
        with p.held(support,user):
            safe=support/'business31b'
            with p.held(safe,user):
                rec=safe/'records'
                with p.held(rec,user):
                    try:
                        stage='EXISTING'
                        file(D/'records'/'commands_biz31b.json',sys.argv[2])
                        act(ctx,plan,p,base,user,support,safe)
                    except BaseException:
                        traceback.print_exc(file=err)
                        raise
                    finally:
                        p.write(rec/'inflight.post',p.jsonb(dict(at=clock(),stage=stage,checks=checks,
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

