"""Pre-use correction: C7856 is imported for the PC definitions only.
The earlier unrun draft misclassified its host. Only C02 and C7898 execute on 241.
No change to eligibility, the signed role set, access limits or expectations."""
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
    rec=root/'records_r3'
    fixed={k:(T/f,h) for k,(f,h,t) in ctx['names'].items() if t=='exec'}
    need(len(fixed)==20,'exec')
    fixed.update({'C13':(D/'instance_obs30c.py',ctx['entry']),'C01':(root/'ssh_log.py',j.BASE),'C02':(root/'records'/'review.sh',sha(cmd)),
                  'C03':driver,'C04':me})
    source={'C05':(ctx['order'],ctx['grant']),'C06':(ctx['ack'],ctx['rc']),
            'C07':(safe/'approved_control.json',inputs['control_pin']),
            'C08':(D/'OBSERVE_30C.plan',ctx['plan']),
            'C09':(D/'records'/'biz30c_notice.post',ctx['first']),
            'C10':(port.a.O/'tree_o.py',ctx['tree']),
            'C11':(safe/'ordered_binding.json',ctx['binding']),
            'C12':(safe/'verified.json',ctx['verified']),
            'C14':(D/'records'/'commands_obs30c_r3.json',sys.argv[2])}
    name,pin,mode=ctx['names']['C7870']
    need(mode=='sha' and T/name==port.a.D/'software_p.json','supplied C7870')
    source['C7870']=(T/name,pin)
    source['C15']=(D/'REPAIR_OBS30C.plan',ctx['repair'])
    source['C16']=(D/'ROLE_OBS30C.plan',ctx['role'])
    fence=chr(96)*3
    rows=['# Single observation of the assigned running pair [C05][C06]',
          'Tier 1 - Original holder private administrative scope [C05][C06].',
          'Action: run',
          'P12_DT_30A01_PID P12_DT_30A_PID_AUDIT01 ordinal 1 with timeout 90 [C05][C7897].',
          'The command is tied to the reviewed live control and the separate authority [C02][C07][C08][C11][C12].',
          'The protected wrapper uses the original bytes and the assigned request [C01][C02][C13].',
          'DT30A1_PID_TARGET '+pc(root/'REQUEST_PID.sh')+' [C02][C13]',
          'Read the single administrative start marker for location and check the current supervisor and its one direct child [C7600][C05][C7898].',
          'No signal, business admission or other record access [C7600][C05][C06].',
          'SUPERSEDED-OK ssh_log.py The ordinary source binds the covered isolated instance [C01][C05].',
          fence+'access']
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
        if label in fixed:add('RUN','241' if label in ('C02','C7898') else 'pc',pc(path),'['+label+']')
        for op in ('READ','CHECK'):add(op,'pc',pc(path),'['+label+']')
    for name,h,mode in ctx['names'].values():
        add('READ','pc',pc(T/name),'Approved source [C05]')
    for name,h in port.a.json.loads((port.a.D/'software_p.json').read_bytes()):
        add('READ','pc',pc(T/name),'Fixed software [C7870]')
    for path in (port.a.D/'software_p.json',support,safe,safe/'verified.json',safe/'ordered_binding.json',
                 safe/'records',safe/'records'/'receipt.intent',safe/'records'/'driver.post',
                 D/'records'/'biz30c.post'):
        add('READ','pc',pc(path),'Owner evidence and absence of foreground return [C03][C05]')
    for name in ('observe30c_r3.pre','observe30c_r3.post'):
        for op in ('READ','WRITE'):add(op,'pc',pc(D/'records'/name),'Covered administrative status [C03]')
    add('READ','pc',sys.executable,'Isolated original interpreter [C05]')
    for n in ('gate_all.py','commit_gate.py','README_v6.md'):
        add('READ','pc',pc(T/'cl958_reviewer_tools_v6/r3'/n),'Review tools [C04]')
    for q in (root/'records',root/'records'/'review.sh',root/'records'/'gate.exit',
              root/'records'/'intent.json',root/'records'/'accepted.json',root/'records'/'CLAIMS_access.txt',
              root/'records'/'access.md',root/'records'/'gate.out',root/'records'/'gate.err'):
        add('READ','pc',pc(q),'Original retained unissued page and review [C15]')
    log=root/'ssh_log'
    instance=log/j.serial(1)
    for path in (root,root/'prepared.json',root/'ssh_log.py',log,log/'index.jsonl',instance,
                *(instance/f for f in sorted(j.FILES)),rec,
                *(root/f for f in ('issued.json','REQUEST_PID.sh','unresolved.json','outer.out','outer.err',
                                   'wait.json','observation.json','witness.json')),
                *(rec/f for f in ('review.sh','access.md','CLAIMS_access.txt','before.json','after.json','ledger.json',
                                  'gate.out','gate.err','gate.exit','accepted.json','intent.json'))):
        for op in ('READ','WRITE'):add(op,'pc',pc(path),'Isolated PC custody [C01][C03][C04][C13]')
    template=(port.D/'observe_start_q.py.in').read_bytes()
    tree=ast.parse(template)
    literals={n.targets[0].id:ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
              and isinstance(n.targets[0],ast.Name) and n.targets[0].id in {'ENTRY','PY','LABEL'}}
    need(literals['LABEL']==port.LABEL and literals['PY']==port.a.dt.r.PYTHON,'identity')
    dest=PurePosixPath(literals['ENTRY']).parent
    need(dest.is_absolute() and '..' not in dest.parts and literals['ENTRY'].endswith('/'+port.a.dt.r.REL+'/launch_dense.py'),'entry')
    for path in [*reversed(dest.parents),dest,dest/'once',dest/'once'/'start']:
        if str(path)=='/':continue
        for op in ('READ','NOWRITE'):add(op,'241',path,'Source identity and single locator [C7600][C7898]')
    need(('WRITE','241','/dev/null') in seen and ('READ','241','/proc') in seen,'narrow')
    need(all(tag in ctx['doc'].decode('utf8').splitlines() for tag in ('C7600 | plan | A01-PID.P1-P3','C7601 | plan | LOG.P1-local-only')),'plans')
    rows.extend([fence,fence+'claims','C7600 | plan | A01-PID.P1-P3','C7601 | plan | LOG.P1-local-only'])
    for entries,kind in ((fixed,'exec'),(source,'sha')):
        for k,(path,h) in entries.items():rows.append(' | '.join([k,kind,pc(path),h]))
    return ('\n'.join(rows+[fence])+'\n').encode(),len(fixed),len(seen)
def gate(*,port,root,user,raw,nexec,naccess):
    p,x=port.p,port.x
    rec=root/'records_r3'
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
