"""AD2 local dispatch verification. Administrative files only."""
from pathlib import Path
from hashlib import sha256
import stat

home=Path.cwd()/'cl_mainline_coord_resume_20261226'/'takeover'
new='DISPATCH_AUX_ENGINEERING_WOMD_28A'
old='ORDER_AUX_FOUR_PC_EVIDENCE_20261228'
def check(k,x,y):
    print(k,'observed=',x,'expected=',y,flush=True)
    if x!=y: raise SystemExit(2)
def read(name,h):
    p=home/name
    st=p.lstat()
    check(name+' ordinary',p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and not (getattr(st,'st_file_attributes',0)&1024),True)
    b=p.read_bytes()
    check(name,sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig')
def verify(doc,h,c):
    lines=read('CLAIMS_'+doc+'.txt',c).splitlines()
    check(doc+' verdict',lines[-1],'RESULT: PASS')
    check(doc+' draft',lines[1],'draft sha256 after fill: '+h)
    read(doc+'.md',h)
verify(new,'c09b653e3807dc70ae1e3cbdb84c9c90b8141bbf6fd7f82d559d819efde472e4','53e929b323500cb2eb1a9582db95bcf45ad298e3b788e2136b6c1caa579932ad')
verify(old,'1faa591273408be8edea34f5d06c1b822bf857abbd240630c1446e178c047bba','511d4a1248c53c7bccba2e2f62b7d679d864163fa5be6b87f6c902bb6eb60f5c')
read('OWNER_1308_20261226.txt','e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c')
request=read('records/owner_aux_matrix28.json','1acd744353c8153b761c1d742d4c60ca760dd8a7aefe7d8d1eebcbcd894df76b')
check('owner assignment','01a2ba70-318a-73c0-ba7f-b333b81d6c13' in request,True)
print('AD2 step zero: named six administrative inputs matched.')
