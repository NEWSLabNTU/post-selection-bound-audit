from c22 import *
import ast,base64
z=a22/'linked22'
pkg=z/'package'
def check(x):
    if not x:raise ValueError('review evidence mismatch')
check(h(P/'OWNER_EXECUTE.txt')=='59f44d8f23029c5a1b7e4dc876127e7541fbab480593bdd1fedf51b8371403cf')
check(h(P/'REQUEST_CL1322_r3.md')=='62ffa66cb62323a4c1b61ae774c1c41bf997ae8ff26a8852a59a8376979a9deb')
fullcheck(P/'REQUEST_CL1322_r3.md')
for pair in 'linked22/package/MANIFEST.B1 67ba0ed5a0d61e471e62ff42f76d44d82b018918fbf86a39e4bd3b02b0de9c50; linked22/stage.sh 9c3a457a6201a3c1282d99553743c7346036535b630b61568a944130def38fee; linked22/invoke.sh bf1db90770c9e6ccf914310193bdbb8bbc4ead3c2e338ae1555b04bb7f422449; linked22/package/issue.sh 88878c2d0d1533c37c96f61cbf62d1e6db919954735e0dda1e16b49a438064e4'.split('; '):
    name,pin=pair.split()
    check(h(a22/name)==pin)
    print(name,pin)
stage=t(z/'stage.sh')
encoded=stage.split("json.loads(r'''")[1].split("'''")[0]
check(stage==t(z/'stage.template').replace('@MH@',h(pkg/'MANIFEST.B1')).replace('@FILES@',encoded))
ast.parse(stage.split("<<'PY'\n")[1].rsplit('\nPY',1)[0])
pins=j(pkg/'MANIFEST.B1')
blobs=json.loads(encoded)
check(len(pins)==17 and set(blobs)==set(pins)|{'MANIFEST.B1'})
check(set(blobs)=={p.relative_to(pkg).as_posix() for p in pkg.rglob('*') if p.is_file()})
for name,b64 in blobs.items():
    p=pkg/name
    check(base64.b64decode(b64,validate=True)==p.read_bytes())
    if name in pins:check(pins[name]==h(p))
    if name.endswith('.py'):ast.parse(t(p),feature_version=(3,10))
for f in [P/'OWNER_EXECUTE.txt',P/'REQUEST_CL1322_r3.md',P/'CLAIMS_REQUEST_CL1322_r3.txt',r/'MANIFEST.B1']:
    check(h(f) in t(pkg/'link22.py'))
for f in [P/'batch08.py',P/'b3/source22.py',P/'b3/lineage22.py']:
    ast.parse(t(f),feature_version=(3,10))
print('17/17 package + manifest match stage bytes, Python 3.10 syntax only. No imports or runtime tests.')
print('Only changed originals',sorted(k for k,d in j(r/'MANIFEST.B1').items() if pins[k]!=d))
print('Only additions',sorted(set(pins)-set(j(r/'MANIFEST.B1'))))
