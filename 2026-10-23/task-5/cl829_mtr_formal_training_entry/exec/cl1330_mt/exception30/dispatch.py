"""Original operator invokes with -IB in a fresh process after external pin review only."""
import os,sys,hashlib,json,stat,socket
from pathlib import Path
def need(b):
    if not b:raise RuntimeError('admission')
def sha(b):return hashlib.sha256(b).hexdigest()
def run():
    root=Path(__file__).resolve().parent
    need(sys.flags.isolated and sys.dont_write_bytecode and root.name=='exception30')
    need(os.environ.get('CUDA_VISIBLE_DEVICES')=='' and sys.argv[1] in ('06','07'))
    seed,manifest_sha,authorization_sha=sys.argv[1:]
    home=Path('/home/thsxw')
    need(root==home/('MT_CL1330_'+seed)/'exception30' and root.parent.resolve()==root.parent)
    need(socket.gethostname()=={'06':'newslab-server-241','07':'newslab-server139'}[seed])
    def checked(p,h):
        need(p.resolve(strict=True)==p and p.is_file() and p.stat().st_uid==os.getuid())
        need(not p.stat().st_mode&0o022 and p.stat().st_nlink==1)
        raw=p.read_bytes()
        need(sha(raw)==h)
        return raw
    manifest=checked(root/'FILES.tsv',manifest_sha)
    rows=[line.split('\t') for line in manifest.decode().splitlines()]
    need(len(rows)==len(set(n for h,n in rows)))
    need({p.name for p in root.iterdir()}=={'FILES.tsv'}|{n for h,n in rows})
    for h,n in rows:
        need(Path(n).name==n and n.endswith('.py'))
        checked(root/n,h)
    auth=json.loads(checked(root.parent/'authority.json',authorization_sha))
    need(auth['implementation']==manifest_sha)
    need(not any(os.path.lexists(root.parent/n) for n in ('HOLD','COMMON_STOP')))
    need(os.statvfs(home).f_bavail*os.statvfs(home).f_frsize>=1024**3)
    sys.path[:0]=[str(root),str(root.parent)]
    if seed=='06':
        from exception30.cause06 import audit as action
    else:
        from exception30.recover import recover as action
    print('SEALED',seed,action(authority=auth,approved_sha=authorization_sha),flush=True)
if __name__=='__main__':
    try:run()
    except BaseException:
        print('HOLD',flush=True)
        sys.exit(1)
