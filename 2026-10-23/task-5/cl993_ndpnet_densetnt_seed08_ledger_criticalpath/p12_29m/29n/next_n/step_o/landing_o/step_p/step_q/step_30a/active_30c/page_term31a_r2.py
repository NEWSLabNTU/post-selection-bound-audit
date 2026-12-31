"""Original scope with independent single-worker TERM and private receipt. No study access."""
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
    if D/'instance_term31a_r2.py' not in {p for p,h in fixed.values()}:
        fixed['C13']=(D/'instance_term31a_r2.py',ctx['entry'])
    fixed.update({'C01':(root/'ssh_log.py',j.BASE),'C02':(root/'records'/'review.sh',sha(cmd)),
                  'C03':driver,'C04':me})
    instance_id=next(k for k,(path,h) in fixed.items() if path==D/'instance_term31a_r2.py')
    template_id=next(k for k,(path,h) in fixed.items() if path==D/'pair_term31a_r2.py.in')
    source={'C05':(ctx['order'],ctx['grant']),'C06':(ctx['ack'],ctx['rc']),
            'C07':(safe/'approved_control.json',inputs['control_pin']),
            'C09':(D/'records'/'biz30c_notice.post',ctx['first']),
            'C10':(port.a.O/'tree_o.py',ctx['tree']),
            'C11':(safe/'ordered_binding.json',ctx['binding']),
            'C12':(safe/'verified.json',ctx['verified']),
            'C14':(D/'records'/'commands_term31a_r2.json',sys.argv[2])}
    name,pin,mode=ctx['names']['C7870']
    need(mode=='sha' and T/name==port.a.D/'software_p.json','supplied C7870')
    source['C7870']=(T/name,pin)
    source.update(ctx['previous'])
    fence=chr(96)*3
    rows=['# Original holder single-worker TERM [C05][C06]',
          'Tier 1 - Original holder private administrative scope [C05][C06].',
          'Action: run',
          'P12_DT_30A01_TERM P12_DT_30A_TERM_AUDIT02 ordinal 1 with timeout 180 [C05][C06][C7600].',
          'The command is tied to the reviewed live control and the separate authority [C7600][C02][C07][C05][C11][C12].',
          'The protected wrapper uses the original bytes and the assigned request [C7600][C01][C02][{instance_id}].',
          'DT30A1_TERM_TARGET '+pc(root/'REQUEST_TERM.sh')+' [C7600][C02][{instance_id}]',
          'Match the witnessed parent and sole direct child by both start ticks and both commands before a single worker pidfd TERM [C7600][C05][{template_id}].',
          'Require the identical interpreter binding, generation and previous command with a missing native pidfd operation in the same invocation [C02][C05][C18][C20][{template_id}][C7600].',
          'No signal to the supervisor or any group, no restart and no study access [C7600][C05][C06].',
          'SUPERSEDED-OK pair_term30c.py.in Kept as the exact historical comparison only, never run [C18][C20][C05][C7600].',
          'SUPERSEDED-OK ssh_log.py The ordinary source binds the covered isolated instance [C01][C05][C7601].',
          fence+'access']
    rows[-1:-1]=['Use only the original identity evidence and the bound administrative review [C7600][C15][C16][C17].']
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
                 safe/'records',safe/'records'/'receipt.intent',safe/'records'/'driver.post',
                 D/'records'/'biz30c.post'):
        add('READ','pc',pc(path),'Owner evidence and absence of foreground return [C03][C05]')
    for name in ('run_term31a_r2.pre','run_term31a_r2.post'):
        for op in ('READ','WRITE'):add(op,'pc',pc(D/'records'/name),'Covered administrative status [C03]')
    add('READ','pc',pc(root/'ssh_log.py'),'Dedicated original wrapper [C01]')
    add('READ','pc',sys.executable,'Isolated original interpreter [C05]')
    for n in ('gate_all.py','commit_gate.py','README_v6.md'):
        add('READ','pc',pc(T/'cl958_reviewer_tools_v6/r3'/n),'Review tools [C04]')
    add('READ','pc',pc(ctx['witness_root']),'Previous verified pair in custody [C05][C15]')
    add('READ','pc',pc(ctx['prior_root']),'Original dispatch in the first dedicated audit [C18][C05]')
    log=root/'ssh_log'
    instance=log/j.serial(1)
    for path in (root,root/'prepared.json',root/'ssh_log.py',log,log/'index.jsonl',instance,
                *(instance/f for f in sorted(j.FILES)),rec,
                *(root/f for f in ('issued.json','REQUEST_TERM.sh','unresolved.json','outer.out','outer.err',
                                   'wait.json','observation.json','witness.json')),
                *(rec/f for f in ('review.sh','access.md','CLAIMS_access.txt','before.json','after.json','ledger.json',
                                  'gate.out','gate.err','gate.exit','accepted.json','intent.json'))):
        for op in ('READ','WRITE'):add(op,'pc',pc(path),f'Isolated PC custody [C01][C03][C04][{instance_id}]')
    template=(port.D/'pair_term31a_r2.py.in').read_bytes()
    tree=ast.parse(template)
    literals={n.targets[0].id:ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
              and isinstance(n.targets[0],ast.Name) and n.targets[0].id in {'ENTRY','PY','LABEL'}}
    need(literals['LABEL']==port.LABEL and literals['PY']==port.a.dt.r.PYTHON,'identity')
    need(literals['ENTRY'].endswith('/p12_29m/29n/next_n/launch_dense.py'),'command string only')
    for n in inputs['pair'][::2]:
        for path in ('/proc/'+str(n),*('/proc/'+str(n)+'/'+f for f in ('stat','cmdline'))):
            for op in ('READ','NOWRITE'):
                add(op,'241',path,'Witnessed pair only [C05][C15]')
    parent='/proc/'+str(inputs['pair'][0])+'/task'
    for path in (parent,parent+'/'+str(inputs['pair'][0]),parent+'/'+str(inputs['pair'][0])+'/children'):
        for op in ('READ','NOWRITE'):
            add(op,'241',path,'Sole direct child of the witnessed supervisor [C05][C15][C7600]')
    need(('WRITE','241','/dev/null') in seen and ('READ','241','/proc') in seen,'narrow')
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
