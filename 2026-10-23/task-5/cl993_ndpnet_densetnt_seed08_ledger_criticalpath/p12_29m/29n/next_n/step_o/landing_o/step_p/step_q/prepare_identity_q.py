"""PC verification of start-only observer and creation of the separate protected draft.
Does not call prepare(), on_shift(), prior_only() or any transport.
"""
import ast,contextlib,datetime,hashlib,io,json,re,sys,traceback
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[7]
refs={
 "binding_q.py": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/binding_q.py",
  "f50781397bc2cd418306bb13541885e644ddb3b0f91fed825e3d1ab02173acc2"
 ],
 "observe_pid_q.py.in": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/observe_pid_q.py.in",
  "bc5b9424e6ac0d2edc79e7d291cb0c4e1de625115453169a90d156b9311900ca"
 ],
 "pid_q.py": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/pid_q.py",
  "8a722ff54529bd9ae93b883638270e17a665052ce7ecc79a409e9c9d29ea6658"
 ],
 "port_p.py": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/port_p.py",
  "0e8a2b688876312fbb2489b05f5080ca8910d7fb8d9e9cb92cdebcfe3ff4cf94"
 ],
 "software_p.json": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/software_p.json",
  "60606f0cfea9e2369ace39a183e5c5bd057b11ece2a743670bcff05d2772071c"
 ],
 "ssh_log.py": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "launch_dense.py": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/launch_dense.py",
  "a287e5c5b417d07b9e758d0fc94e8e1e447aa9bd1d90e88de1aeedea50a4d440"
 ],
 "journal_o.py": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/journal_o.py",
  "fec5087ba37ac9f7708d9480d4bfbb34eb30748d8aff65c06eec4a6eb72748dc"
 ],
 "dense_ready.py": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/ready2/dense_ready.py",
  "05b0d25469c296946cae5fe9c308bcff2a0499226ef15a056025a76b7ad2e60d"
 ],
 "custody_o.py": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/custody_o.py",
  "9ab63a5cd959a02bfe53b51bde48b7f648ac83f4e69ee9f598c37ac3da375514"
 ],
 "private_o.py": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/private_o.py",
  "6a54723a86b539edd8006df663a2c6f34fee65114ab665de5411e02724296314"
 ],
 "link_n.py": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/link_n.py",
  "ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf"
 ],
 "tree_o.py": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/tree_o.py",
  "66b29606e13fe8ef9e352949302038fbb23d31151c5caf30f4845d2ad234fc61"
 ],
 "pack_o.py": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/pack_o.py",
  "bfe9037f1777725bdfa8786680d9e976a6b060358a26ae5b3ae6218532e38076"
 ],
 "fit_junction.py": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/junction_o/fit_junction.py",
  "184a66d38dc1a09debd706f4c3963c54a681be95fade2e70a4b4722d91c0b548"
 ],
 "observe_start_q.py.in": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/observe_start_q.py.in",
  "176b54f670787356b140fdb3d6a4d60416c65717a17b91079911928185d6f299"
 ],
 "pid_start_q.py": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/pid_start_q.py",
  "3fc3720628fa53f3d230829f7dcd326fbaf15900fd3f990043d3dc0fa4454186"
 ],
 "identity_port_q.py": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/identity_port_q.py",
  "78935b7927d7bc5d40293946b67d2869014f017a1676acaa5048e71c3ea693fc"
 ]
}
PLAN='1c82a3b6bf7c6de96ca4fc3b626c990b4c67ffef62e8fea682fc6fbdd3cf4296'
ENTRY='78935b7927d7bc5d40293946b67d2869014f017a1676acaa5048e71c3ea693fc'
step='INPUT'
events=[]
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(field,a,b):
    events.append(dict(field=field,observed=a,expected=b))
    if a!=b or type(a)!=type(b):raise ValueError(field)
def clock():
    t=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
    eq('window','2026-12-29T22:26:00+08:00'<=t.isoformat(timespec='seconds')<'2026-12-30T00:26:00+08:00',True)
    return t.isoformat()
def source(path,h):
    data=path.read_bytes()
    eq(path.name,sha(data),h)
    return data
def check(src,m):
    def calls(root):
        return [ast.unparse(n.func) for n in ast.walk(root) if isinstance(n,ast.Call)]
    def defn(root,k):
        result,=[node for node in root.body if isinstance(node,ast.FunctionDef) and node.name==k]
        return result
    def var(root,k):
        result,=[node for node in root.body if isinstance(node,ast.Assign) and ast.unparse(node.targets[0])==k]
        return ast.literal_eval(result.value)
    eq('count',len(src),18)
    remote=src['observe_start_q.py.in'].decode('ascii')
    old=src['observe_pid_q.py.in'].decode('ascii')
    eq('same direct-pair logic',remote[remote.index('    def get(fd,name):'):remote.index('def once(')],
       old[old.index('    def get(fd,name):'):old.index('def once(')])
    tree=ast.parse(remote,feature_version=(3,10))
    ref=ast.parse(old)
    client=ast.parse(src['pid_start_q.py'],feature_version=(3,10))
    loc=defn(tree,'locate')
    obs=defn(tree,'observe')
    eq('same entry and PY',all(var(tree,k)==var(ref,k) for k in ('ENTRY','PY','LABEL')),True)
    eq('client/locator',var(client,'REMOTE'),sha(src['observe_start_q.py.in']))
    eq('sole source',calls(obs).count('locate'),1)
    eq('no caller PID',[z.arg for z in defn(client,'prepare').args.kwonlyargs],
       ['approved','control_pin','python_pin','generation'])
    eq('open scope',sorted(ast.unparse(n.args[0]) for n in ast.walk(loc)
       if isinstance(n,ast.Call) and ast.unparse(n.func)=='os.open'),sorted(['program',"'once'","'start'"]))
    eq('single start read',calls(loc).count('os.read'),1)
    eq('flags',all(set(ast.unparse(n.args[1]).split(' | ')) in
       ({'os.O_RDONLY','os.O_NOFOLLOW','os.O_DIRECTORY'},{'os.O_RDONLY','os.O_NOFOLLOW','os.O_NONBLOCK'})
       for n in ast.walk(tree) if isinstance(n,ast.Call) and ast.unparse(n.func)=='os.open'),True)
    for text in ('st.st_uid==uid','st.st_nlink==1','0o700','0o600','raw(start)==data',
                 "start['lease']==control","start['generation']==generation","return start['pid']",
                 "need(sub[0]==supervisor and sub[1]>=top[1])","top=info(fp,supervisor,'--supervise',control)",
                 "sub=info(fc,worker,'--p12-meter-worker','DenseTNT')"):
        eq('guard '+text,text in remote,True)
    eq('extra marker',sorted({v.value for v in ast.walk(tree) if isinstance(v,ast.Constant) and
        v.value in ('claim','opened','returned','wait','administrative','CONTROL.json','failed','incomplete')}),[])
    eq('exclusions',sorted(set(calls(tree)) & {'os.walk','os.scandir','os.listdir','os.write','os.kill',
       'os.wait','os.waitpid','os.system','subprocess.run','subprocess.Popen','time.sleep'}),[])
    eq('anchors',calls(obs).count('anchor'),2)
    for fragment in ("SLOT=D/'once'","self.root=dict(pid=os.getpid(),lease=self.digest,generation=self.o['generation'],start=time.monotonic_ns())",
                     "return put('start',self.root)","os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW",
                     "parent=get(SLOT/'start')"):
        eq('supervisor '+fragment,fragment in src['launch_dense.py'].decode(),True)
    interface=ast.parse(src['identity_port_q.py'])
    eq('no main lock','x.locked' in calls(interface),False)
    eq('no dispatch while staging',set(calls(defn(interface,'stage_local'))).isdisjoint(
       ['subprocess.run','reader.prepare','a.on_shift','p.chain','a._prior']),True)
    eq('one sender',calls(interface).count('subprocess.run'),1)
    eq('separate receipt',calls(interface).count('accept'),1)
    eq('original software contact',m.a.j.BASE,sha(src['ssh_log.py']))
    eq('original command prelude',m.a.dt.r.ENV.startswith('nvidia-smi --help '),True)
    eq('placeholder exclusion',"\nDT29Q_PID\n" in remote,False)
    # Static syntax and original deny-list check. No input invented for a render.
    m.a.dt.bridge.build_clean.pack_o.wrapper_check(src['observe_start_q.py.in'])
    eq('fixed increment',m.a.dt.increment(frsize=4096,other_bytes=32<<20,other_inodes=32),
       dict(scratch=42995712,inodes=42))
    eq('fixed caps',[m.a.MAX_BYTES,m.a.MAX_INODES],[67108864,64])
    eq('full check complete',True,True)
def run(out,err):
    global step
    checked=clock()
    source(Path(__file__),sys.argv[1])
    eq('runtime',Path(sys.executable)==T/'cl_mainline_coord_resume_20261226/takeover/p12_dt_runtime_29n/py312/Scripts/python.exe',True)
    plan=source(D/'prepare_identity_q.plan',PLAN)
    src={k:source(T/v,h) for k,(v,h) in refs.items()}
    step='SOFTWARE'
    sys.path.insert(0,str(D))
    import identity_port_q as m
    eq('module',Path(m.__file__)==D/'identity_port_q.py',True)
    m.a.z.flags()
    p=m.p
    step='ISOLATION'
    m.stage_local(ENTRY)
    step='STAGED'
    with m.available(ENTRY) as (root,user):
        rec=root/'records'
        p.write(rec/'observe.pre',p.jsonb(dict(at=checked,plan=plan.decode(),plan_sha=PLAN,
            roles=refs,invocation=[sys.executable,'-IB','-X','utf8',*sys.argv],checks=events)),user)
        try:
            
            log=json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))
            log['final']=[sys.executable,'-IB','-X','utf8',*sys.argv]
            scan=re.compile(r'(?i)(?:\b(?:rm|del|erase|rmdir|remove-item|move-item|copy-item|sudo|ssh|taskkill|kill|chmod|chown|format-volume|shutdown|reboot)\b|>\s*[^&])')
            log['scan']=[[n,m.group()] for n,c in log['commands'] for m in scan.finditer(c)]
            log['code_scan']={n:[m.group() for m in scan.finditer(src[n].decode('utf-8-sig'))] for n in
                ('identity_port_q.py','observe_start_q.py.in','pid_start_q.py')}
            p.write(rec/'scope.json',p.jsonb(log),user)
            step='COMPARE'
            check(src,m)
            step='PREPARE'
            clock()
            # No actual administrative request or reservation. Retain the role template only.
            def ref(q):return 'T5\\'+str(q.relative_to(T))
            lines=['Draft only. Separate original-holder audit, initial index empty.',
                   m.LABEL,'Issued control, generation, current time authorization, request binding and timeout pending.',
                   'Fixed individual reads: protected start once, live supervisor and sole direct child.',
                   'Private witness and receipt, no main slot or process-table search.']
            for i,(name,v) in enumerate(refs.items(),1):
                path=root/'ssh_log.py' if name=='ssh_log.py' else T/v[0]
                lines.append('C%d | %s | %s | %s'%(i,'exec' if name in (
                    'binding_q.py','identity_port_q.py','pid_start_q.py','ssh_log.py','private_o.py',
                    'custody_o.py','journal_o.py','port_p.py','pack_o.py','observe_start_q.py.in') else 'sha',
                    ref(path),v[1]))
            lines+=['command after separate approval only',json.dumps([sys.executable,'-IB',str(root/'ssh_log.py'),
                    m.j.HOST,'--script',str(root/'REQUEST_PID.sh'),'--timeout','<approved>'])]
            for name in ('issued.json','REQUEST_PID.sh','outer.out','outer.err','wait.json',
                         'unresolved.json','witness.json','observation.json','ssh_log/index.jsonl'):
                lines.append('one independent attempt | '+ref(root/name))
            for name in sorted(m.j.FILES):
                lines.append('original wrapper | '+ref(root/'ssh_log'/m.j.serial(1)/name))
            data=('\n'.join(lines)+'\n').encode('utf-8')
            p.write(rec/'identity_access.unissued',data,user)
            eq('retained',sha(m.x.read(rec,user,'identity_access.unissued')),sha(data))
            eq('after',sha(Path(__file__).read_bytes()),sys.argv[1])
            step='READY'
        except BaseException:
            traceback.print_exc(file=err)
            raise
        finally:
            p.write(rec/'observe.post',p.jsonb(dict(status=step,events=events,stdout=out.getvalue(),
                  stderr=err.getvalue(),after=sha(Path(__file__).read_bytes()))),user)
if __name__=='__main__':
    out,err=io.StringIO(),io.StringIO()
    try:
        with contextlib.redirect_stdout(out),contextlib.redirect_stderr(err):run(out,err)
    except BaseException:
        print('STOP',step)
        sys.exit(1)
    print('READY OWNER_ONLY DRAFT NO_REQUEST')
