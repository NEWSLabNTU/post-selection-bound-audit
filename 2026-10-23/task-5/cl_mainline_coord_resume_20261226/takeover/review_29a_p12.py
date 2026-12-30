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
 "3800": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_main_29.json",
  "6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"
 ],
 "3805": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PRIMARY_29A_r2.md",
  "d5788d007b0b955e3d9a17f0a227756a953775b36fa56bc6d57e5adcd61e3046"
 ],
 "3806": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PRIMARY_29A_r2.txt",
  "1e8196367396bbd05c68aea7dbcb173582408106352bd265b34d5e9faf046a5c"
 ],
 "3810": [
  "cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md",
  "437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"
 ],
 "3817": [
  "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_STUDENT_AND_AUX_28C.md",
  "a2d34fd0f0811bbeeb856e3ebdc9d4ab760c3852f95d787fa771aa0dbf172f73"
 ],
 "3826": [
  "cl1329_keyan11\\mechanism_common_r16_synth_1228\\HANDOFF_R16_READBACK_28B.md",
  "86b3d938cb804694a9056680b9b2d4c5aa17379eceec990539fdf56c2db6f402"
 ],
 "3827": [
  "cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md",
  "7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"
 ],
 "3828": [
  "cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md",
  "5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"
 ],
 "3829": [
  "cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md",
  "f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"
 ],
 "3830": [
  "cl_mainline_coord_resume_20261226\\takeover\\ORDER_ONCE_BY_KEEPER_29B.md",
  "54e9b44a93937cf22cbba703cef9ec8949596344bbc64d291f1da54c77557647"
 ],
 "3831": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_ONCE_BY_KEEPER_29B.txt",
  "81093421e158868cb79d59b4f8a3f3a89509ec2952a0ca258764cbd16833c9f1"
 ],
 "3835": [
  "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_A04_COUNTS_AND_VIEWS_28E.md",
  "3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218"
 ],
 "3840": [
  "cl1329_keyan11/primary_29a/P12_INPUTS_29A.md",
  "10e9c5bf9da9fc44602617bacb4438ef0e27c9276fb61aaf9a3cf5699a2e968e"
 ],
 "3841": [
  "cl1329_keyan11/primary_29a/CLAIMS_P12_INPUTS_29A.txt",
  "963d419000d7c1b754c9a220e1b5c8aba86c94e24952fd58a8104a2da07e5106"
 ],
 "3844": [
  "cl1329_keyan11\\mechanism_common_r16_synth_1228\\book16.py",
  "6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"
 ],
 "3845": [
  "cl1329_keyan11\\mechanism_common_r16_synth_1228\\account16.py",
  "0ef43c0977cde01e0bb7e64dc78f5722b620b13e864f4b3f712ec5f4c8c93cde"
 ],
 "3846": [
  "cl1329_keyan11\\mechanism_common_r16_synth_1228\\launch16.py",
  "8df6b5f3b6a0f9e317adf9f591c0ac17907449570ba004c0b9da455ea196a861"
 ],
 "3847": [
  "cl1329_keyan11\\mechanism_common_r16_synth_1228\\accept16.py",
  "2c512d7752283bfae11fa8337933849d9b1556e276b6f4744d156acb266ec484"
 ],
 "3848": [
  "cl1329_keyan11\\mechanism_common_r16_synth_1228\\exact16.py",
  "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"
 ],
 "3849": [
  "cl1329_keyan11\\mechanism_common_r16_synth_1228\\oracle16.py",
  "e39ec44a650abb231fb5b3dba0d3de2b9866f98c0fcd8ce78e74aea54558e791"
 ],
 "3850": [
  "cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\student28c.py",
  "e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca"
 ],
 "3855": [
  "cl1329_keyan11/primary_29a/PLAN_P12_29A.md",
  "0f011d99a4dd17b62f17d00df27a4a19d68444e8e3c64dc5bff2893460dc15ac"
 ],
 "3856": [
  "cl1329_keyan11/primary_29a/p12_bridge.py",
  "d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d"
 ],
 "3859": [
  "cl1329_keyan11/primary_29a/verify29.py",
  "d61deb92628e72b0b179e8173b4812b0f0810e9f5169da7ae8b85288de698ac3"
 ],
 "3860": [
  "cl1329_keyan11/primary_29a/records/verify29.txt",
  "5cabb53fbde40cbe5e60abb9bb1cd831b7d05b5e04e36d4de19f9b3c506452ec"
 ],
 "3861": [
  "cl1329_keyan11/primary_29a/CLAIMS_PLAN_P12_29A.txt",
  "35a4583d39cb13e7034865a10ea249d72af421dafcb0751af3590e726db59b9e"
 ],
 "3862": [
  "cl1329_keyan11\\range_a04_28e\\CONDITIONAL_REGISTER_28E.md",
  "2914da6d920d6e769f4d2513ca764968dc332cc3228e2a442a638b92a9d70328"
 ],
 "3863": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_SHARED_TARGET_29A_ADD.md",
  "3cbe25b90ed4c2f9196e97bbc503023f1a16eddfd3e1d1472a70fa419a7abf98"
 ],
 "3864": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_SHARED_TARGET_29A_ADD.txt",
  "6fc8e21cad146d587a46283a34410b849eebee712800f635efb37061f3aa31db"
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

for j in [3805,3830,3840,3863]:pair(j)

import itertools
check('plan hash after fill',v[3861].splitlines()[1],'draft sha256 after fill: '+pins['3855'][1])
check('plan PASS',v[3861].strip().splitlines()[-1],'RESULT: PASS')
for j in [3844,3845,3847,3848,3849]:
    check('original manifest '+str(j),pins[str(j)][1] in v[3846],True)
for j in [3856,3859]:check('scope '+str(j),pins[str(j)][1] in v[3855],True)
s=v[3860].splitlines()
cases=[l for l in s if l.startswith('PASS ')]
expected=set(itertools.product(('AutoBot','Wayformer','DenseTNT','NDPNet'),('0','1','2'),('axial','plane'),('blank','direct','move','both')))
check('all layout x seed x geometry x world',set(tuple(l.split()[1:5]) for l in cases)==expected,True)
check('distinct count',len(cases),96)
for i,row in enumerate(cases):
    a,b=row.split(' observed ')[1].split(' expected ')
    check('toy '+str(i),a==b and ast.literal_eval(a)==(3,((True,)*9,)*3,()),True)
bad={'ledger':'ledger','demo':'demo','target':'target','mixed':'columns','ab':'offsets','nd':'index','wf':'pool','dt':'edition','axial':'axial','plane':'top-shape'}
check('negatives',len([x for x in s if x.startswith("REJECT ")]),len(bad))
for k,why in bad.items():
    check('refusal '+k,'REJECT '+k+' observed '+why+' expected '+why in s,True)
    check('before open '+k,'events '+k+' observed () expected ()' in s,True)
imports=[ast.literal_eval(x[len('load event '):]) for x in s if x.startswith('load event ')]
known=set()
for i in [3844,3848,3856]:
    p=Path(pins[str(i)][0]).absolute()
    known.update([p,p.parent/'__pycache__'/(p.stem+'.cpython-39.pyc')])
importpaths=[Path(p) for event,p,mode in imports if event=='open' and mode=='r']
check('module open targets',set(importpaths)==known,True)
check('module load events not opens',[(e,Path(p).name) for e,p,m in imports if e!='open'],[('os.listdir','mechanism_common_r16_synth_1228')])
check('all module load events',len(imports),7)
check('exercise events','during exercise open/directory/write/subprocess/network attempts observed [] expected []' in s,True)
check('first exit',s[-1],'exit observed 0 expected 0')
check('scope only synthetic separately by seed',all(t in v[3856] for t in ('native[:,0]=2.+i+seed/8.',"y=row['cal'].copy()", "ledger=='internal'")),True)
print('Limit: PC Python observer after NumPy initialization. No claim of OS-wide isolation, common three-seed target or site authority.')

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
