import sys,hashlib,datetime
from pathlib import Path
d=Path(__file__).resolve().parent
a=Path.cwd()/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
 print(k,repr(x),'expected',repr(y))
 if not x==y: raise ValueError(k)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
ck("own",sha(Path(__file__)),sys.argv[1])
claim=a/'CLAIMS_DT_INSTALL_31B2_r2.txt'
doc=a/'DT_INSTALL_31B2_r2.md'
ck('exists',claim.is_file(),True)
cl=claim.read_text(encoding='utf-8-sig').splitlines()
ck('last', cl[-1], 'RESULT: PASS')
h='4f2e7166fd796c4aa64d1ec0284314ace343e12b0982a4e8e769337de5b78c68'
ck('receipt',cl[1],'draft sha256 after fill: '+h)
ck('order',sha(doc),h)
ck('claims',sha(claim),'eba64aed557fdca3e8791c87e0b330ad6054d6c4126057651df3ff9454a0bdc4')
ck('software',sha(d/'records/software.json'),'68e91d0baf925983004fcea33d8ecea08feb229720116b2ca23af5704ea7b7a9')
ck('control',sha(d/'records/control.json'),'2a91adb1926020737c44ab43f701c2b9cf053bcb647f840fd20703965ad01ae8')
ck('slot',doc.read_text('utf-8-sig').splitlines()[4].split()[:7],['DT31B2_SW_SLOT','P12_DT_INSTALL_31B02','P12_DT_31B_AUDIT02','1','180','2026-12-31T11:05:00+08:00','2026-12-31T14:30:00+08:00'])
print(datetime.datetime.now().astimezone().isoformat())