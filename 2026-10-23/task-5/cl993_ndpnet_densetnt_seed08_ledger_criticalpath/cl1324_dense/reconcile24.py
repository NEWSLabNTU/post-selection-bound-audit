"""PC assembly from authenticated original administrative bytes. No networking.
Without a specific disposition and review this only computes the input fingerprint."""
from pathlib import Path
import hashlib,json,sys
X=Path(__file__).resolve().parent
T=X.parents[1]
S=T/'cl131_post_seed2_tools/phase_b/ssh_log'
def sha(b):return hashlib.sha256(b).hexdigest()
def checked(f,h):
    b=f.read_bytes()
    assert sha(b)==h
    return b
def ident(x):return sha(json.dumps(x,sort_keys=True,ensure_ascii=False,allow_nan=False).encode())
assert __debug__
kit=json.loads(checked(X/'KIT24.json','226815e53afcc73f20b171b9be0e05a497e851afe078311e4958c9bce7835e0a'))
extra=json.loads(checked(X/'r3/delta.json','8aed28cd8d8b53b8a8e1f00b6db9bae2ec6e14be0673763ec897e1d5c065dc78'))
orig={}
pins={'B3-source':'06a1d30f78f20a791188cc2063601bb9479197f3345d179095f5965686b64879',
      'B3-intake':'22c1e20ff56b924c2aa373af98b59fabf3cbf2cc6ff0a7328249a6d49ab16a5a'}
for f,h in ((X.parent/'n0_entry/records/cl1324_r3close','217d46b581875f50a67cb7f0cacaf0fc95844217ebb784287c8d2085b79bb9c5'),
            (S/'9689_10.4.42.241/stdout.txt','da4535d5d50eafac0eeb6e2f626d35fd19b821911c64e7d6374e10b4c73111c1')):
    [o]=[json.loads(k[8:]) for k in checked(f,h).splitlines() if k.startswith(b'ADMIN24 ')]
    r=o['role']
    assert o['pin']==pins[r]==ident(o['receipt'])
    orig[r]=o['receipt']
assert set(orig)==set(pins)
errdir=S/'9690_10.4.42.241'
err=checked(errdir/'stdout.txt','cae60b07aa372cf5b825c31231b5fb84556e19f74a799082a39fec317ec4d9ef')
meta=json.loads(checked(errdir/'meta.json','6485d93d9ef8c8f75bdf66515b2d2faa47cba8b1293bd3ce4d2d603e201dc7f1'))
assert meta['rc']==1 and meta['stdout_sha256']==sha(err)
assert meta['request_sha256']=='192699158a9f272991496f036b5ba9a6f69209129d97ec211b07d8ae8db975ec'
[fault]=[k[5:] for k in err.splitlines() if k.startswith(b'HOLD {')]
assert json.loads(fault)['op']=='accept'
doc={'kit':kit,'extra':extra,'fault':sha(fault),'records':orig,'pins':pins,'failed_request':meta['request_sha256']}
print('input',ident(doc),'fault',sha(fault))
if len(sys.argv)==1:sys.exit(0)
owner,review=sys.argv[1:]
for v in (owner,review):
    assert len(v)==64 and bytes.fromhex(v).hex()==v
    assert any(sha(p.read_bytes())==v for p in [*(T/'cl1324_keyan10').glob('*.txt'),*(T/'cl1324_keyan10/work').glob('*.txt')])
head='''set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
date -Is
/usr/bin/python3 -I -B - <<'PY'
import sys,hashlib,os,stat,socket,time,json,pwd
from pathlib import Path
'''
body=r'''
assert __debug__ and socket.gethostname()=='newslab-server-241'
assert os.getuid()==1000090 and pwd.getpwuid(os.getuid()).pw_name=='thsxw'
J=Path('/home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB')
D=J/'admit24r3'
def read(p):
    st=p.lstat()
    assert p.resolve(strict=True)==p and st.st_uid==os.getuid() and stat.S_ISREG(st.st_mode) and st.st_nlink==1
    return p.read_bytes()
for p in (J,D):
    assert p.resolve(strict=True)==p and p.stat().st_uid==os.getuid() and stat.S_IMODE(p.stat().st_mode)==0o700
for root,parts in ((J,doc['kit']),(D,doc['extra'])):
    for n,h in parts.items():assert hashlib.sha256(read(root/n)).hexdigest()==h
sys.path[:0]=[str(J),str(J/'code')]
import site22 as site,binding14 as hand
from registry_ab import A,I,B,prior,folder,write_once
from profile13 import ident
site.local_role(I)
assert ident(doc)==pin
assert {p.name for p in D.iterdir() if p.name.startswith('fault-')}=={'fault-accept'}
assert hashlib.sha256(read(D/'fault-accept')).hexdigest()==doc['fault']
assert (D/'outer.exited').is_dir() and read(D/'outer.rc').split()[0]==b'0'
names=set(os.listdir(J))
assert not any(n.startswith(('hold24-',hand.prefix(B),'B4-')) for n in names)
assert not names.intersection(('DenseTNT-CL1312-B4','DenseTNT-LAB-A-accepted','draft24','summary24','prepared24','go24','authorized24','halt24','DenseTNT-LAB-B3-intake-failure','DenseTNT-LAB-B3-intake-fault'))
fd=os.open(J,os.O_RDONLY|os.O_NOFOLLOW|os.O_DIRECTORY)
try:
    u=prior(fd,'pair24')
    assert ident(u)=='2d34336151a2aeb1d07c7329765a059fdf9c43d124021c9a37137c3e18469d6d'
    pair=u['pair']
    assert ident(pair)=='a59295af704e99fd7f3d0b16ad7b0cf27c182ce315e209fc84c667aebd14f200'
    assert time.time()<pair['expiry']
    both=doc['records']
    assert set(both)=={A,I} and {k:ident(x) for k,x in both.items()}==doc['pins']
    assert prior(fd,'closed24')==both[I]==hand.closed(fd,I,pair,prior(fd,hand.prefix(I)+'outer20'))
    write_once(fd,'resolution24-once',dict(input=pin,prior_fault=doc['fault'],owner=owner,review=review,when=time.time_ns()))
    result=site.accept241(str(J),folder(fd),pair,both,doc['pins'])
    assert ident(prior(fd,'DenseTNT-LAB-A-accepted'))==result
    print('ACCEPTED',result,'resolution',ident(prior(fd,'resolution24-once')))
finally:os.close(fd)
PY
date -Is
'''
out=X/'reconcile24.sh'
with out.open('xb') as f:f.write((head+'owner,review,pin,doc='+repr((owner,review,ident(doc),doc))+'\n'+body).encode())
print(out,sha(out.read_bytes()))
