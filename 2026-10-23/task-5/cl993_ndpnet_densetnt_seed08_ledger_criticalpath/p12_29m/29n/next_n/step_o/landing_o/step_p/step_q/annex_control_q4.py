"""Original holder. Construct and have v6 independently review the private annex.
No service or issuance. All resulting bytes are confined to protected owner storage.
"""
import ast, hashlib, json, os, re, subprocess, sys
from pathlib import Path, PurePosixPath
T=Path(__file__).resolve().parent.parents[7]
def sha(b):return hashlib.sha256(b).hexdigest()
def pc(path):return 'T5\\'+str(path.relative_to(T))
def require(b,f):
    if not b:raise ValueError(f)
def roles(mapping):
    # Only constant declarations of the installed anchor. PurePosixPath never opens them.
    source,mass,h=mapping['anchor_n.py']
    blob=(T/source).read_bytes()
    require(len(blob)==mass and sha(blob)==h,'anchor')
    nodes=[z for z in ast.parse(blob).body if z.lineno in (8,14,15,25,26,27,28,45,47,49)]
    require([z.lineno for z in nodes]==[8,14,15,25,26,27,28,45,47,49],'layout')
    module=ast.Module(nodes,type_ignores=[])
    require(all(isinstance(c.func,ast.Name) and c.func.id=='Path' for c in ast.walk(module)
                if isinstance(c,ast.Call)),'declaration')
    ns=dict(Path=PurePosixPath,__builtins__={})
    exec(compile(module,'<registered constant expressions>','exec'),ns)
    expected=['native','cache','features']+[n+'.'+k for n in ('20261006','20261007','20261008')
                                            for k in ('manifest','index','stream')]
    require(list(ns['FIXED'])==expected,'roles')
    loc={'close':ns['CLOSE'],**ns['FIXED']}
    require(len(set(loc.values()))==13 and all(y.is_absolute() and '..' not in y.parts for y in loc.values()),'origin')
    return loc,(T/source,h)
def compose(*,ctx,book,b,root,support,safe,cmd,body,driver,me):
    a=b.port
    j=a.j
    table=ctx['data']['C7506']
    rows=[(k,int(n),h) for k,n,h in [v.split('\t') for v in table.decode('ascii').splitlines()]]
    require(len(rows)==len(set(k for k,_,_ in rows))==56,'manifest')
    loc,anchor=roles({Path(k).name:(k,n,h) for k,n,h in rows})
    fixed={k:(T/f,h) for k,(f,h,mode) in ctx['pairs'].items() if mode=='exec'}
    require(len(fixed)==26 and fixed['C7222']==(a.D/'port_p.py',b.ENTRY),'executors')
    fixed.update({'C01':(root/'ssh_log.py',j.BASE),'C02':(safe/'reviewed_command.sh',sha(cmd)),
                  'C03':driver,'C04':me})
    checks={'C05':(safe/'ordered_binding.json',sha(body)),'C06':(ctx['order'],ctx['grant']),
            'C07':(ctx['ack'],ctx['rc']),'C08':anchor,'C09':(safe/'approved_control.json',ctx['control']),
            'C10':(safe/'review_plan.txt',ctx['plan'])}
    for k in ['C7012','C7013','C7506','C7223','C7171','C7172','C7296','C7297','C7228','C7229']:
        name,h,_=ctx['pairs'][k]
        checks[k]=(T/name,h)
    quote=chr(96)*3
    text=['# DenseTNT P12 holder scope for the single duty assignment [C06][C07]',
          'Tier 1 - Current control and foreground parent in the original protected account [C06][C7222].',
          'Action: run',
          'P12_DT_29P01 control-supervise P12_DT_29O_AUDIT01 sequence 2 [C06][C7222][C01].',
          'DT29P_BIND '+sha(body)+' '+sha(cmd)+' [C05][C02]',
          'DT29P_TARGET '+pc(root/'CONTROL_AND_RUN.sh')+' [C02][C7222]',
          'Original wrapper bound to the isolated instance and retained input [C01][C02][C06][C7517].',
          'Foreground timeout 172800 seconds, numerical single thread and CPU placement from the independent projection [C06][C7541][C7222].',
          'The first receipt is checked as history [C7171][C7172][C7222].',
          'The approved raw inputs are the fixed administrative closure and twelve unlabelled roles under the registered reader [C06][C08][C7280].',
          'No change of permissions, label read, extra role, early observation, release, retry or recovery is authorized [C06][C07].',
          'The original custodian retains both streams, registration, typed exit, readback and complete journal [C01][C7222][C7517].',
          'SUPERSEDED-OK ssh_log.py Exact approved separate instance. The shared baseline is a software reference [C01][C06][C7296].',
          'SUPERSEDED-OK basis_pc.txt Historical evidence role and adjacent status handled under the operative duty order [C06].',
          'SUPERSEDED-OK dt_book_29q.py Retained comparison for the rejected predecessor. The current issuer is dt_book_29q_r2.py [C06][C7541].',
          quote+'access']
    seen=set()
    def add(act,host,path,comment):
        key=act,host,str(path)
        if key in seen:return
        require(not any(t in key[2] for t in ('\n','\r','|','#')),'role format')
        text.append(' | '.join(key)+' # '+comment)
        seen.add(key)
    # Retain the signed command's exact access rows. Scope of coordinator records
    # remains read only here: the holder writes exclusively inside its private domain.
    page=ctx['doc'].decode('utf-8-sig')
    for row in page.split(quote+'access\n',1)[1].split(quote,1)[0].splitlines():
        if not row.strip():continue
        act,where,name=[s.strip() for s in row.split('#',1)[0].split('|')]
        if where=='pc' and act=='WRITE':continue
        add(act,where,name,'Operative order and its fixed literal audit [C06]')
    for label,(path,identity) in {**fixed,**checks}.items():
        require(path.resolve()==path and sha(path.read_bytes())==identity,'bound '+label)
        tag='['+label+']'
        if label in fixed:
            add('RUN','241' if label in {'C02','C7280','C7512','C7513'} else 'pc',pc(path),tag)
        for act in ('READ','CHECK'):add(act,'pc',pc(path),tag)
    for f,h,kind in ctx['pairs'].values():
        add('READ','pc',pc(T/f),'Named administrative source or frozen program [C06]')
    for f,h in book.P.values():
        add('READ','pc',pc(T/f),'Bound dispatch input [C7541]')
    for path in (root,support,safe,safe/'records',root/'ssh_log',root/'prepared.json',
                 root/'INSTALL_29O.sh',root/'issued1.json',root/'registration1.json',
                 root/'wait1.json',root/'retained1.json',root/'outer1.err'):
        add('READ','pc',pc(path),'Owner-only history and exact placement [C7222][C7517]')
    for path in (support/a.PAGE,support/a.ACK,safe/'reviewed_command.sh',safe/'ordered_binding.json',
                 safe/'approved_control.json',safe/'review_plan.txt',safe/'verified.json',
                 safe/'records',safe/'records'/'v6.out',safe/'records'/'v6.err',safe/'records'/'v6.exit'):
        for act in ('READ','WRITE'):add(act,'pc',pc(path),'Exclusive custody and retained checks [C03][C04]')
    for filename in ('issued2.json','CONTROL_AND_RUN.sh','registration2.json','wait2.json',
                     'retained2.json','outer2.out','outer2.err','unresolved2.json','ssh_log/index.jsonl'):
        for act in ('READ','WRITE'):add(act,'pc',pc(root/filename),'Original chain [C01][C7222][C7517]')
    for seq in (1,2):
        place=root/'ssh_log'/j.serial(seq)
        for path in [place]+[place/n for n in sorted(j.FILES)]:
            for act in (['READ'] if seq==1 else ['READ','WRITE']):
                add(act,'pc',pc(path),'Original enclosed journal [C01][C7517]')
    add('READ','pc',sys.executable,'Held original Windows interpreter and runtime [C06]')
    for f in ('gate_all.py','commit_gate.py','README_v6.md'):
        add('READ','pc',pc(T/'cl958_reviewer_tools_v6/r3'/f),'Local reviewer tools [C04]')
    # The installed tree and source roles are just literal addresses on this PC.
    control=[v[2] for v in seen if v[0:2]==('WRITE','241') and v[2].endswith('/CONTROL.json')]
    require(len(control)==1,'placement')
    dest=PurePosixPath(control[0]).parent
    rel=a.O.parent.relative_to(T)
    require(str(dest).endswith('/t5/'+rel.as_posix()),'tree')
    site=dest.parents[len(rel.parts)-1]
    require(site.name=='t5','root')
    for name in ('gate_all.py','commit_gate.py'):
        add('CHECK','pc',pc(T/'cl958_reviewer_tools_v6/r3'/name),'Reviewer program [C04]')
    for name,weight,digest in rows:
        for act in ('READ','CHECK'):add(act,'241',site/name,'Exact installed code under manifest [C7506][C7512]')
    for role,path in loc.items():
        for act in ('READ','CHECK','NOWRITE'):
            add(act,'241',path,'Input '+role+' under original fixed reader [C08][C7280]')
    for q in [dest/'CONTROL.json',dest/'once',*[dest/'once'/k for k in a.dt.MARKS]]:
        for act in ('READ','WRITE'):add(act,'241',q,'Exact original admin role at its applicable stage [C7280][C7512]')
    for path in ('/proc/self/stat','/proc/self/statm','/proc/self/status','/proc/stat'):
        add('READ','241',path,'Original measurement from the authorized process [C7280]')
    # The reviewed request and its four role links are bound before emission.
    for field in ['receipt.intent','context.json','driver.pre','driver.post','active.json','scope.json','admission.post']:
        for op in ('READ','WRITE'):add(op,'pc',pc(safe/'records'/field),'Role-specific original admin custody [C03][C04]')
    text.extend([quote,quote+'claims'])
    for collection,kind in ((fixed,'exec'),(checks,'sha')):
        for k,(path,h) in collection.items():text.append(k+' | '+kind+' | '+pc(path)+' | '+h)
    text.append(quote)
    return ('\n'.join(text)+'\n').encode('utf-8'),len(fixed),len(seen)

def gate(*,b,root,support,safe,user,raw,nexec,naccess):
    a=b.port
    p,x,j=a.p,a.x,a.j
    rec=safe/'records'
    page,ack=support/a.PAGE,support/a.ACK
    require(not page.exists() and not ack.exists(),'unused')
    p.write(page,raw,user)
    pin=sha(raw)
    with p.held(page,user,False):
        require(page.read_bytes()==raw,'before')
        run=subprocess.run([sys.executable,'-B','-X','utf8',str(T/'cl958_reviewer_tools_v6/r3/gate_all.py'),
                    str(page),'--t5',str(T),'--expect-sha',pin],stdin=subprocess.DEVNULL,capture_output=True)
        for code,data in [('out',run.stdout),('err',run.stderr),('exit',str(run.returncode).encode('ascii'))]:
            p.write(rec/('v6.'+code),data,user)
        require(run.returncode==0,'v6')
        z=run.stdout.decode('utf-8').splitlines()
        require([u for u in z if u.startswith('SUMMARY entries=')]==[
            'SUMMARY entries='+str(naccess)+' refusals=0'],'v6-access')
        with x.inherited(ack,user,False):
            ref=ack.read_bytes()
        r=ref.decode('utf-8-sig').splitlines()
        require(r[-1]=='RESULT: PASS' and r[1]=='draft sha256 after fill: '+pin and
                sum(' exec ' in row and row.endswith('MATCH') for row in r)==nexec and page.read_bytes()==raw,'v6-receipt')
    return pin,sha(ref)
