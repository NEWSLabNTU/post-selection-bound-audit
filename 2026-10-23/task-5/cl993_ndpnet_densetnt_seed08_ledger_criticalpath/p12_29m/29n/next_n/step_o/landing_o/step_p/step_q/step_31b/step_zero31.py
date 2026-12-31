import sys,hashlib,datetime
from pathlib import Path
d=Path(__file__).resolve().parent
a=Path.cwd()/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
 print(k,repr(x),'expected',repr(y))
 if not x==y: raise ValueError(k)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
ck("own",sha(Path(__file__)),sys.argv[1])
claim=a/'CLAIMS_DT_INSTALL_31B1.txt'
doc=a/'DT_INSTALL_31B1.md'
ck('exists',claim.is_file(),True)
cl=claim.read_text(encoding='utf-8-sig').splitlines()
ck('last', cl[-1], 'RESULT: PASS')
h='f6cd3ad049858f98d66daaa5027cd7695fcd28abb410f419bb4931b83dc068f8'
ck('receipt',cl[1],'draft sha256 after fill: '+h)
ck('order',sha(doc),h)
ck('claims',sha(claim),'a3843e1597e65fddcb7c328ec886cf35e656cea3406d6af5778b3abd2ed65bbe')
ck('software',sha(d/'records/software.json'),'7ca9d5c9ed36289a3d2c8a1b81a7bba6f4b7747b48914b8b5eb4ec68d7c9e1fc')
ck('control',sha(d/'records/control.json'),'8eea3681aa8c749f382936ecb9af62096f881f46e4d996173a997a71b1d26268')
print(datetime.datetime.now().astimezone().isoformat())