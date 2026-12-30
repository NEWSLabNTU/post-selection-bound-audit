from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
 "4477": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/accept_late29i.txt",
  "d1277ec3dce6d22c8eb39777b4c8197d5dd552bcce6fa575cc88448ab8df5b21"
 ],
 "4622": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_VOLUME_ORDER_29J.md",
  "ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"
 ],
 "4623": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_VOLUME_ORDER_29J.txt",
  "5c67993fa75a14c38ccf133d303d67e98d26d2c5697839b6c9e444b12a961263"
 ],
 "5520": [
  "cl_mainline_mtr_nuplan_heldout_20261225/DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md",
  "730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"
 ],
 "5521": [
  "cl_mainline_mtr_nuplan_heldout_20261225/CLAIMS_DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229_2.txt",
  "facc0b1f41a0cec0f92c1759f5fb219c3f7de4744d9aa00e24cdd815cfcfbb69"
 ],
 "5522": [
  "cl1332_mtr_nuplan_118/exec/WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md",
  "7adefbf80f80fe0c14a836c785dda13177f34f435b7189b5ac3ed7bde4008ac4"
 ],
 "5523": [
  "cl1332_mtr_nuplan_118/exec/REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md",
  "2c0e4bda4698c4ddd7edc39032ace166f3711eb41dfd667d0bd4668489a7a0e7"
 ],
 "5524": [
  "cl1332_mtr_nuplan_118/exec/heldout_prep/ESTIMATE_01.txt",
  "53ea8e4e89860c7c06333de37c00b3e5e6bde9ad2e7fe7aa3aadb84517e9c907"
 ],
 "5525": [
  "cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_08_SIGN_29M.txt",
  "2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"
 ],
 "5526": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_08_HELDOUT_29M.md",
  "7a64e249438b94d73cc20c528bbcd6f5555f37e0e6e7b4388cb59ce1168d12ff"
 ],
 "5527": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_08_HELDOUT_29M.txt",
  "e790d9afb351eb60b725a18eea5f577d33f17e52fd0fa33a87a292b393529ebe"
 ],
 "5546": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_dev08_placement_29m/PRE.txt",
  "75fb1469b53828db2539fa5a893854ba70bf14dabd33ab0ddc85a8827750c50a"
 ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for j in [5520,5526,4622]:pair(j)
check('approval',v[5525].strip().splitlines()[-1],pins['5520'][1])
check('kept two', [l[2:] for l in v[5520].split("## \u4e09\u3000")[1].split("## \u56db\u3000")[0].splitlines() if l.startswith("> ")], ["MTR nuPlan 08 \u7684\u6253\u4e71\u6b21\u5e8f\u6838\u5bf9\u8d85\u8fc7 1 \u6beb\u7c73\u7ebf\uff0c\u6211\u5df2\u77e5\u6089\u3002\u539f\u56e0\u4e0e 06\u300107 \u76f8\u540c\uff1a\u6a21\u578b\u6311\u6700\u8fd1 7 \u4e2a\u90bb\u5c45\u65f6\uff0c\u7b49\u8ddd\u7684\u5730\u56fe\u6298\u7ebf\u6309\u8f93\u5165\u6b21\u5e8f\u53d6\u820d\uff0c\u53e6\u6709\u5355\u7cbe\u5ea6\u820d\u5165\u30021 \u6beb\u7c73\u7ebf\u4e0d\u6539\uff0c\u7ed3\u679c\u7167\u201c\u8d85\u7ebf\u201d\u767b\u8bb0\uff0c\u53cc\u7cbe\u5ea6\u67e5\u56e0\u7167\u201c\u672a\u8fc7\u201d\u767b\u8bb0\u3002\u4e24\u4efd\u8d26\u91cc\u6bcf\u4e2a\u52a8\u4f5c\u7684\u5bf9\u8c61\u6b21\u5e8f\u56fa\u5b9a\uff1b\u5728\u6b64\u524d\u63d0\u4e0b\uff0c\u8fd9\u4e00\u9897\u7684\u5f00\u53d1\u96c6\u8bc4\u5206\u4e0d\u56e0\u8fd9\u4e00\u9879\u88ab\u62d2\u3002","MTR nuPlan 08 \u6b63\u5f0f\u8d26\u4e0e\u8bc1\u4e66\u8d26\u7684\u5168\u91cf\u6bd4\u8f83\u6709\u8d85\u8fc7 1 \u6beb\u7c73\u7684\u5dee\uff0c\u6211\u5df2\u77e5\u6089\u3002\u539f\u56e0\u5df2\u67e5\u660e\uff1a\u5355\u7cbe\u5ea6\u820d\u5165\uff0c\u88ab\u7b49\u8ddd\u5730\u56fe\u6298\u7ebf\u7684\u53d6\u820d\u653e\u5927\u3002\u5904\u7f6e\uff1a\u4ee5\u6b63\u5f0f\u8d26\u4e3a\u51c6\uff0c\u8bc1\u4e66\u8d26\u4e0d\u66ff\u6362\u6b63\u5f0f\u8d26\uff0c\u7559\u5728\u6bd4\u8f83\u91cc\uff1b\u9996\u9009\u4e0d\u540c\u7684\u52a8\u4f5c\u7167\u767b\u8bb0\u8ba1\u6570\u5e76\u62a5\u544a\u3002"])
rows=[line for line in v[5523].splitlines() if line.startswith('|字节数|')]
check('number of rows',len(rows),1)
f,c=[int(x.split()[0].replace(',','')) for x in rows[0].split('|')[2:4]]
check('formal and certificate bytes',[f,c],[45748733107,45753783747])
def sample(key):
    s=set(map(int,re.findall('sample '+key+' free bytes ([0-9]+) expected measured only',v[4477])))
    check('snapshot '+key,len(s),1)
    return next(iter(s))
h,e=sample('home'),sample('evo')
check('snapshot values',[h,e],[194055577600,166962868224])
g=10**9
control=67108864
floor=100*g
def remaining(H,E,X,Y,other,devices,live):
    if not live or len(set(devices))!=2 or not all(type(b) is int and b>=0 for b in (H,E,X,Y,*other)):return False
    return H-X-control-other[0]>=floor and E-Y-other[1]>=floor
def case(x,y,others=(0,0),d=(1,2),live=True):
    return remaining(h,e,x,y,others,d,live)
print('SAMPLE ONLY; FORMAL home, CERTIFICATE evo',h-f-control,e-c)
check('headroom sample only',case(f,c),True)
check('all home',case(f+c,0),False)
check('all evo',case(0,f+c),False)
check('stale',case(f,c,live=False),False)
check('same device',case(f,c,d=(1,1)),False)
check('unknown',case(f,c,(0,None)),False)
x=h-control-f-floor
y=e-c-floor
print('OTHER ALLOWANCE BEFORE FLOOR',x,y)
check('exact',case(f,c,(x,y)),True)
check('short home',case(f,c,(x+1,y)),False)
check('short evo',case(f,c,(x,y+1)),False)
six=int(re.search(r'^one ledger .*six (\d+) GB;',v[5524],re.M)[1])*g
check('six old estimate',six,533*g)
check('two volumes too small',six>h+e,True)
print('shortfall without reserves',six-h-e,'with two 100 GB future floors',six-h-e+2*floor)
print('NO ALLOCATION; NO ACCESS; NO PERMIT')

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
