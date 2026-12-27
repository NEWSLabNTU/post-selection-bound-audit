"""Synthetic only. Never calls the SSH wrapper, real station path, or viewer."""
import hashlib, io, json, re, stat, sys
from pathlib import Path
from types import SimpleNamespace
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
import row241 as r

BASE=b'I4_SMINUS DenseTNT all Sdonor|F0 diff=-7.1250e-05 A95=-2.00,4.500 SIM95=NA'
Q=b'I4_Q DenseTNT all n=5858 W1=unread'
OWN=BASE.replace(b' all ',b' own ')
def fixture(row=BASE,q=Q):
    lines=[OWN,b'I4_Q DenseTNT own n=10 ignored',q,b'I4_Q DenseTNT all n=5858 B=unread',row]
    b=b'\n'.join(lines)+b'\n'
    return b+b'x'*(16936-len(b))+b'\n'
def sha(b):
    return hashlib.sha256(b).hexdigest()

def test():
    def ck(k,got,want):
        print(k,'observed',got,'expected',want,flush=True)
        if got!=want:raise SystemExit(5)
    def reason(fun):
        try:
            fun()
            return 'accept'
        except r.Closed as exc:
            return str(exc)
    raw=fixture()
    ck('length',len(raw),16937)
    ck('exact_fields',r.extract(raw,sha(raw))==b'diff=-7.1250e-05 A95=-2.00,4.500',True)
    ck('missing_mark',r.extract(fixture(BASE.replace(b'-2.00,4.500',b'NA')),
        sha(fixture(BASE.replace(b'-2.00,4.500',b'NA')))).endswith(b'A95=NA'),True)
    for tag,data,want in [
       ('own_only',fixture(OWN),'count'),
       ('twice',fixture(BASE+b'\n'+BASE),'count'),
       ('prefix_conflict',fixture(BASE+b'\n'+BASE.replace(b'|F0',b'|F1')),'count'),
       ('wrong_arm',fixture(BASE.replace(b'|F0',b'|F1')),'format'),
       ('suffix',fixture(BASE+b' extra'),'format'),
       ('malformed',fixture(BASE.replace(b'A95=',b'A95=oops')),'format'),
       ('wrong_support',fixture(q=Q.replace(b'5858',b'5857')),'support'),
       ('long_count',fixture(q=Q.replace(b'5858',b'58580')),'support'),
       ('missing_support',raw.replace(b'I4_Q DenseTNT all',b'I4_Q DenseTNT own'),'support'),
       ('short',raw[:-1],'length')]:
        ck(tag,reason(lambda:r.extract(data,sha(data))),want)
    ck('digest_before_parse',reason(lambda:r.extract(fixture(OWN),sha(raw))),'identity')
    st=dict(st_mode=stat.S_IFREG|0o600,st_size=16937,st_uid=5,st_nlink=1,
            st_dev=1,st_ino=2,st_mtime_ns=3,st_ctime_ns=4)
    ck('identity_tuple',r.inspect_meta(SimpleNamespace(**st),5),(1,2,3,4))
    for tag,field,val in [('mode','st_mode',stat.S_IFREG|0o640),('owner','st_uid',6),
           ('type','st_mode',stat.S_IFLNK|0o600),('links','st_nlink',2),('size','st_size',16938)]:
        ck(tag,reason(lambda:r.inspect_meta(SimpleNamespace(**{**st,field:val}),5)),'metadata')
    # Test one descriptor, one read. No real open/stat, no live file path lookup.
    calls=[]
    class Memory(io.BytesIO):
        def read(self,n):
            calls.append(('read',n))
            return super().read(n)
        def fileno(self):return 12
    class Fake:
        O_RDONLY,O_NOFOLLOW,O_CLOEXEC,O_NONBLOCK=0,1,2,4
        path=SimpleNamespace(realpath=lambda x:x)
        def geteuid(self):return 5
        def stat(self,path,follow_symlinks):return SimpleNamespace(**st)
        def open(self,path,flags):
            calls.append(('open',flags))
            return 12
        def fdopen(self,fd,mode):return Memory(raw)
        def fstat(self,fd):return SimpleNamespace(**st)
    r.os=Fake()
    r.FILE_SHA=sha(raw)
    ck('mock_once',r.once()==b'diff=-7.1250e-05 A95=-2.00,4.500',True)
    ck('open_read',calls,[('open',7),('read',16938)])
    r.os.fstat=lambda fd:SimpleNamespace(**{**st,'st_ino':9})
    ck('moved',reason(r.once),'binding')
    ck('no_second_read',sum(k=='read' for k,n in calls),1)
    body=(D/'request.sh.in').read_bytes()
    ck('source_exact',body.split(b"<<'PY_OWNER'\n")[1].split(b"\nsys.exit(main(")[0].rstrip()==(D/'row241.py').read_bytes().rstrip(),True)
    ck('single_slot',body.count(b'__PUBLIC_DER_HEX__'),1)
    ck('first',body.startswith(b'nvidia-smi --help '),True)
    ck('danger',bool(re.search(rb'\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|rm)\b',body)),False)
    print('PASS in-memory checks')
def envelope():
    # Windows OpenSSL uses an explicitly synthetic public key file in lieu of a POSIX inherited fd.
    pub=D/'records/fixture_public.der'
    row=r.extract(fixture(),sha(fixture()))
    cipher=r.encrypt(r'C:\Program Files\Git\usr\bin\openssl.exe',str(pub),row,{})
    print('DONOR_V1 OK rows=1 sha_match=yes box='+cipher.hex())
if __name__=='__main__':
    if sys.argv[1:]==['--fixture-only']:test()
    elif sys.argv[1:]==['--fixture-box']:envelope()
    else:raise SystemExit(2)
