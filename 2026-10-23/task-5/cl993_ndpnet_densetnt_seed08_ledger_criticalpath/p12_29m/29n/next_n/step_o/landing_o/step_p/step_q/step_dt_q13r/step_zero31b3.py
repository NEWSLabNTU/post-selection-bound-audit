import sys,hashlib,datetime
from pathlib import Path
d=Path(__file__).resolve().parent
a=Path.cwd()/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
 print(k,repr(x),'expected',repr(y))
 if not x==y: raise ValueError(k)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
ck("own",sha(Path(__file__)),sys.argv[1])
claim=a/'CLAIMS_DT_INSTALL_31B3.txt'
doc=a/'DT_INSTALL_31B3.md'
ck('exists',claim.is_file(),True)
cl=claim.read_text(encoding='utf-8-sig').splitlines()
ck('last', cl[-1], 'RESULT: PASS')
h='8fb92aba00be4e6080d91fc0b44bf062897cb00df3d718262171d506f106d012'
ck('receipt',cl[1],'draft sha256 after fill: '+h)
ck('order',sha(doc),h)
ck('claims',sha(claim),'5e4b321670cf88c7897a24fc20eeb5e8cdf621de3a7e646a0e4d8e542bce65cd')
ck('software',sha(d/'records/software.json'),'7adf838fba14938675a2547e5580ae54de8868cb594a8b1393a04cc06e752a8a')
ck('control',sha(d/'records/control.json'),'e97bbdfee1a3154e4faf60a20ac68a287e1472ca2da5416069c334c4bf37b529')
ck('slot',doc.read_text('utf-8-sig').splitlines()[4].split()[:7],['DT31B3_SW_SLOT','P12_DT_INSTALL_31B03','P12_DT_31B_AUDIT03','1','180','2026-12-31T13:08:00+08:00','2026-12-31T17:30:00+08:00'])
print(datetime.datetime.now().astimezone().isoformat())