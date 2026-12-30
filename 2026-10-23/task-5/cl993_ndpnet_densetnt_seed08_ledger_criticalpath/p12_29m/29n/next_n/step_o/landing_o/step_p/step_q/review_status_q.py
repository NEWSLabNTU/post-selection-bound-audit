"""PC post-exit status request preparation only. Independent prior grant is spent.
No stage, connection, observer, runner, release, profile reads or recovery.
"""
import sys,ast,hashlib,datetime,json,re,io,contextlib,traceback
from pathlib import Path
D=Path(__file__).resolve().parent
O=D.parents[2]
T=D.parents[7]
F={'post_port_q.py':'db6909a1b8b2b712179106820cd42c86abe48a2e8a4d014cffc763c92cea92be','stop_reader_q.py':'c687dacaf9c7e04226a6b3587d65e40af48bb74d08b20a821d8803302ff2fa25',
   'stop_state_q.py.in':'5dcabf907792162dc68d91ba0545f63613bd2ec930b3f9f0b6d9d81fd9306736','status_after_return.plan':'3bb94762a04d126914dfda154046d340f85136095bf8546589148042774f9450',
   'binding_q.py':'f50781397bc2cd418306bb13541885e644ddb3b0f91fed825e3d1ab02173acc2'}
def sha(b):return hashlib.sha256(b).hexdigest()
def clock():return datetime.datetime.now().astimezone().isoformat()
me=Path(__file__)
checks=[]
def eq(k,x,y):
    checks.append(dict(key=k,observed=x,expected=y))
    if type(x)!=type(y) or x!=y:raise ValueError(k)
def pins():
    eq('review source',sha(me.read_bytes()),sys.argv[1])
    for k,h in F.items():
        eq('direct '+k,(D/k).resolve()==D/k,True)
        eq(k,sha((D/k).read_bytes()),h)
def shape(t):
    tree=ast.parse(t,feature_version=(3,10))
    modules=sorted(j.name for n in ast.walk(tree) if isinstance(n,ast.Import) for j in n.names)
    eq('modules',modules,sorted('os sys stat json pwd socket resource hashlib'.split()))
    eq('contexts',[n.module for n in ast.walk(tree) if isinstance(n,ast.ImportFrom)],['contextlib'])
    calls=[n for n in ast.walk(tree) if isinstance(n,ast.Call)]
    names={ast.unparse(n.func) for n in calls}
    eq('system calls',sorted(k for k in names if k.startswith('os.')),
       sorted('os.path.realpath os.getuid os.geteuid os.open os.stat os.lstat os.fstat os.read os.environ.get'.split()))
    eq('no directory listings or evaluation',bool(names & {'eval','exec','open','__import__','getattr','os.listdir','os.scandir'}),False)
    eq('protection',sorted(n.lineno for n in calls if ast.unparse(n.func)=='os.open'),[27,41])
    for n in calls:
        if ast.unparse(n.func)=='os.open':
            flags={z.attr for z in ast.walk(n.args[1]) if isinstance(z,ast.Attribute)}
            eq('fd '+str(n.lineno),sorted(flags),sorted(['O_NOFOLLOW','O_RDONLY','O_DIRECTORY' if n.lineno==27 else 'O_NONBLOCK']))
    eq('fixed administrative payloads',sorted(ast.literal_eval(n.args[0]) for n in calls if ast.unparse(n.func)=='load'),['claim','start','wait'])
    eq('control comparison',sorted(n.lineno for n in calls if ast.unparse(n.func)=='content'),[54,64])
    eq('fixed states',[ast.literal_eval(n.value) for n in ast.walk(tree) if isinstance(n,ast.Assign) and
       isinstance(n.targets[0],ast.Name) and n.targets[0].id=='keys'],[('start','claim','opened','returned','wait','failed','incomplete','administrative')])
    eq('writer',sorted(n.lineno for n in calls if ast.unparse(n.func).endswith('.write')),
       [i for i,l in enumerate(t.splitlines(),1) if l.strip()=='sys.stdout.buffer.write(packet)'])
def main():
    pins()
    sys.path.insert(0,str(O))
    if sha((O/'custody_o.py').read_bytes())!='9ab63a5cd959a02bfe53b51bde48b7f648ac83f4e69ee9f598c37ac3da375514':raise ValueError('origin')
    import custody_o as x
    p=x.p;u=p.s.owner()
    base=p.private_root(u)
    support=base.with_name(base.name+'_support');safe=support/'control_r4'
    old=safe/'records'
    with p.held(support,u),p.held(safe,u),p.held(old,u),p.held(old/'class1',u):
        rec=old/'status1'
        p.folder(rec,u)
        with p.held(rec,u):
            p.write(rec/'build.pre',p.jsonb(dict(when=clock(),inputs=checks,plan=(D/'status_after_return.plan').read_text('utf8'))),u)
            log=io.StringIO()
            try:
                with contextlib.redirect_stdout(log),contextlib.redirect_stderr(log):
                    local=json.loads(sys.stdin.buffer.read().decode('utf-8-sig'))
                    local['review']=[sys.executable,'-IB','-X','utf8',*sys.argv]
                    scan=re.compile(r'(?i)\b(?:sudo|ssh|del|rm|rmdir|remove-item|move-item|kill|copy-item|reboot|chmod|chown)\b|>\s*[^&]')
                    local['hits']=[[n,m.group()] for n,r in local['commands'] for m in scan.finditer(r)]
                    local['named']={k:[m.group() for m in scan.finditer((D/k).read_text('utf8'))] for k in (*F,me.name)}
                    p.write(rec/'scope.json',p.jsonb(local),u)
                    last=json.loads(x.read(old/'class1',u,'check.post'))
                    eq('recorded original',last['after'],'4ecd97203f4af0bc1d6d5f2bc0da581f836fc615beb2c36f99d1a0003bc54412')
                    eq('last stop',last['details']['rc'],1)
                    eq('last status',last['details']['stdout_shape'],'EMPTY')
                    eq('last stderr',last['details']['lengths'][1],0)
                    eq('last record clean','error' in last,False)
                    v=json.loads(x.read(safe,u,'verified.json'))
                    approved=x.read(safe,u,'approved_control.json')
                    eq('control',sha(approved),v['control'])
                    q=json.loads(approved)
                    sys.path.insert(0,str(D))
                    import post_port_q as port
                    eq('direct origin',Path(port.__file__)==D/'post_port_q.py',True)
                    eq('same owner domain',port.x is x and port.p is p and port.home(u)!=base,True)
                    port.unchanged(F['post_port_q.py'])
                    eq('status operation',port.LABEL,'P12_DT_29P01_STOP')
                    eq('separate identity',port.home(u).name!=base.name+'_pid_29q',True)
                    t=(D/'stop_state_q.py.in').read_text('ascii')
                    shape(t)
                    cmd,accept=port.reader.prepare(approved=approved,control_pin=v['control'],
                              python_pin=q['interpreter'],generation=q['generation'])
                    eq('original flags',cmd.startswith(b'nvidia-smi --help >/dev/null 2>&1 || exit $?\nset -eu\n'),True)
                    eq('single',cmd.count(b'\nexec '),1)
                    eq('template',cmd.count(t.encode()),1)
                    eq('control binding',cmd.count(v['control'].encode()),1)
                    eq('generation',cmd.count(q['generation'].encode()),1)
                    eq('role',callable(accept),True)
                    eq('distinct',sha(cmd)!=v['request'],True)
                    pins()
                    p.write(rec/'build.post',p.jsonb(dict(when=clock(),checks=checks,local=log.getvalue(),request=sha(cmd),
                        size=len(cmd),after=sha(me.read_bytes()),phase='not staged, no dispatch, no request file')),u)
            except BaseException:
                p.write(rec/'build.post',p.jsonb(dict(when=clock(),checks=checks,local=log.getvalue(),error=traceback.format_exc(),
                    after=sha(me.read_bytes()))),u)
                raise
            print('PC PREPARED',len(checks),'NO_CONTACT NO_ISSUE')
if __name__=='__main__':
    try:main()
    except BaseException as exc:
        print('STOP',type(exc).__name__,traceback.extract_tb(exc.__traceback__)[-1].lineno,len(checks))
        sys.exit(1)