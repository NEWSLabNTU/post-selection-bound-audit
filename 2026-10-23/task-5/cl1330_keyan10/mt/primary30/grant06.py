"""PC scheduling input for the single approved 06 parent, without any transport."""
import hashlib,json,os,re,sys,time
from datetime import datetime
from pathlib import Path
P=Path(__file__).resolve().parent
T=P.parents[2]
S=T/'cl131_post_seed2_tools/phase_b/ssh_log'
A=T/'cl829_mtr_formal_training_entry/exec/cl1330_mt/orderhigh'
def require(ok,label):
    if not ok:raise ValueError(label)
def H(raw):return hashlib.sha256(raw).hexdigest()
def check(path,sha):
    b=path.read_bytes()
    require(H(b)==sha,path.name)
    return b
if __name__=='__main__':
    pkg,=sys.argv[1:]
    require(re.fullmatch('[0-9a-f]{64}',pkg),'FILES digest')
    entries={}
    for line in check(A/'FILES',pkg).decode('ascii').splitlines():
        sha,f=line.split('  ')
        require(Path(f).name==f and f not in entries,'member')
        check(A/f,sha)
        entries[f]=sha
    for f in ['ORDER_HIGH.md','OWNER_ORDER_HIGH.md']:
        check(P/f,entries[f])
    for f in ['supervisor.py','worker.py','highest_order.py','original.py','construct06.py','verify_order.py','verify_ordercert.py','budget30.py','cpu30.py']:
        require(f in entries,f)
    require(entries['OWNER_ORDER_HIGH.md']=='cbb2d4af1b3b9fc1ffedebf3adc8f334366c72a0b473f23607e683e6d9bfd06b','reply')
    require(entries['ORDER_HIGH.md']=='e3216f88cb7dfcb873d9c3f1eceb885f61eb1e10dc7e80fb789e5b7882ea2d1e','scope')
    a=check(S/'10287_10.4.42.241/stdout.txt','f5edbe6a3d7be75cb60e79508901fe1ff9f4a01d178ae631a42348b4e5783841').decode().splitlines()
    b=check(S/'10288_10.4.42.241/stdout.txt','bfb0803f49ef9c98460cdf77659f6d56738ea745a8e10cd52617d4a0950d0c2c').decode().splitlines()
    require('MT_CL1330_ORDER_HIGH_06 False' in a and 'MT_CL1330_ORDER_HIGH_06_code False' in a,'original observation')
    require('SEALED 06 c2619323bacfac3f697c637ffc86673c16ad6bc3177e6cc6605f3a3447568908' in b,'source seal')
    lo=int(datetime.fromisoformat(a[0]).timestamp())*10**9
    hi=int(datetime.fromisoformat('2026-12-22T00:29:44+08:00').timestamp())*10**9
    require(hi-lo==86400*10**9 and lo<=time.time_ns()<hi,'window')
    result=dict(seed='06',package=pkg,verdict='PASS',from_ns=lo,until_ns=hi,k6_active=True,other_ram_bytes=0,other_gpu_mib=0)
    out=P/'grant06.json'
    raw=(json.dumps(result,sort_keys=True,separators=(',',':'))+'\n').encode()
    with out.open('xb') as f:
        require(f.write(raw)==len(raw),'write')
        f.flush()
        os.fsync(f.fileno())
    print('files',len(entries),'order06',check(out,H(raw)).decode().strip())
    print('sha256',H(raw))
