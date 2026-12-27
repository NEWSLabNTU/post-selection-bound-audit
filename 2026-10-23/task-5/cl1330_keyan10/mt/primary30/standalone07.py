"""Only the delegated S07 desktop grant. Does not contact a host."""
from pathlib import Path
import hashlib,json,os,sys,time
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P))
import grant139 as base
from standalone08 import evidence,read,wire,need,digest,L,M,OLD
A='dc28ebd88e3679069a7650e3253ee435fbfde376ea799193b639ddcffb218802'
R='f5c3a96392ec07de017f8b18fbb1fb8558303fd25766557360a6c3af51c1b4d8'
PKG='a870969ad2033aa715b7e4b8d2035ffbc340bd6c072553270508158f01f73079'
D=M/'order139s07'
def build():
    req=read(P/'REQUEST_S07.md',R)
    auth=read(P/'DELEGATED_139_07.txt',A)
    need(R.encode() in auth and PKG.encode() in auth and b'during_c=true' in auth,'specific decision')
    original=evidence()
    read(P/'grant_s08.json','0e92d90f7a2215ca66b902b6562234f439d1234f94325b22f750324f08e4c5eb')
    read(L/'order139s08_issue.out','f3fb3085a488b549da9803c9ba1517b3cb30848739a4a3fcd885bedd59436d4a')
    for n,h in [('env07proj','455faf25b399490949564bbe5db5515bfc9928aa0a05ac358cca04f5ee7caae4'),
                ('family07','a9e97b3db11a3e2044f3f05d1dfcad7312ae1405e5f1df2323c44e69052c3e7a')]:
        st=json.loads(read(L/('order139_'+n+'.status'),h))
        need(st[0]<=st[1] and st[2]==0 and (L/('order139_'+n+'.err')).read_bytes()==b'','administrative status')
    read(L/'order139_env07proj.out','764e0b8689430f8ff1a8fdb4e637cb6b8302421da2c4a9ac0ec58c3f6ae05dda')
    lib=json.loads(read(L/'order139_family07.out','0676337169df84bf91a71c911ab109c01f0513c2de9eb34ca9a1f8ddc3c53f49'))
    need(lib['family']=='libnss_sss' and lib['same'] is False,'limited exception')
    prior=base.files(M/'order139r2',OLD)
    now=base.files(D,PKG)
    need({k for k in set(prior)|set(now) if prior.get(k)!=now.get(k)}==
         {'wire.py','install.py','supervisor.py','worker.py','concurrent139.py','nss07.py','peer07.py','collect.py'},'delta')
    code=read(D/'nss07.py',now['nss07.py'])
    for key in ('registered_sha','current_sha'):
        value=lib[key].encode()
        need(all(value in b for b in (req,auth,code)),'single library hashes')
    read(D/'delta07.txt','622729675ef4a9771575529103e8a820f23aa9b8398b0d42fcfd5eff50e5c48b')
    read(D/'flow07.txt','666bf76d50177d07b7f7fd522dad245bac780b53caec03a46068be6a465b5f88')
    g=base.bind(D.name,PKG)
    need(g['from_ns']<=time.time_ns()<g['until_ns'] and
         all(g[k]==original[k] for k in g if k!='package'),'original schedule')
    return wire(dict(g,attempt='ORDER139S07',seed='07',recovery_request=R,recovery_owner=A,during_c=True))
if __name__=='__main__':
    op,=sys.argv[1:]
    need(op in ('check','issue'),'operation')
    raw=build()
    if op=='issue':
        p=P/'grant_s07.json'
        with p.open('xb') as f:
            need(f.write(raw)==len(raw),'write')
            f.flush()
            os.fsync(f.fileno())
        read(p,digest(raw))
    print(op,digest(raw))
