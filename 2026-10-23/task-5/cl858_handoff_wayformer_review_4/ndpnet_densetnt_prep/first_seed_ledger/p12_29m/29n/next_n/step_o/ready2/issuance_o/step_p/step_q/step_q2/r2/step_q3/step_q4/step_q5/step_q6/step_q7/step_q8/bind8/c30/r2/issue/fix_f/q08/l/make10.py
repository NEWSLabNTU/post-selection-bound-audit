from pathlib import Path
from hashlib import sha256
import re
D=Path(__file__).resolve().parent
N=D.parent/'q09'
def h(b):return sha256(b).hexdigest()
pins={'o9k.sh':'7336f62073c6ed6a639244cb01cdf2f1b035271f95b049f4c140f8314558c13e',
'r9k.ps1':'5d820e69774109dbf5caf4c545e1d11530d7bf76f34e4ea3cf705ea2c3175e7b',
'a9k.py':'81ee0bb4c4baca4ace5adbb85b72beb4947694ab6c0673e4d208a080be68187e',
'p9k.ps1':'5d6475f9119b5bba1aacc5ef245a9423604a792a6ca45c619671f7fbdf921298'}
assert h((D/'PLAN10.txt').read_bytes())=='12a735378e85a72dcdccf48963b235b5326c82d5f3a06ee039385ba038ad1b2d'
mapping={'d725fdc2c815bbce48fa59b922e893ce4327c99b712d7c4a8e4e032ce9caf4c4':'60cfff6e2b0e427c6982e265e098ffbd7db9ffd8e386a00d8331ef4b72ead9d1'}
origins=('no-name','noncanonical','proc-unclassified','software-root','software-direct','software-ancestor','software-other','interpreter-search','interpreter-library','other')
out={}
def sub(a,b):
    global s
    assert s.count(a)==1
    s=s.replace(a,b)
for src,expected in pins.items():
    raw=(N/src).read_bytes()
    assert h(raw)==expected
    s=raw.decode()
    for k,v in mapping.items():s=s.replace(k,v)
    for k,v in [('9k.', '10.'),('09j','10'),('ND09','ND10'),('Q09','Q10'),('AUDIT09','AUDIT10'),('ADMIN09','ADMIN10'),('Admin09','Admin10'),('Read09','Read10'),('reader09','reader10')]:
        s=s.replace(k,v)
    dst=D/src.replace('9k.','10.')
    assert not dst.exists()
    if src=='o9k.sh':
        sub("    first='none'","    first='none'\n    location='none'\n    first_import=None\n    prior_import=None\n    seen_origin=False")
        sub("                if tag=='decision':","""                if tag=='list-origin':
                    actor,kind,a,b,c=json.loads(line)[4:]
                    need(not seen_origin and prior_import==(seq-1,actor) and actor in ('parent','child'))
                    need(kind in %r)
                    need(all(type(v) is int for v in (a,b,c)) and (a,b,c)==(36,252,309 if actor=='parent' else 325))
                    seen_origin=True
                    if first_import==prior_import:
                        location=f'{actor}:{kind}:{a}:{b}:{c}'
                if tag=='decision':"""%(origins,))
        sub("                    if not ok and first=='none':","""                    if not ok and k=='imports':
                        prior_import=(seq,who)
                        if first=='none':first_import=prior_import
                    if not ok and first=='none':""")
        sub('phase=phase,first=first','phase=phase,first=first,location=location')
        compile('\n'.join(s.splitlines()[4:-1]),'o10','exec')
    elif src=='r9k.ps1':
        sub('if($OrderName -cnotmatch', "if($OrderName -cne 'ND10_ADMIN_30L.md' -or $OrderName -cnotmatch")
        sub('$obsF.Count -ne 22','$obsF.Count -ne 23')
        sub('       "02 start=',"""       $allowedF=@('none')
       foreach($kindF in %s){
         $allowedF+=@('parent:'+$kindF+':36:252:309')
         $allowedF+=@('child:'+$kindF+':36:252:325')
       }
       if($obsF.location -isnot [string] -or $obsF.location -cnotin $allowedF -or ($obsF.location -cne 'none' -and $obsF.first -cne 'deny_imports')){throw 'location'}
       "02 start="""%(','.join(map(repr,origins))))
        sub("@('phase','first')","@('phase','first','location')")
    elif src=='a9k.py':
        sub("and the first recorded error category only","the first error category and its fixed source code location only")
        compile(s,'a10','exec')
    else:
        assert '& python -I -B -X utf8 $instanceQ' not in s
    out[dst]=s.encode()
    mapping[expected]=h(out[dst])
for f,b in out.items():
    with f.open('xb') as w:assert w.write(b)==len(b)
    assert f.read_bytes()==b
    print(f.name,h(b))
