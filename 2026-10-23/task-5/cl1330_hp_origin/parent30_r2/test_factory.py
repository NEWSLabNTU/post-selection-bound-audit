"""Local synthetic handshake only. Never import/execute site_bootstrap or ho_label."""
from pathlib import Path
import tempfile,sys,os,shutil,subprocess
from types import SimpleNamespace as NS

if len(sys.argv)>1:
    sys.path.insert(0,sys.argv[1])
    import custody30 as z
    try:client=z.current()
    except RuntimeError:
        assert sys.argv[2] in ('peer','pin','keys')
        sys.exit(0)
    assert sys.argv[2] in ('normal','used')
    import site_entry as s
    t=client.authorized_order()
    try:client.claim_unused_once(s.QUOTA,t)
    except RuntimeError:assert sys.argv[2]=='used'
    else:assert sys.argv[2]=='normal'
    try:z.current()
    except RuntimeError:pass
    else:raise AssertionError('second factory')
    assert 'ho_label' not in sys.modules and 'site_bootstrap' not in sys.modules
    sys.exit(0)

D=Path(__file__).resolve().parent
R=D.parent/'ac2'
K=D.parents[1]/'cl1330_keyan10/q6'
sys.path[:0]=[str(D),str(R),str(K)]
import desk_link as dl,site_entry as s,q6
from custody30.channel import H,C,birth,pair,recv,send
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey as Key
from cryptography.hazmat.primitives.serialization import Encoding,PublicFormat
def pub(k):return k.public_key().public_bytes(Encoding.Raw,PublicFormat.Raw).hex()
def handshake(case):
    owner=Key.generate()
    counter=Key.generate()
    with tempfile.TemporaryDirectory() as td:
        pkg=Path(td)/'custody30'
        shutil.copytree(D/'custody30',pkg)
        assert not (pkg/'peer.json').exists()
        fd=os.memfd_create('synthetic')
        os.write(fd,b'invented')
        os.lseek(fd,0,0)
        anchor=dict(receiver=dl.RECEIVER,bundle=dl.BUNDLE,pid=os.getpid(),uid=os.getuid(),birth=birth(os.getpid()),
                    owner=pub(owner),counter=pub(counter),input_fd=fd,input_sha256=H(b'invented'))
        if case=='peer':anchor['pid']+=1
        if case=='pin':anchor['receiver']=H(b'wrong')
        if case=='keys':anchor['owner']=anchor['counter']
        p=pkg/'peer.json'
        p.write_bytes(C(anchor))
        p.chmod(0o400)
        pkg.chmod(0o500)
        a,b=pair()
        a.settimeout(10)
        try:
            proc=subprocess.Popen([sys.executable,'-IB',str(Path(__file__).resolve()),td,case],
                stdin=b,pass_fds=(fd,),cwd=R)
            b.close()
            who=(proc.pid,os.getuid())
            if case not in ('peer','pin'):
                d=H(b'synthetic')
                plan=q6.Plan(d,d,d,'/mock/leaf','/mock/root/WRITE_RECEIPT.json',('/mock/root',),s.EXTENDED)
                start='synthetic-only'
                t=NS(identity=d,independent_run=d,ev='/mock_launch/20260101T010101',plan=plan,branch='C',
                     run_fields=dict(release_sha256=d,shared_log_start_line_sha256=H(start.encode())),
                     before=b'invented',after=b'invented-after',original_config=b'x'*120000,
                     start=start,manifest=R.with_suffix('.tsv').read_bytes(),bundle=dl.BUNDLE,
                     signatures=[owner.sign(b'not a ticket'),owner.sign(b'not a ticket')])
                def answer(name,res):
                    n,k,x=recv(a,who)
                    assert k==name
                    send(a,[n,k,res])
                answer('order',dl.pack(t))
                if case!='keys':
                    answer('authority',True)
                    answer('slot',dict(quota=s.QUOTA,run=d,identity=d,line=H(start.encode()),first_closed=True,
                        only_this_start=True,slot_exclusive=True,evaluations=int(case=='used'),operations=0,
                        unknown=0,other_issuances=0))
            assert proc.wait(timeout=10)==0
        finally:
            a.close()
            b.close()
            os.close(fd)
            pkg.chmod(0o700)
        print('factory synthetic',case,'PASS')
for case in ('normal','peer','pin','keys','used'):handshake(case)
a,b=pair()
with a,b:
    send(a,{'fake':1})
    try:recv(b,(os.getpid()+1,os.getuid()))
    except RuntimeError:pass
    else:raise AssertionError('accepted other peer')
print('SCM credentials mismatch rejected; no reader, live db, launch or registration')
