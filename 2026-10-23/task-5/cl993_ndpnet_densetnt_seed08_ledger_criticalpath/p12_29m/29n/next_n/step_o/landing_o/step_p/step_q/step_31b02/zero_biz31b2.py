import sys,hashlib,datetime
from pathlib import Path
d=Path(__file__).resolve().parent
a=Path.cwd()/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
 print(k,repr(x),'expected',repr(y))
 if not x==y: raise ValueError(k)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
ck("own",sha(Path(__file__)),sys.argv[1])
claim=a/'CLAIMS_DT_BUSINESS_31B2.txt'
doc=a/'DT_BUSINESS_31B2.md'
ck('exists',claim.is_file(),True)
cl=claim.read_text(encoding='utf-8-sig').splitlines()
ck('last', cl[-1], 'RESULT: PASS')
h='ffc63c100d8daf24570056f03eb84c17b57a774a0016be21f06f3445dd3ba900'
ck('receipt',cl[1],'draft sha256 after fill: '+h)
ck('order',sha(doc),h)
ck('claims',sha(claim),'d68fb7c1d679912413bdf0f63fed5cf233650d072f85ab9c823efa165b5a7d3f')
ck('software',sha(d/'records/software.json'),'68e91d0baf925983004fcea33d8ecea08feb229720116b2ca23af5704ea7b7a9')
ck('control',sha(d/'records/control.json'),'2a91adb1926020737c44ab43f701c2b9cf053bcb647f840fd20703965ad01ae8')
print(datetime.datetime.now().astimezone().isoformat())
import json
orig=d/'records/first_31b02_original.post'
ck('first',sha(orig),'f29173ffc9fa9487721dcc8dd9bb419a1a48a41847af87a003cd0a124f91a6bc')
ck('first real',orig.read_text('utf8').splitlines()[-2],'P12_DT_INSTALL_31B02 1 2026-12-31T11:09:18+08:00 2026-12-31T11:09:22+08:00 outer=0 inner=0 verified software only')
reserv=a/'records/dt_reservation_31b02.json'
ck('reservation',sha(reserv),'557e98ef669a95ab01849f8eb2f4a0e346df415adb572dbdb7c68b2e342951ae')
ck('book',sha(a/'records/dt_book_31b02.py'),'f89e679f936020244d84c5bd8ac3f72e189b1fa8b2e936ab9a1f4a71db1b72cd')
ck('signed booked independent echo',len(json.loads(reserv.read_bytes()))==9 and ('C7868 | sha | T5\\cl_mainline_coord_resume_20261226\\takeover\\records\\dt_reservation_31b02.json | '+sha(reserv)) in doc.read_text('utf-8-sig'),True)
