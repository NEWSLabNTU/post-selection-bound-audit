set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IB - <<'ADMIN_T1'
args=('241', '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1', '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python', '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8', {'AB.sha256': 'dc464252458fc69766e3397cb2f4cff56d9eb732f1a60d9e74ccbf35302debd6', 'AB_inputs22.py': 'e0f4db68ef6a8f561d0b12629912867290168413f7d84c4507031c6d5b981292', 'code/binding14.py': '9cfcd079be015ff97795220c03e40fbba371dcc2a4057078064ebce23d3ebaa7', 'code/bridge/admission.py': '82d759cadb365d07d2d09c7d5037902a4354fa6f73319a66690203570a0dfa46', 'code/bridge/anchors22.py': '3557cd679d76de6b6e1f08c8b6f524d5c7f2527f324f6cfa3525b1ff29d0d8b3', 'code/bridge/channel.py': 'aeac180263aadd614aa2b5d3f227f3efcaa9b5630525c3c250ec84f3f29fef89', 'code/bridge/controller.py': '14fc3671093c6df04b74b88115990542005daeca1358e4cf802bc67863e9b0c3', 'code/bridge/downstream.py': 'deb77c63bf49c364a755ec4d510fdfe2190b64ccbdc510695a9db9765b3900b5', 'code/bridge/lineage22.py': '299398b0c25b1a2fb08f7cc42291fe8f2e505da0897acb77821586bb70242472', 'code/bridge/open22.py': '4753c0f470f4b8aedddfc33b8545934dcf6e3d7ca24742368791e419e2a3149d', 'code/bridge/origin.py': '2873e3a08ccb307328e2b990359eb58d81da197db349fa3c692d9153d8d01cdc', 'code/bridge/origin23.py': '4826b66c027907d26ef7bb26ac709af82f455d1596e3070c7df6647cc0745276', 'code/bridge/plan07.py': 'c632f934654941521dd3d8ba9ffeac75cffaeb92bf567501da73d164a97fcd59', 'code/bridge/reader.py': 'ec58a42e842a779864bcb555623e467d5ec3ad5befd86d060495182b99f5e277', 'code/bridge/routes.py': '8a381b48b0247744ca58ea540821832af25b4cdc05c60e15caba1e43f42c4614', 'code/bridge/source22.py': 'cc97a152a1452ad7185150053150ef6f2e57b68b2476e9023abd9241a3dc9b71', 'code/bridge/transfer.py': 'c6f495a0544599765f84f6566cd7a3ea15f15c0362549d9ce944a3e08b9e15d4', 'code/capacity_ab.py': 'beef9335b30356e96ff9678ce1bdef90dc8cd9ad0623b6b19d85f2929a6cd34d', 'code/cl1306_keyan10/dense/b12.py': '77782cd9c89bc153ab6e7001336997184daa9f86c966315fb1a6b7dc45992411', 'code/cl1306_keyan10/dense/b3.py': 'bbbc584f310ec84c2f025b97e9f5d1b8d4a40c9bb3b30f402e211c5a734d0878', 'code/cl1306_keyan10/dense/receive.py': '853657b23a442e9c8e44accf237057177c944f708aad89343103764a6a77c649', 'code/cl1306_keyan10/dense/storage.py': '6e2fa831e03899bc2ac5ee53cb49c222f12d961cf3cc83685a300a9f6cd536c8', 'code/cl1306_keyan10/dense/stream.py': 'd62f44af4ae979e129f93975d45523364a1d1f66a58995907a180e4d7a50d666', 'code/dense_drive.py': '45fb2e3ad09c573c60ccde3b24ea9bc5cc0ded7241dfce24c220aaed2025cccf', 'code/entry_ab.py': '285d79b3f3dcab6d677ca0f28ac0d724a2d50e1d45223771d245a06e39b261cc', 'code/operator_ab.py': '59b35df75e7211dbc97c084b7d82c5a30a2749a9728add1fa79e90156dc11850', 'code/pair_admin.py': '6623965e790a04c4dc97a8d3558da4b0df88bcad2905030cea54c2468afc3a74', 'code/parent14.py': '996205095f028398ef984d3320423db53b97d53144caad49379a70071994607a', 'code/primitives.py': 'dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb', 'code/profile13.py': '7e2a62c21d3559ee6a1bf79651bfa61d341d7b6cfcf745dff5cdf6e67812e2e7', 'code/r9_input.py': 'f1f19dbf0a33db89cd7f1d5eeb80161b122938149b7c5f2b7e4d281552782bb1', 'code/registry_ab.py': '6dc180509351f897b320e4c61f011b11602f27858684b83b1cb25032ad3f285c', 'code/sealed.py': 'f980ac9584bff4c93a1bb6a5872a42f582503f3c6681aa747589ec10766edf93', 'code/shared_actions.py': '36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a', 'code/site_parent.py': '8f51f7cd34c4073757eed7ae18b169c1cf2e4b5d31fe82ebe45e94b52ac09df7', 'code/vault.py': '77861ee14def26a0a3111f4598248f4af94592f70d7134edeecebd1ed23f56e1', 'entry24.py': '3e140845d7cff35f3100ce026040c6190499059e07e641bfc909bd0acc4082c9', 'producer24.py': '7242eda45994d4294153e4e87331638d7701b1af53291f77806ea5ff301233ac', 'site22.py': 'ab58f49469f51700a13235503ed41d339db9be2d34b32249fa9858b7fa6f3f04'}, {'cryptography/__init__.py': 'a99f7ff7ac49f1abbe00a91d9362aaeb444a37bcc66a29bff1863fac0cb7fd06', 'cryptography/hazmat/bindings/_openssl.abi3.so': '16796d8efa823abedf5cbb00d251605941534ec45516a3c5057394e64747e576', 'cryptography/hazmat/primitives/asymmetric/ed25519.py': '438d9fd42a6796df544d27e1dbd4fcc5c74482235a896af65a2737b0bfde2679', 'cryptography/hazmat/primitives/asymmetric/x25519.py': 'fa76da1a5813d6cb9f3bd21cfaeaf0283aa5f036b453718bea164920ca878157', 'cryptography/hazmat/primitives/ciphers/aead.py': '78acd51f699ffb968549a04e1bd26724001ded70677fdc38047d94bb6653d35c', '_cffi_backend.cpython-310-x86_64-linux-gnu.so': '1e3dcc3e5f0e3f2d9a897c1dff1ddfbac26d50e7fdd7f88b16bdf57a0101a214'}, ('j1', 'a02'))

import ctypes,errno,hashlib,importlib.util,json,os,pwd,shutil,socket,stat,subprocess,sys,sysconfig,time
from pathlib import Path
h,target,py,ph,kit,pins,roles=args
def require(ok):
    if not ok:raise ValueError('T1 admin hold')
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
name=socket.gethostname()
require(name=={'118':'newslab-118-server','241':'newslab-server-241'}[h])
require(os.getuid()==os.geteuid()==1000090 and pwd.getpwuid(os.getuid()).pw_name=='thsxw')
require(sys.flags.isolated and sys.dont_write_bytecode and __debug__ and sys.executable==py)
require(digest(Path(py).resolve(strict=True))==ph and sysconfig.get_config_var('SOABI')=='cpython-310-x86_64-linux-gnu')
tmux=Path('/usr/bin/tmux')
require(tmux.is_file() and os.access(tmux,os.X_OK))
base=Path(target).parent
ab=base/'DenseTNT_CL1312_AB'
for f in (base,ab):
    st=f.lstat()
    require(stat.S_ISDIR(st.st_mode) and f.resolve(strict=True)==f and st.st_uid==os.getuid())
require(stat.S_IMODE(ab.stat().st_mode)==0o700)
for n,hx in kit.items():
    f=ab/n
    st=f.lstat()
    require(stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==os.getuid() and
            f.resolve(strict=True)==f and digest(f)==hx)
for n,hx in pins.items():
    f=Path('/usr/lib/python3/dist-packages')/n
    require(f.resolve(strict=True)==f and digest(f)==hx)
np=Path(importlib.util.find_spec('numpy').origin).resolve(strict=True)
require(digest(np)=='6ae17b070c0f70a8e3cad89a510a256942e5a1f37ea5feb120cec167ed2a6236')
require(digest(np.parent/'_core/_multiarray_umath.cpython-310-x86_64-linux-gnu.so')==
        'c634eaf05367af02b815cf3d2020fbeee9b47426af1fe26cf3189e4798932dc5')
def volume():
    dev,fs,opts=subprocess.check_output(['findmnt','-no','SOURCE,FSTYPE,OPTIONS','-T',str(base)],text=True).split()
    mount=(dev=={'241':'/dev/sdb1','118':'/dev/nvme1n1p1'}[h] and fs=='ext4' and 'quota' not in opts
           and 'rw' in opts.split(',') and os.access(base,os.W_OK|os.X_OK) and base.stat().st_dev==os.stat(dev).st_rdev)
    result=[]
    if mount:
        lib=ctypes.CDLL(None,use_errno=True)
        for kind,who in enumerate((os.getuid(),os.getgid())):
            ctypes.set_errno(0)
            rc=lib.quotactl((0x800007<<8)|kind,dev.encode(),who,ctypes.create_string_buffer(256))
            result.append([rc,errno.errorcode.get(ctypes.get_errno()) if rc else 'active'])
    v=os.statvfs(base)
    return dict(device=dev,fs=fs,mount=mount,own_quota=result,net_known=mount and result==[[-1,'ESRCH']]*2,
                available=v.f_bavail*v.f_frsize,inodes=v.f_favail,block=v.f_frsize)
def mem():
    m={k:int(v.split()[0])*1024 for k,v in (l.split(':',1) for l in Path('/proc/meminfo').read_text().splitlines())}
    free=m['MemAvailable']
    root=Path('/sys/fs/cgroup')
    v2=[l[4:] for l in Path('/proc/self/cgroup').read_text().splitlines() if l.startswith('0::/')]
    limits=[]
    if len(v2)==1:
        cur=root/v2[0]
        require(cur.resolve(strict=True)==cur and (cur==root or root in cur.parents))
        while True:
            vals={}
            for key in ('memory.max','memory.high','cpu.max'):
                try:val=(cur/key).read_text().strip()
                except FileNotFoundError:
                    vals[key]=None
                    if h=='241':
                        require(cur==root or (key=='cpu.max' and 'cpu' not in (cur.parent/'cgroup.subtree_control').read_text().split()))
                    continue
                vals[key]=val
                if key!='cpu.max' and val!='max':
                    vals['current']=int((cur/'memory.current').read_text())
                    free=min(free,int(val)-vals['current'])
            limits.append(vals)
            if cur==root:break
            cur=cur.parent
    return dict(available=m['MemAvailable'],effective=free,limits=limits,swap=m['SwapTotal'],
                overcommit=Path('/proc/sys/vm/overcommit_memory').read_text().strip())
boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip()
def process(role):
    pid,tick,cpu={'j1':(502502,43314870,1),'a02':(457032,40006568,23)}[role]
    proc=Path('/proc')/str(pid)
    def same():
        v=(proc/'stat').read_bytes().rsplit(b')',1)[1].split()
        return int(v[19])==tick and v[0] not in (b'X',b'Z')
    unknown=dict(confirmed=False,pid=pid)
    try:
        if boot!='a11acd87-d3ec-4314-b818-3d5377592b66' or not same():return unknown
        d={k:v.split() for k,v in (s.split(':',1) for s in (proc/'status').read_text().splitlines() if ':' in s)}
        if set(map(int,d['Uid']))!={os.getuid()} or os.sched_getaffinity(pid)!={cpu}:return unknown
        sizes={k:int(d[k][0])*1024 for k in ('VmHWM','VmRSS','RssAnon','VmSwap') if d[k][1]=='kB'}
        if not same() or not 0<=sizes['RssAnon']<=sizes['VmRSS']<=sizes['VmHWM'] or sizes['VmSwap']:return unknown
        return dict(confirmed=True,pid=pid,tick=tick,cpu=cpu,at_ns=time.time_ns(),**sizes)
    except (OSError,KeyError,IndexError,ValueError):return unknown
vol=volume()
rows=[list(map(int,s.split())) for s in subprocess.check_output(['/usr/bin/vmstat','1','4'],text=True,timeout=12).splitlines()[-3:]]
require(len(rows)==3)
cpu=sorted(os.sched_getaffinity(0))
at=time.time_ns()
other={r:process(r) for r in roles}
memory=mem()
end=time.time_ns()
print('PRE_U',json.dumps(dict(host=h,name=name,boot=boot,begin_ns=at,end_ns=end,
    cpus=cpu,vmstat=rows,load=os.getloadavg(),mem=memory,volume=vol,occupants=other,
    journal=[ab.stat().st_dev,ab.stat().st_ino],kit_count=len(kit),python_sha=ph,
    target_present=os.path.lexists(target),register_count=sum(n.startswith('DenseTNT-CL1330-T1') for n in os.listdir(ab))),
    sort_keys=True,allow_nan=False))

ADMIN_T1
