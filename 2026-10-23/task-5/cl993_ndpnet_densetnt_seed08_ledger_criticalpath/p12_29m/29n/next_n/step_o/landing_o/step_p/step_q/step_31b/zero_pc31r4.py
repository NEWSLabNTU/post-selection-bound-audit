import sys,hashlib,datetime
from pathlib import Path
d=Path(__file__).resolve().parent
a=Path.cwd()/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
 print(k,repr(x),'expected',repr(y))
 if not x==y: raise ValueError(k)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
ck("own",sha(Path(__file__)),sys.argv[1])
claim=a/'CLAIMS_DT_PC_31B_r4.txt'
doc=a/'DT_PC_31B_r4.md'
ck('exists',claim.is_file(),True)
cl=claim.read_text(encoding='utf-8-sig').splitlines()
ck('last', cl[-1], 'RESULT: PASS')
h='835e3ca0fcdeb6026734a41452058adad203eeb84f348a82ef75df0ca0afa556'
ck('receipt',cl[1],'draft sha256 after fill: '+h)
ck('order',sha(doc),h)
ck('claims',sha(claim),'7af682f7974f845ca813cc05466ef9c0ac6c6159cef58120bf4ef83324ec02d9')

claim=a/'CLAIMS_DT_BUSINESS_31B_r2.txt'
doc=a/'DT_BUSINESS_31B_r2.md'
ck('exists',claim.is_file(),True)
cl=claim.read_text(encoding='utf-8-sig').splitlines()
ck('last', cl[-1], 'RESULT: PASS')
h='dd03791fbece2616ef646a6f5995a6d34f46b5405369010c1a79ae108d50aa22'
ck('receipt',cl[1],'draft sha256 after fill: '+h)
ck('order',sha(doc),h)
ck('claims',sha(claim),'26d83b4ca8433d28c73f9f485722171ee8a0744ce5cd4317867840260d3d76eb')
ck('software',sha(d/'records/software.json'),'7ca9d5c9ed36289a3d2c8a1b81a7bba6f4b7747b48914b8b5eb4ec68d7c9e1fc')
ck('control',sha(d/'records/control.json'),'8eea3681aa8c749f382936ecb9af62096f881f46e4d996173a997a71b1d26268')
print(datetime.datetime.now().astimezone().isoformat())
import json
debit=a/'records/P12_DT_31B01_debit.json'
reserv=a/'records/dt_reservation_31b.json'
ck('debit',sha(debit),'7be4270c3960feb5a8215b42c678636297c6c56aea73f94d35fc4bfc02bdcdda')
ck('reservation',sha(reserv),'1c48f92b354c7068cd006cdc63690befe49239361be7eac6c87896b6475f8cce')
ck('book',sha(a/'records/dt_book_31b.py'),'33f5b05bbaba93453ce206f01819470a5ec749f05cd50a963bbcb7438fb8549b')
r=json.loads(reserv.read_bytes())
ck('echo',len(r)==9 and r==json.loads(debit.read_bytes())['reserved'],True)
