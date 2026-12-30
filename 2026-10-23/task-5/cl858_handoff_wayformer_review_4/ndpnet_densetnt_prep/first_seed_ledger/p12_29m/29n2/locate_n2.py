"""Unsent fixed administrative locator. Never opens any of the nine members."""
import os,sys,stat
from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
HOME=Path('/home/thsxw')
T1=HOME/'cl1330_ndp_t1_NDPNet-CL1330-T1-a01/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
STORE=HOME/'womd_recv_v1/ndpnet'
REF=T1/'ledger_refs.json'
STAMP=STORE/'LANDED_CL1169.json'

def require(good,why):
    if not good:raise ValueError(why)

def metadata(path):
    s=path.lstat()
    require(stat.S_ISREG(s.st_mode) and path.resolve(strict=True)==path,'not-regular')
    return s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns

def administrative(path):
    require(path in (REF,STAMP),'not-admin')
    before=metadata(path)
    require(0<before[2]<=1024*1024,'admin-size')
    fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW)
    with os.fdopen(fd,'rb') as f:
        s=os.fstat(f.fileno())
        require((s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns)==before,'admin-change')
        b=f.read(before[2]+1)
    require(len(b)==before[2] and metadata(path)==before,'admin-change')
    return b

def roles(inputs,entries):
    result={k:(Path(inputs[k]),None) for k in ('native','cache','features')}
    for t in entries:
        tag=str(t['seed'])
        result['manifest/'+tag]=(STORE/t['manifest'],t['manifest_bytes'])
        result['stream/'+tag]=(STORE/t['file'],t['bytes'])
    return result

def validate(index,observe):
    require(len(index)==9,'member-count')
    seen=set()
    for key,(path,size) in index.items():
        dev,ino,n,_=observe(path)
        require(n>0 and (size is None or n==size),'member-size')
        require((dev,ino) not in seen,'member-alias')
        seen.add((dev,ino))
    return len(seen)

def load():
    for k,h in [('reference_n','a17fc007a8871ec9b896c715abce386b74396f8e6d984fee74f545ffdd6fafa0'),
                ('pair_n2','5ff22d480f47b4e401c5824cfb3da12a5e246adba3f615f4d7970f76bf1771c0'),
                ('landing_pin','57dbcf4a6dc09b42f7492371865e40396555106f24d7838f941c826e64fcd76c')]:
        require(k not in sys.modules and sha256((D/(k+'.py')).read_bytes()).hexdigest()==h,'code')
    sys.path.insert(0,str(D))
    from reference_n import REFERENCE
    from pair_n2 import pair
    from landing_pin import PIN
    return REFERENCE,pair,PIN

def main():
    require(sys.flags.isolated and sys.dont_write_bytecode and len(sys.argv)==1,'arguments')
    ref,pair,h=load()
    _,entries=pair(administrative(REF),administrative(STAMP),h,ref)
    validate(roles(ref['INPUTS'],entries),metadata)
    print('ADMIN_PAIR_AND_METADATA_ONLY')

if __name__=='__main__':
    try:main()
    except Exception as err:
        print('STOP',type(err).__name__)
        sys.exit(1)
