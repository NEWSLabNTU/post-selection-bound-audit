import sys,hashlib,datetime
from pathlib import Path
d=Path(__file__).resolve().parent
a=Path.cwd()/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
 print(k,x==y,'expected',True)
 if not x==y: raise ValueError(k)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
ck("own",sha(Path(__file__)),sys.argv[1])
claim=a/'CLAIMS_DT_BUSINESS_31B3.txt'
doc=a/'DT_BUSINESS_31B3.md'
ck('exists',claim.is_file(),True)
cl=claim.read_text(encoding='utf-8-sig').splitlines()
ck('last', cl[-1], 'RESULT: PASS')
h='5bf7dffa8c9f0faca5ba7ea73039c9e9069efa52e7b59813b28f77671c90d607'
ck('receipt',cl[1],'draft sha256 after fill: '+h)
ck('order',sha(doc),h)
ck('claims',sha(claim),'f8f560011954f743cab53247cb6d8e4a5d3ce2e62f4bd14f19629fae459a64bb')
ck('software',sha(d/'records/software.json'),'7adf838fba14938675a2547e5580ae54de8868cb594a8b1393a04cc06e752a8a')
ck('control',sha(d/'records/control.json'),'e97bbdfee1a3154e4faf60a20ac68a287e1472ca2da5416069c334c4bf37b529')
print(datetime.datetime.now().astimezone().isoformat())
import json
orig=d/'records/first_31b03_original.post'
ck('first',sha(orig),'cff2e280adfcea81ceedfb2fda955b14c47581feb8a40281ef645eb726692beb')
ck('first real',orig.read_text('utf8').splitlines()[-2],'P12_DT_INSTALL_31B03 1 2026-12-31T13:10:42+08:00 2026-12-31T13:10:48+08:00 outer=0 inner=0 verified software only')
reserv=a/'records/dt_reservation_31b03.json'
ck('reservation',sha(reserv),'f1438938fd5362807318acbf1578991ebfe931d64daec25c6dac59bf0f4dd9da')
ck('book',sha(a/'records/dt_book_31b03.py'),'b9a773acfa6debe02d6b3143b5df5bbbd99fd9fa0af485e994706c0965067657')
ck('signed booked independent echo',len(json.loads(reserv.read_bytes()))==9 and ('C7868 | sha | T5\\cl_mainline_coord_resume_20261226\\takeover\\records\\dt_reservation_31b03.json | '+sha(reserv)) in doc.read_text('utf-8-sig'),True)
