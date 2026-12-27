"""PC packaging only. Read frozen sources as bytes, never import an entrant."""
from pathlib import Path
import base64,hashlib,json,difflib
D=Path(__file__).resolve().parent
T=D.parents[1]
C=D.parent/'cl1322_dense'
K=T/'cl1322_keyan10'
def sha(x):return hashlib.sha256(x).hexdigest()
def encode(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def take(f,h):
    b=f.read_bytes()
    if sha(b)!=h:raise ValueError(f)
    return b
def source(path,h):
    root=C/path/'package'
    raw=take(root/'MANIFEST.B1',h)
    return {'MANIFEST.B1':raw,**{n:take(root/n,d) for n,d in json.loads(raw).items()}}
def write(p,b):
    p=D/p
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_bytes(b)
m7='67ba0ed5a0d61e471e62ff42f76d44d82b018918fbf86a39e4bd3b02b0de9c50'
mb='1f27e9626f6ec97b43a90ad90ccb8b763c67ad8541c4cdf43fdecb2f36940c66'
auth={
T/'cl1323_keyan10/OWNER_CL1323.txt':'68e35102bbe03686a1a1f65547908ad7f3c674613713f0a3be27f6d5cc38c3a0',
K/'OWNER_EXECUTE.txt':'59f44d8f23029c5a1b7e4dc876127e7541fbab480593bdd1fedf51b8371403cf',
K/'REQUEST_CL1322_r3.md':'62ffa66cb62323a4c1b61ae774c1c41bf997ae8ff26a8852a59a8376979a9deb',
K/'CLAIMS_REQUEST_CL1322_r3.txt':'88f652e52d0393dc0a74cf3aceb6efc727609b7446b69ef1db1e3c4870617a2f',
K/'HANDOFF_CL1322.md':'2b3198572a75d217f5df69ebe3f7a44f98a0eb9fe27e79c336ce9a70a00cfe2b',
K/'CLAIMS_HANDOFF_CL1322.txt':'1154fc48806186f4236278f895a41a75e89b7e7f6174eec9fa7e5fda73386234',
K/'work/independent22.txt':'149ee6ed09ac055693d0dd181f573bc8337b85312f1767956d1aaa13424b7891',
K/'work/rvnas22.txt':'3653e2f210f6adcba0ce17cc72121101108866deca737eee1b3e825f35dcb843',
K/'work/rvclose22.txt':'23ba75ad0ef7ed8f9459b57c32b3131a4ef475f3ab9859966b0a7e69af72a69c',
C.parent/'n0_entry/records/cl1322_plan07':'9aa65daa700b49027dd9bd20a67ca3d8a5e8caff0ccd8313a8826d2bdfbfa31d',
C.parent/'n0_entry/records/cl1322_ack07':'d081e3c475f53269493209d97c6cb83b1bc52b64b342442084f5301aa27ab253'}
for k,h in auth.items():take(k,h)
original=source('batch22_r2',mb)
local=source('linked22',m7)
payload={n:(D/n).read_bytes() for n in ['choose23.py','relay23.py','run23.sh']}
payload['terminal07.sh']=take(C/'batch22_r2/terminal07.sh','3c6fdd84f10e125c02397a3c15e264365127612196df78ed1a8fe353c51b682e')
payload['authority.json']=encode({k.name:h for k,h in auth.items()})
manifest={'local':m7}
delta=[]
for name in ('sealed','compact'):
    files=dict(original)
    def one(n,a,b):
        if files[n].count(a.encode())!=1:raise ValueError((n,a))
        files[n]=files[n].replace(a.encode(),b.encode())
    f='full60.py'
    text=files[f].decode()
    files[f]=(text[:text.index('def eligible')]+payload['choose23.py'].decode()+
              '\ndef eligible(free):return choose23(free)=='+repr(name)+'\n'+text[text.index('def validate_plan'):]).encode()
    if name=='compact':
        one('batch08.py','LOCAL = 3_000_000_000','LOCAL = 500_000_000')
        one('batch08.py','SEALED = 3_100_000_000','SEALED = 600_000_000')
        one(f,'<=13)','<=77)')
        one('admit22.py','<=13)','<=77)')
        one('admit22.py','+13*batch08.SEALED','+77*batch08.SEALED')
        one('admit22.py','13 consecutive groups: each adjacent pair exceeds 3 GB','77 consecutive groups: each adjacent pair exceeds 500 MB')
        one('link22.py','6100000000+t','1100000000+t')
        one('control.py','3_000_000_000+3_100_000_000','500_000_000+600_000_000')
    for n,b in files.items():
        if b!=original[n]:
            delta.extend(difflib.unified_diff(original[n].decode().splitlines(True),b.decode().splitlines(True),'batch22_r2/'+n,name+'/'+n))
    files['MANIFEST.B1']=encode({n:sha(b) for n,b in files.items() if n!='MANIFEST.B1'})
    manifest[name]=sha(files['MANIFEST.B1'])
    for n,b in files.items():payload[name+'/'+n]=b
for n,b in local.items():payload['local/'+n]=b
payload['choices.json']=encode(manifest)
write('changes.diff',''.join(delta).encode())
for n,b in payload.items():write('kit/'+n,b)
payload['KIT.json']=encode({n:sha(b) for n,b in payload.items()})
kh=sha(payload['KIT.json'])
write('kit/KIT.json',payload['KIT.json'])
script=(D/'deploy.template').read_text(encoding='utf8').replace('@KIT@',kh).replace('@PAYLOAD@',encode({n:base64.b64encode(b).decode() for n,b in payload.items()}).decode())
write('deploy.sh',script.encode())
pins={n:sha((D/n).read_bytes()) for n in ('choose23.py','relay23.py','run23.sh','deploy.template','pack23.py','changes.diff','deploy.sh','kit/KIT.json','kit/terminal07.sh','kit/authority.json','kit/choices.json')}
write('REVIEW_INPUTS.json',json.dumps(dict(status='STATIC ONLY NO ISSUE',base_batch=mb,manifests=manifest,pins=pins,authority=json.loads(payload['authority.json']),stage=['deploy.sh',kh,'<independent PASS sha256>']),indent=2).encode()+b'\n')
print(kh,manifest)
