"""Same registered business. One independent exit-only administrative receipt."""
import ast,hashlib,sys,subprocess
from pathlib import Path,PurePosixPath
D=Path(__file__).resolve().parent
T=D.parents[9]
def sha(b):return hashlib.sha256(b).hexdigest()
def need(s,k):
    if not s:raise ValueError(k)
def pc(p):return 'T5\\'+str(p.relative_to(T))
def page(*,port,ctx,support,safe,root,driver,me,cmd,inputs):
    j=port.j
    rec=root/'records'
    fixed={k:(T/f,h) for k,(f,h,t) in ctx['names'].items() if t=='exec'}
    need(set(path.name for path,h in fixed.values())==ctx['roles'],'exec')
    if D/'instance_exit31b.py' not in {p for p,h in fixed.values()}:
        fixed['C13']=(D/'instance_exit31b.py',ctx['entry'])
    fixed.update({'C01':(root/'ssh_log.py',j.BASE),'C02':(root/'records'/'review.sh',sha(cmd)),
                  'C03':driver,'C04':me})
    instance_id=next(k for k,(path,h) in fixed.items() if path==D/'instance_exit31b.py')
    template_id=next(k for k,(path,h) in fixed.items() if path==D/'status_exit31b.py.in')
    source={'C05':(ctx['order'],ctx['grant']),'C06':(ctx['ack'],ctx['rc']),
            'C07':(D/'records'/'biz31b_r2.post',ctx['exit_post']),
            'C08':(D/'EXIT_31B_r2.plan',ctx['plan']),
            'C09':(D/'records'/'biz31b_notice.post',ctx['first']),
            'C10':(port.a.O/'tree_o.py',ctx['tree']),
            'C11':(safe/'ordered_binding.json',ctx['binding']),
            'C12':(safe/'verified.json',ctx['verified']),
            'C14':(D/'records'/'commands_exit31b_r2.json',sys.argv[2])}
    name,pin,mode=ctx['names']['C7870']
    need(mode=='sha' and T/name==port.a.D/'software_p.json','supplied C7870')
    source['C7870']=(T/name,pin)
    source.update(ctx['previous'])
    fence=chr(96)*3
    rows=['# Administrative check after verified exit [C05][C06][C7600]',
          'Tier 1 - Original holder private administrative scope [C05][C06].',
          'Action: run',
          'P12_DT_31B01_EXIT P12_DT_31B_EXIT_AUDIT01 ordinal 1 with timeout 180 [C05][C06][C7600].',
          'The command is tied to the verified prior business receipt and the separate authority [C02][C07][C08][C11][C12].',
          'The protected wrapper uses the original bytes and the assigned request [C01][C02][{instance_id}].',
          'DT31B1_EXIT_TARGET '+pc(root/'REQUEST_EXIT.sh')+' [C02][{instance_id}]',
          'Only the same assignment wait exit and elapsed time, five existence flags and validated category if present [C7600][C05][{template_id}].',
          'No signal, business admission or other record access [C7600][C05][C06].',
          'SUPERSEDED-OK ssh_log.py The ordinary source binds the covered isolated instance [C01][C05][C7601].',
          'SUPERSEDED-OK port_31b.py This receipt reader uses the original controller for identity and custody checks only [C7600][C05][C7844][C7845]. The business sender stays inactive during exit collection [C7600][C05][C7845].',
          fence+'access']
    rows[-1:-1]=['Use the current sealed business request and original dispatch [C7600][C15][C16][C17][C18].']
    rows=[v.format(template_id=template_id,instance_id=instance_id) for v in rows]
    seen=set()
    def add(role,host,name,cite):
        key=(role,host,str(name))
        need(not any(t in key[-1] for t in ('\n','\r','|','#')),'name')
        if key in seen:return
        rows.append(' | '.join(key)+' # '+cite+' [C7600]')
        seen.add(key)
    for line in ctx['doc'].decode('utf-8-sig').split(fence+'access\n',1)[1].split(fence,1)[0].splitlines():
        if not line.strip():continue
        r,h,f=[v.strip() for v in line.split('#',1)[0].split('|')]
        if r=='WRITE' and h=='pc':continue
        add(r,h,f,'Original role [C05]')
    for label,(path,pin) in {**fixed,**source}.items():
        need(path.resolve()==path and sha(path.read_bytes())==pin,'identity')
        if label in fixed:add('RUN','241' if label in ('C02',template_id) else 'pc',pc(path),'['+label+']')
        for op in ('READ','CHECK'):add(op,'pc',pc(path),'['+label+']')
    for name,h,mode in ctx['names'].values():
        add('READ','pc',pc(T/name),'Approved source [C05]')
    for name,h in port.a.json.loads((port.a.D/'software_p.json').read_bytes()):
        add('READ','pc',pc(T/name),'Fixed software [C7870]')
    for path in (port.a.D/'software_p.json',support,safe,safe/'verified.json',safe/'ordered_binding.json',
                 safe/'records',safe/'records'/'receipt.intent',safe/'records'/'admission.post',port.p.private_root(port.p.s.owner()),
                 *(port.p.private_root(port.p.s.owner())/s for s in ('issued2.json','registration2.json','wait2.json')),
                 D/'records'/'biz31b_r2.post'):
        add('READ','pc',pc(path),'Owner evidence of foreground return [C7600][C03][C05]')
    for old in (rec/'before.json',rec/'ledger.json',D/'records'/'run_exit31b.post'):
        add('READ','pc',pc(old),'Retain first preflight without change [C7600][C03][C08]')
    for name in ('run_exit31b_r2.pre','run_exit31b_r2.post'):
        for op in ('READ','WRITE'):add(op,'pc',pc(D/'records'/name),'Covered administrative status [C03]')
    add('READ','pc',pc(root/'ssh_log.py'),'Dedicated original wrapper [C01]')
    add('READ','pc',sys.executable,'Isolated original interpreter [C05]')
    for n in ('gate_all.py','commit_gate.py','README_v6.md'):
        add('READ','pc',pc(T/'cl958_reviewer_tools_v6/r3'/n),'Review tools [C04]')





    log=root/'ssh_log'
    instance=log/j.serial(1)
    for path in (root,root/'prepared.json',root/'ssh_log.py',log,log/'index.jsonl',instance,
                *(instance/f for f in sorted(j.FILES)),rec,
                *(root/f for f in ('issued.json','REQUEST_EXIT.sh','unresolved.json','outer.out','outer.err',
                                   'wait.json','observation.json','witness.json')),
                *(rec/f for f in ('review.sh','access.md','CLAIMS_access.txt','before_r2.json','after_r2.json','ledger_r2.json',
                                  'gate.out','gate.err','gate.exit','accepted.json','intent.json'))):
        for op in ('READ','WRITE'):add(op,'pc',pc(path),f'Isolated PC custody [C01][C03][C04][{instance_id}]')
    template=(port.D/'status_exit31b.py.in').read_bytes()
    tree=ast.parse(template)
    literals={n.targets[0].id:ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
              and isinstance(n.targets[0],ast.Name) and n.targets[0].id in {'ENTRY','PY','LABEL'}}
    need(literals['LABEL']==port.LABEL and literals['PY']==port.a.dt.r.PYTHON,'identity')
    dest=PurePosixPath(literals['ENTRY']).parent
    need(str(dest)=='/home/thsxw/P12_DT_31B01/t5/'+port.a.dt.r.REL,'entry')
    for path in [*reversed(dest.parents),dest,dest/'once']:
        for op in ('READ','NOWRITE'):add(op,'241',path,'Only original ancestor identity [C7600][{template_id}]'.format(template_id=template_id))
    for marker in ('wait','failed','opened','returned','incomplete','administrative'):
        role='Same assignment exit and elapsed only' if marker=='wait' else 'Only compliant category if present' if marker=='failed' else 'Existence only'
        for op in ('READ','NOWRITE'):add(op,'241',dest/'once'/marker,role+' [C7600][{template_id}]'.format(template_id=template_id))




    need(('WRITE','241','/dev/null') in seen and not any(h=='241' and n.startswith('/proc') for _,h,n in seen),'narrow')
    rows.extend([fence,fence+'claims',*ctx['plans']])
    for entries,kind in ((fixed,'exec'),(source,'sha')):
        for k,(path,h) in entries.items():rows.append(' | '.join([k,kind,pc(path),h]))
    return ('\n'.join(rows+[fence])+'\n').encode(),len(fixed),len(seen)
def gate(*,port,root,user,raw,nexec,naccess):
    p,x=port.p,port.x
    rec=root/'records'
    path=rec/'access.md'
    ack=rec/'CLAIMS_access.txt'
    p.write(path,raw,user)
    with p.held(path,user,False):
        need(path.read_bytes()==raw,'before')
        run=subprocess.run([sys.executable,'-B','-X','utf8',str(T/'cl958_reviewer_tools_v6/r3/gate_all.py'),
               str(path),'--t5',str(T),'--expect-sha',sha(raw)],stdin=subprocess.DEVNULL,capture_output=True)
        for name,b in [('out',run.stdout),('err',run.stderr),('exit',str(run.returncode).encode())]:
            p.write(rec/('gate.'+name),b,user)
        need(run.returncode==0,'gate')
        need([l for l in run.stdout.decode('utf8').splitlines() if l.startswith('SUMMARY entries=')]==[
            'SUMMARY entries='+str(naccess)+' refusals=0'],'coverage')
        with x.inherited(ack,user,False):
            b=ack.read_bytes()
        lines=b.decode('utf-8-sig').splitlines()
        need(lines[1]=='draft sha256 after fill: '+sha(raw) and lines[-1]=='RESULT: PASS' and
             sum(' exec ' in s and s.endswith('MATCH') for s in lines)==nexec and path.read_bytes()==raw,'receipt')
    return sha(raw),sha(b)
