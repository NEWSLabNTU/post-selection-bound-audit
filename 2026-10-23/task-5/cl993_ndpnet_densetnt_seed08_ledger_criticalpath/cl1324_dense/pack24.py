"""Build scripts for pinned site wrappers. Static code and public administrative messages only."""
from pathlib import Path
import hashlib,base64,json,sys,re
X=Path(__file__).resolve().parent
AB=X.parent/'cl1323_dense/b3'
def h(b):return hashlib.sha256(b).hexdigest()
def ident(x):return h(json.dumps(x,sort_keys=True,ensure_ascii=False,allow_nan=False).encode())
def kit():
    pins={'AB.sha256':'dc464252458fc69766e3397cb2f4cff56d9eb732f1a60d9e74ccbf35302debd6',
          'site22.py':'ab58f49469f51700a13235503ed41d339db9be2d34b32249fa9858b7fa6f3f04',
          'AB_inputs22.py':'e0f4db68ef6a8f561d0b12629912867290168413f7d84c4507031c6d5b981292'}
    files={n:(AB/n).read_bytes() for n in pins}
    assert all(h(b)==pins[n] for n,b in files.items())
    for row in files['AB.sha256'].decode().splitlines():
        sha,n=row.split('  ')
        f=(AB/'AB'/n).read_bytes()
        assert h(f)==sha and n.endswith('.py') and '..' not in n
        files['code/'+n]=f
    assert len(files)==37
    for n in ('producer24.py','entry24.py'):files[n]=(X/n).read_bytes()
    return files
def make(host,op,arg,tag,kitpin):
    files=kit()
    pins={n:h(b) for n,b in files.items()}
    assert ident(pins)==kitpin
    assert host in ('118','241') and re.fullmatch('[a-z0-9_]+',tag)
    assert op in ('observe','pair','seat','issue','publish','close','accept')
    assert op!='accept' or host=='241'
    if op=='observe':assert arg['kit']==kitpin
    if op=='publish':
        arg['binding']=ident(dict(pair=arg['pair'],public={r:v['public'] for r,v in arg['records'].items()},records=arg['pins']))
    prefix='''set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
date -Is
/usr/bin/python3 -I -B - <<'PY'
import os,sys,socket,pwd,json,hashlib,base64,shlex,subprocess
from pathlib import Path
'''
    contents={n:base64.b64encode(v).decode() for n,v in files.items()} if op=='observe' else {}
    body=r'''
source=host=='118'
assert socket.gethostname()==('newslab-118-server' if source else 'newslab-server-241')
assert pwd.getpwuid(os.getuid()).pw_name=='thsxw' and os.getuid()==1000090
role='B3-source' if source else 'B3-intake'
root=Path('/mnt/renegade/thsxw' if source else '/home/thsxw/womd_recv_v1')
assert root.resolve(strict=True)==root and root.stat().st_uid==os.getuid()
J=root/'DenseTNT_CL1312_AB'
if op=='observe':
    assert not os.path.lexists(J) and (source or not os.path.lexists(root/'densetnt_b_cl1308'))
    J.mkdir(mode=0o700)
    for n,v in payload.items():
        p=J/n
        p.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
        with p.open('xb') as f:
            f.write(base64.b64decode(v,validate=True))
            f.flush();os.fsync(f.fileno())
assert J.resolve(strict=True)==J and J.stat().st_uid==os.getuid() and J.stat().st_mode&0o777==0o700
for n,h in pins.items():
    p=J/n
    assert p.resolve(strict=True)==p and p.stat().st_uid==os.getuid() and p.stat().st_nlink==1
    assert hashlib.sha256(p.read_bytes()).hexdigest()==h
assert not any(v.name.startswith('hold24-') for v in J.iterdir())
def cmd(step):return ['/usr/bin/python3','-I','-B',str(J/'entry24.py'),step,role,raw]
if op=='seat':
    assert not os.path.lexists(J/'tmux24') and not os.path.lexists(J/'draft24')
    line='umask 077; ulimit -c 0; export CUDA_VISIBLE_DEVICES="" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1; exec '+shlex.join(cmd(op))+' </dev/null >'+str(J/'private24.log')+' 2>&1'
    subprocess.run(['/usr/bin/tmux','-S',str(J/'tmux24'),'-f','/dev/null','new-session','-d','-s','dense24','-c',str(J),line],check=True)
    op='prepared'
sys.stdout.flush()
os.execv('/usr/bin/python3',cmd(op))
PY
date -Is
'''
    blob=prefix+'host,op,pins,payload,raw='+repr((host,op,pins,contents,json.dumps(arg,separators=(',',':'))))+'\n'+body
    path=X/(tag+host+'.sh')
    with path.open('xb') as f:f.write(blob.encode())
    print(path,h(path.read_bytes()))
if __name__=='__main__':
    if len(sys.argv)==1:
        pins={n:h(b) for n,b in kit().items()}
        print(ident(pins))
        with (X/'KIT24.json').open('xb') as f:f.write(json.dumps(pins,ensure_ascii=False,sort_keys=True).encode())
    else:
        host,op,tag,pin=sys.argv[1:]
        make(host,op,json.loads((X/(tag+host+'.json')).read_bytes()),tag,pin)
