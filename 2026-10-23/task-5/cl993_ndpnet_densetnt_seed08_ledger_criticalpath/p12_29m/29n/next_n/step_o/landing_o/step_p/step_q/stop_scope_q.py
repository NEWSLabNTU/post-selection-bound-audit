"""Original holder, personal audit appendix for the separate post-return role."""
import ast,hashlib,sys,subprocess
from pathlib import Path,PurePosixPath
D=Path(__file__).resolve().parent
T=D.parents[7]
def sha(b):return hashlib.sha256(b).hexdigest()
def need(s,k):
    if not s:raise ValueError(k)
def pc(p):return 'T5\\'+str(p.relative_to(T))
def page(*,port,ctx,support,safe,root,driver,me,cmd,inputs):
    j=port.j
    rec=root/'records'
    fixed={k:(T/f,h) for k,(f,h,t) in ctx['names'].items() if t=='exec'}
    need(len(fixed)==20,'exec')
    fixed.update({'C01':(root/'ssh_log.py',j.BASE),'C02':(rec/'review.sh',sha(cmd)),
                  'C03':driver,'C04':me})
    source={'C05':(ctx['order'],ctx['grant']),'C06':(ctx['ack'],ctx['rc']),
            'C07':(safe/'approved_control.json',inputs['control_pin']),
            'C08':(D/'locate_authorized.plan',ctx['plan']),
            'C09':(D/'status_after_return.plan',ctx['first']),
            'C10':(port.a.O/'tree_o.py',ctx['tree'])}
    fence=chr(96)*3
    rows=['# Separate DenseTNT post-return administrative location [C05][C06]',
          'Tier 1 - Original holder private scope with no operational authority for the prior business [C05][C06].',
          'Action: run',
          'P12_DT_29P01_STOP P12_DT_29Q_STOP_AUDIT01 ordinal 1 post-stop with timeout 90 [C05][C7639].',
          'The original administrative command is bound to the existing control and retained prior review [C02][C07][C08].',
          'The new protected wrapper binds the same reviewed LF bytes to the exact issued path [C01][C02][C7639].',
          'DT_STOP_TARGET '+pc(root/'REQUEST_STOP.sh')+' [C02][C7639]',
          'Read the fixed control and eligible administrative identities with no process scan or product access [C05][C7638].',
          'The original control writer and active observer have no authority under this role [C05][C06].',
          'SUPERSEDED-OK ssh_log.py The ordinary source is binding evidence for the covered original private instance [C01][C05].',
          fence+'access']
    seen=set()
    def add(role,host,name,cite):
        key=(role,host,str(name))
        need(not any(t in key[-1] for t in ('\n','\r','|','#')),'name')
        if key in seen:return
        rows.append(' | '.join(key)+' # '+cite)
        seen.add(key)
    for line in ctx['doc'].decode('utf-8-sig').split(fence+'access\n',1)[1].split(fence,1)[0].splitlines():
        if not line.strip():continue
        r,h,f=[v.strip() for v in line.split('#',1)[0].split('|')]
        if r=='WRITE' and h=='pc':continue
        add(r,h,f,'Original role [C05]')
    for label,(path,pin) in {**fixed,**source}.items():
        need(path.resolve()==path and sha(path.read_bytes())==pin,'identity')
        if label in fixed:add('RUN','241' if label in ('C02','C7638') else 'pc',pc(path),'['+label+']')
        for op in ('READ','CHECK'):add(op,'pc',pc(path),'['+label+']')
    for name,h,mode in ctx['names'].values():
        add('READ','pc',pc(T/name),'Approved source [C05]')
    for name,h in port.a.json.loads((port.a.D/'software_p.json').read_bytes()):
        add('READ','pc',pc(T/name),'Fixed software [C7222]')
    for path in (port.a.D/'software_p.json',support,safe,safe/'verified.json',safe/'ordered_binding.json',
                 safe/'records',safe/'records'/'class1',safe/'records'/'class1'/'check.post',
                 safe/'records'/'status1',safe/'records'/'status1'/'build.post'):
        add('READ','pc',pc(path),'Original protected administrative evidence [C03][C05]')
    add('READ','pc',sys.executable,'Isolated original interpreter [C05]')
    for n in ('gate_all.py','commit_gate.py','README_v6.md'):
        add('READ','pc',pc(T/'cl958_reviewer_tools_v6/r3'/n),'Review tools [C04]')
    log=root/'ssh_log'
    instance=log/j.serial(1)
    for path in (root,root/'prepared.json',root/'ssh_log.py',log,log/'index.jsonl',instance,
                *(instance/f for f in sorted(j.FILES)),rec,
                *(root/f for f in ('issued.json','REQUEST_STOP.sh','unresolved.json','outer.out','outer.err',
                                   'wait.json','association.json','status.json')),
                *(rec/f for f in ('review.sh','access.md','CLAIMS_access.txt','before.json','after.json','ledger.json',
                                  'gate.out','gate.err','gate.exit','accepted.json','intent.json'))):
        for op in ('READ','WRITE'):add(op,'pc',pc(path),'Isolated PC custody [C01][C03][C04][C7639]')
    # Interpret the literal arguments of the exact reviewed command. No filesystem calls on station paths.
    line=cmd.decode('ascii').splitlines()[-2]
    n=ast.parse(line).body[0]
    need(isinstance(n,ast.Raise) and n.exc.func.id=='SystemExit' and n.exc.args[0].func.id=='once','entry')
    py,place,control,size,generation=ast.literal_eval(n.exc.args[0].args[0].value)
    need((control,size,generation)==(inputs['control_pin'],len(inputs['approved']),inputs['generation'])
         and py==port.a.dt.bridge.build_clean.pack_o.PY,'args')
    dest=PurePosixPath(place)
    need(dest.is_absolute() and '..' not in dest.parts,'absolute')
    once=dest/'once'
    for path in [*reversed(dest.parents),dest,dest/'CONTROL.json',once,
                 *(once/n for n in ('start','claim','opened','returned','wait','failed','incomplete','administrative'))]:
        if str(path)=='/':continue
        why='Fixed metadata [C05][C7638]'
        if path.name in {'CONTROL.json','start','claim','wait'}:why='Existing eligible administrative bytes [C05][C7638]'
        for op in ('READ','NOWRITE'):add(op,'241',path,why)
    rows.extend([fence,fence+'claims'])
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
