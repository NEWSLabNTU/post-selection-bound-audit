"""PC regression, administrative fixtures only. No SSH or real credentials.
Linux case uses its own short-lived local tmux socket and temporary synthetic root.
"""
import base64,copy,hashlib,json,os,shlex,sys,tempfile,time,types
from pathlib import Path
D=Path(__file__).resolve().parent
p=D/'build_desk.py'
program=p.read_bytes()
assert hashlib.sha256(program).hexdigest()=='d68da0568b4162c120f647404441f1e78bc8e38ceaf07b4998d3359b43ca8cde'
desk=types.ModuleType('mockdesk')
desk.__file__=str(p)
exec(compile(program,str(p),'exec'),vars(desk))
pack,H=desk.pack,desk.H
def refuse(f,*a):
    try:f(*a)
    except (ValueError,KeyError,TypeError,OSError):return
    raise AssertionError('unexpected acceptance')
def job(files):
    from datetime import datetime,timedelta,timezone
    stamp=datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds')
    return desk.derive(files,H(b'PC simulation, no permission'),stamp,'fixture only')
def windows():
    x=job(desk.basis())
    g=json.loads(x['authority/build01.order'])
    order=H(pack(g))
    for k in ['start','status','collect']:
        r=desk.render(x,k,order,H(b'fixture'))
        args=shlex.split(r.decode().split('\n',4)[-1])
        if k=='start':
            data=json.loads(base64.b64decode(args[3],validate=True))
            assert {k:base64.b64decode(v,validate=True) for k,v in data.items()}==x
            args=args[5:]
        assert args[:-1]==[desk.c.PY,'-IB','-c']
        compile(args[-1],'<transport>','exec')
        print('script validated offline:',k,'script/argv',len(r),len(args[-1]))
    print('proposed limits',g['required_free_bytes'],g['required_inodes'],g['screen_bytes'],g['screen_inodes'],g['s05_sha256'])
def fake_launcher(path):
    text=desk.exact(D/'launch241.py',desk.L).decode()
    text=text.replace("R=Path('/home/thsxw/wf_nuplan_7b_241_a01')","R=Path("+repr(str(path))+")")
    text=text.replace("PY='"+desk.c.PY+"'","PY="+repr(sys.executable))
    text=text.replace('socket.gethostname()==HOST and os.getuid()==os.geteuid()==1000090','os.getuid()==os.geteuid()')
    text=text.replace('s.st_dev==2065','s.st_dev==R.stat().st_dev')
    text=text.replace('s.st_uid==1000090','s.st_uid==os.geteuid()')
    text=text.replace('34294090',str(path.stat().st_ino)).replace('34294091',str((path/'custody_before').stat().st_ino))

    text=text.replace('        need(os.fstat(fd).st_ino==34294090)','        need(os.fstat(fd).st_ino==R.stat().st_ino)')
    return text
fake_meter=b'''
from pathlib import Path
import json,os,time,hashlib
R=Path(__file__).parent
A=R/'authority'
def H(b):return hashlib.sha256(b).hexdigest()
def P(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def run_metered(stage,*,accepted_bytes,budget,authenticated_order,verified_sha256):
    assert H(authenticated_order)==verified_sha256 and os.environ['TMUX'] and os.environ['CUDA_VISIBLE_DEVICES']==''
    g=json.loads(authenticated_order)
    ac=P(dict(phase=stage,inventory=g['inventory'],permit=g['permit']))+b'\\n'
    spent=b'private mock spent'
    (A/'first241.build.spent.json').write_bytes(spent)
    (R/'build.access.json').write_bytes(ac)
    time.sleep(.6)
    if g.get('crash'):raise ValueError()
    y=dict(issue=g['issue'],status='EXIT_ZERO',rc=0,inventory=g['inventory'],access=H(ac),spent=H(spent),
           exit_sha256=H(b'exit'),pending=H(b'pending'),done=H(b'done'))
    return dict(parent=y,trace_sha256=H(b'trace'),summary_sha256=H(b'summary'),samples=2,sampled_max={},max_increase={})
'''
fake_finish=b'''
import hashlib
def before(a,i,h):return True
def after(stage,result):
    return dict(gate_sha256=hashlib.sha256(b'gate').hexdigest(),types=True,visualization=True)
'''
def exercise(root,mode):
    for f in [root,root/'authority',root/'custody_before']:f.mkdir(mode=0o700)
    launch=fake_launcher(root)
    a=b'mock accepted'
    i=b'mock install'
    inv=pack({'241':{'models':{},'selected_csv':{},'input_roots':[],'root':str(root)}})
    for k,b in [('ACC',a),('INST',i),('ITEM',b'item'),('PAIR',inv),('METER',fake_meter)]:
        launch=launch.replace(getattr(desk.c,k),H(b))
    mod=types.ModuleType('private_sim')
    exec(compile(launch,'fixture','exec'),vars(mod))
    software={'launch241.py':launch.encode(),'finish_first.py':fake_finish,'meter241.py':fake_meter,
              'inventory.json':inv,'authority/item13.md':b'item','authority/build01.own':a,'authority/build01.install':i}
    x=job(software)
    g=json.loads(x['authority/build01.order'])
    g.update(item13_sha256=mod.ITEM,inventory=mod.PAIR,accepted=mod.ACC,installation=mod.INST,
             meter_sha256=mod.METER,screen_bytes=1,screen_inodes=1,launcher=H(launch.encode()),finish=H(fake_finish))
    if mode=='space':g['screen_bytes']=10**20
    if mode=='crash':g['crash']=True
    x['authority/build01.order']=pack(g)
    order=H(pack(g))
    data={k:base64.b64encode(v) for k,v in x.items()}
    assert mod.state(order)['status']=='UNKNOWN'
    refuse(mod.place,data,H(b'wrong'))
    assert not mod.tag('placement').exists()
    b=mod.place(data,order)
    if mode=='space':
        assert b['status']=='UNRESERVED_SPACE_REVIEW' and not mod.tag('placement').exists()
        print('local low space: no writes, no submission')
        return
    # The initiating call ended. Only read existing records after it.
    save=desk.c.PAIR
    desk.c.PAIR=mod.PAIR
    assert b['status']=='STARTED'
    desk.checked_start(b,g,order)
    refuse(mod.place,data,order)
    for j in range(100):
        status=mod.state(order)
        if status['status']!='STARTED':break
        time.sleep(.05)
    if mode=='crash':
        assert status['status']=='HOLD'
        refuse(mod.collect,order,b['placement'])
        print('local worker nonzero: HOLD + no terminal')
    else:
        assert status['status']=='READY'
        desk.checked_start(status,g,order)
        refuse(mod.collect,order,H(b'other'))
        y=mod.collect(order,b['placement'])
        desk.checked_end(y,b,status)
        for k in ['receipt_sha256','access','spent','order','issue','began','done','exit_sha256','samples','wait_rc']:
            z=dict(y)
            z[k]=None
            if k!='receipt_sha256':
                del z['receipt_sha256']
                z['receipt_sha256']=H(pack(z))
            refuse(desk.checked_end,z,b,dict(status,receipt_sha256=z['receipt_sha256']))
        print('local detached tmux/parent waitpid → status READY → administrative receipt. 10 identity and terminal refusals')
    desk.c.PAIR=save
    import subprocess
    for j in range(50):
        live=subprocess.run(['/usr/bin/tmux','-S',str(mod.SOCKET),'has-session','-t',mod.ISSUE],capture_output=True)
        if live.returncode:break
        time.sleep(.04)
    assert live.returncode==1
    import socket,stat,errno
    path=str(mod.SOCKET)
    assert stat.S_ISSOCK(mod.SOCKET.lstat().st_mode)
    with socket.socket(socket.AF_UNIX,socket.SOCK_STREAM) as test:
        test.settimeout(2)
        refused=test.connect_ex(path)
    assert refused==errno.ECONNREFUSED
    def bound_here():
        with open('/proc/net/unix','rt',encoding='ascii',errors='replace') as lines:
            return sum(1 for line in lines if line.rstrip().endswith(' '+path))
    assert bound_here()==0
    assert b'no server running' in live.stderr or b'Connection refused' in live.stderr
    print(mode,'local retained',path,'name-only socket',mod.SOCKET.lstat().st_ino,
          'has-session rc',live.returncode,'own socket connect_ex',refused,'own kernel endpoint count',bound_here())
    refuse(mod.place,data,order)
    assert mod.SOCKET.exists()
    print('same path replay rejected without touching retained entry')
if sys.platform=='win32':
    windows()
else:
    os.environ['CUDA_VISIBLE_DEVICES']=''
    t=Path(tempfile.mkdtemp(prefix='wf7b-local-accept-',dir='/tmp'))
    for kind in ('space','ok','crash'):exercise(t/kind,kind)
print('Only synthetic local execution. No live identity, site, authority, inputs or model.')
