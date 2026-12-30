from pathlib import Path
import hashlib,difflib
D=Path(__file__).resolve().parent
N=D.parent/'q09'
cp='77c2f7d95cb70dfa34f89bde2437078ad0b9c39f70ff967c87d7b8999fd6a8ae'
delta=[]
def sha(b):return hashlib.sha256(b).hexdigest()
def save(n,h,edit):
    old=(N/n).read_bytes()
    assert sha(old)==h
    s=old.decode().replace('29Q09','29Q10').replace('AUDIT09','AUDIT10').replace('30j.stage','30l.stage').replace('custody09.py','custody10.py')
    s=edit(s)
    if n.endswith('.py'):compile(s,n,'exec')
    p=D/n.replace('09.','10.')
    delta.extend(difflib.unified_diff(old.decode().splitlines(True),s.splitlines(True),'old/'+n,p.name))
    with p.open('xb') as f:f.write(s.encode())
    assert p.read_bytes()==s.encode()
    print(p.name,sha(p.read_bytes()))
    return sha(p.read_bytes())
def edit(s):
    orig="HORDER='07303e4b77534dfd5a95673fdd59a47b0b8987d0f991552262552934bfb8f317'"
    s=s.replace(orig,"HORDER='ba134d1f07f98330bf3d739b09aa883acff8ee6dd24e4024a9b919fa662cf941'")
    s=s.replace("30J.md',HORDER","30J.md',"+orig.split('=')[1])
    s=s.replace("    root=D/'candidate_30J'","    p.pair(get(a/'ND_AUTHORITY_30L.md',HORDER),get(a/'CLAIMS_ND_AUTHORITY_30L.txt','d1f21a2821f7b436e7b95da2a41f84de5004483acbf9abde4d8c064723182107'))\n    root=D/'c'")
    for a,b in [('4cb5153e43edd84e46f50bac19ae6ad2df83e0852e90cea704d3be14beda1030','6df8b06d0d460cb75f48b6720bcf3c369eb0ef35266c345a7bd56b114d112968'),('pack09','pack10'),('bound09','bound10'),('proposed09','proposed10'),('bind09','bind10'),('E30J','E30L'),('30J_register','30L_register'),('dad093104bd8de833fb6ca8fcb8019697b17320be3f9ac7516551f28ae4e7c4d','b2883a1e94d025dc3d544cf9dbda4c531372c15c35909f1aa5c49002ec773af1'),('1798608376774082700','1798610943111245000'),('P12_ND_29Q08_E30I','P12_ND_29Q09_E30J'),("print('09 ","print('10 ")]:
        assert a in s
        s=s.replace(a,b)
    return s
pin=save('custody09.py',cp,edit)
for p,h in [('stage','2b2c242b7b5e9f5246290d0e08f45d58846d04630a52e31cb9e51b7e53e85953'),('projection','d214a4ce2554e024ad32811ba6f8db308da4f91ca3c325635b55757e31d317f8'),('hold','088458995191d29f3447b2521b0faaec004a0a9b8518537814f0543c2ef53088')]:
    save(p+'09.ps1',h,lambda s:s.replace(cp,pin))
with (D/'local.diff').open('xb') as f:f.write(''.join(delta).encode())
