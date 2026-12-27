set -eu
umask 077
cd /home/thsxw
/usr/bin/env -i HOME=/home/thsxw PATH=/usr/bin:/bin LC_ALL=C.UTF-8 CUDA_VISIBLE_DEVICES= /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'DIAG_ONLY'
import ast,base64,hashlib,json,os,resource,socket,stat,sys,time,types
from pathlib import Path
H=Path('/home/thsxw')
R=H/'WF_COORD26'
L='5a9f9fa9ef1a27560c9ae33d6f918a7b16fe50c87a9cc8c26f476d61ae8d5a52'
O='92453f08dee4628d7925d8dd6d8ce1fec1b339fc072de179b8ca692ec060823c'
phase='INIT'
def need(x):
    if not x:raise ValueError()
def sha(b):return hashlib.sha256(b).hexdigest()
def exact(p,h):
    s=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(s.st_mode) and stat.S_IMODE(s.st_mode)==0o600)
    need(s.st_nlink==1 and s.st_uid==1000090 and 0<s.st_size<96*1024**2)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        need(os.path.samestat(s,os.fstat(f.fileno())))
        raw=f.read()
        need(s.st_ctime_ns==os.fstat(f.fileno()).st_ctime_ns==p.lstat().st_ctime_ns)
    need(len(raw)==s.st_size and sha(raw)==h)
    return raw
def subset(name,keys):
    path=R/(name+'.py')
    tree=ast.parse(exact(path,pins[path.name]),str(path))
    tree.body=[x for x in tree.body if isinstance(x,(ast.Import,ast.ImportFrom,ast.Assign)) or
               isinstance(x,ast.FunctionDef) and x.name in keys]
    need({x.name for x in tree.body if isinstance(x,ast.FunctionDef)}==keys)
    obj=types.ModuleType(name)
    obj.__file__=str(path)
    sys.modules[name]=obj
    exec(compile(tree,str(path),'exec',dont_inherit=True),vars(obj))
    return obj
def panes():
    for target,row in [('%0',c.RUN+'|503573|%0|503574|0||1|1'),('%1',c.RUN+'-coord|503573|%1|2548266|1|47|1|1')]:
        need(r.run('/usr/bin/tmux','-N','-L','WFO1307a01','display-message','-p','-t',target,
                   '#{session_name}|#{pid}|#{pane_id}|#{pane_pid}|#{pane_dead}|#{pane_dead_status}|#{window_panes}|#{session_windows}')==row)
try:
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    need(R.resolve(strict=True)==R and R.stat().st_uid==1000090 and stat.S_IMODE(R.stat().st_mode)==0o700)
    pins=json.loads(exact(R/'LAYOUT.json',L))
    r=subset('registrar',set('need run card k6 preflight sha wire read'.split()))
    c=subset('contract26',set('need wire sha counts project anchor_for assignment_fields'.split()))
    b=subset('bridge26',set('load check_layout prepare_modules untouched get_gpu'.split()))
    phase='ORDER'
    ev=json.loads(r.read(R/'event26.json',O))
    d=ev['decision']
    dec=r.wire(d)
    anchor=r.wire(ev['anchor'])
    need(sha(dec)=='2f2c3d470248eda7c587ee331a08fb8ad4fbcbe72c8b91c2721cb7debcc31ee5')
    records={k:base64.b64decode(v,validate=True) for k,v in ev['originals'].items()}
    need(c.project({k:d[k] for k in c.FIELDS},records,pins['FILES.json'],L)==dec)
    need(c.anchor_for(dec)==anchor and d['gpu']==r.GPU and ev['layout']==L)
    need(sha(records['shared'])==c.OWNER and sha(records['pc_off'])==c.OFF)
    boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip()
    need(ev['allocation']==c.assignment_fields(dec,anchor,boot,d['from_ns'],d['until_ns']))
    phase='PANES'
    panes()
    phase='CODE'
    m=b.load('_wf_send26',b.LINK/'code'/'send24.py',b.SEND)
    m.harden()
    need(b.check_layout(m,L)==pins)
    legacy=m.check_code(b.OLD)
    phase='REGISTRATION'
    a=m.parse(m.exact(m.STATE/'READY',c.READY))
    need(a['registration']==c.REG and a['role']==c.OP and a['run']==c.RUN)
    p=Path('/proc/503574')
    st=(p/'stat').read_bytes().rsplit(b')',1)[1].split()
    need(st[0] not in (b'X',b'Z') and int(st[19])==14415758 and p.stat().st_uid==m.UID)
    argv=(p/'cmdline').read_bytes()
    need(argv==b''.join(x.encode()+b'\0' for x in (m.PY,'-I','-B',str(m.CODE/'wf_main.py'),b.OLD)))
    need((p/'exe').samefile(m.PY))
    who=dict(boot=boot,pid=503574,leader=503574,server='503573',role=c.OP,tick=14415758,argv=sha(argv),layout=b.OLD)
    need(who==a['physical'])
    m.check_reg(c.REG,who,legacy['wf_main.py'])
    sock=(m.STATE/'release.sock').lstat()
    need(stat.S_ISSOCK(sock.st_mode) and sock.st_uid==m.UID and sock.st_mode&0o077==0)
    phase='PREPARED'
    t,issuer,s,e=b.prepare_modules(m,pins)
    phase='UNUSED'
    b.untouched(m,t)
    base=H/'cl131/cl1005_multiobj/heldout'
    t.vacant([base/('HP07-a01'+k) for k in ('.coord','.code','.slot24')]+[base/'pair1303/HP07-a01'])
    phase='BINDINGS'
    for key in ('continuous_interval','HP07_order','resources_and_limits','site_and_runtime','unused_scope','technical_pass','private_outputs','operator_and_review_bindings'):
        for k in issuer.FACTS[key]:need(sha(records[k])==d['proofs'][k])
    need(all(s.exact(R/'dispatch.sh').count(k)==1 for k in (b'@ZIP_BYTES@',b'@GRANT_BYTES@',b'@GRANT_SHA@')))
    phase='PREFLIGHT'
    obs=r.preflight()
    budget=d['budget']
    phase='K6_CEILING'
    need(obs['k6']['increment']<=budget['other_ram'])
    phase='FREE_MEMORY'
    need(obs['free']>budget['other_ram']+budget['memory']+budget['reserve'])
    phase='GPU'
    need(min(int(x['info'][4]) for x in obs['gpu'])>=sum(d['vram'].values()))
    need(int(b.get_gpu(t)['info'][4])>=sum(d['vram'].values()))
    phase='SITE_BUDGET'
    t.budget(t.resources(),budget,'O')
    phase='RECHECK'
    panes()
    b.untouched(m,t)
    need(sha(r.read(R/'event26.json',O))==O)
    print('DIAG26_CURRENT_ONLY',time.time_ns(),'NO_ISSUE','NO_PAST_INFERENCE')
except BaseException as err:
    tb=err.__traceback__
    loc=[]
    while tb:
        code=tb.tb_frame.f_code
        name=Path(code.co_filename).name
        if name in ('<stdin>','bridge26.py','registrar.py','contract26.py','site24.py','issuer24.py','send24.py','server23.py','server26.py','event26.py'):
            loc.append((name,code.co_name,tb.tb_lineno))
        tb=tb.tb_next
    print('DIAG26_HOLD',phase,json.dumps(loc))
    sys.exit(3)
DIAG_ONLY
