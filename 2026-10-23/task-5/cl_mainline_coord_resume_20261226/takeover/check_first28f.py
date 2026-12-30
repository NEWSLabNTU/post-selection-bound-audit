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
  "216": [
    "cl1329_keyan11\\b2_1226\\pc_fallback_folds_1226\\fallback.py",
    "409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046"
  ],
  "716": [
    "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_A04_COUNTS_AND_VIEWS_28E.md",
    "3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218"
  ],
  "717": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_A04_COUNTS_AND_VIEWS_28E.txt",
    "c9e2e209be32797443d20ea5cad65e22cd48bbffaad62172649c9a7aa2638b36"
  ],
  "730": [
    "cl1329_keyan11\\b2_1226\\b2_item4b_01.py",
    "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
  ],
  "734": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/owner_28f.json",
    "947183d2919a669331708eecce794cccff6ec1ef452a0b7126c624422a431f5b"
  ],
  "735": [
    "cl1329_keyan11\\b2_1226\\deliv\\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md",
    "c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"
  ],
  "736": [
    "cl1329_keyan11\\b2_1226\\deliv\\CLAIMS_B2_BATCH2_K115_FSTAT_ITEM4A_20261226_2.txt",
    "7ad69fa6ba0804949300869ff297667c958e920cd9dd7b00b0b5884437ae736f"
  ],
  "737": [
    "cl1329_keyan11\\b2_1226\\deliv3\\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md",
    "bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"
  ],
  "738": [
    "cl1329_keyan11\\b2_1226\\deliv3\\CLAIMS_B3_ITEM4B_SPEED_LAYERS_R2_20261226.txt",
    "ee69e5a650f37a28dbe96cd89880f28521509eadce48f46b5739ac3b07739ea3"
  ],
  "740": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.md",
    "4d069a5968a7f58de35e1a18e2ab23591366c299b9ca9fceac78a2e455330bb3"
  ],
  "741": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.txt",
    "14eb84908ab5e3e63e2369c026f2e23fbdef8b3ae21fe254de55abadef12c05f"
  ],
  "747": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_WF_WOMD_TABLE2_SCOPE_28F.md",
    "96374c84fba47090258b1e29d45b64849573f96285b7fafc4f87f5fe05962f98"
  ],
  "748": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_WF_WOMD_TABLE2_SCOPE_28F.txt",
    "c269ef9e8d747a672c18ec772c19c487f1270357e0c37dda613e76fc207453fc"
  ],
  "756": [
    "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AB_WOMD_OFFSET_28F.md",
    "6b67d22df6e4629dcb0b862fe975b2e268b753b2e95d1a02b0a3f4fe54a9a34a"
  ],
  "757": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_AB_WOMD_OFFSET_28F.txt",
    "a86fc2bb9a8c3438fe9ac566d1581eb54fe613603746e8e11f930a21150087c4"
  ],
  "759": [
    "cl1329_keyan11\\four_tables_28f\\table2.py",
    "347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30"
  ],
  "760": [
    "cl1329_keyan11\\four_tables_28f\\hand2.py",
    "6000036a4ece258ebb8f8650d0b15f5a80afa5581ccb36e620655d9ff177a2b0"
  ],
  "761": [
    "cl1329_keyan11\\four_tables_28f\\check2.py",
    "f3f82df49db029716b4a491d8947fcc82ac43982bfb0c8cd750c19aa314f2420"
  ],
  "762": [
    "cl1329_keyan11\\four_tables_28f\\PLAN_T2_28F.md",
    "5f294080739ab67db7b8ccbbe019dc6e93b3c1029682293c2b334374a2159a03"
  ],
  "763": [
    "cl1329_keyan11\\four_tables_28f\\CLAIMS_PLAN_T2_28F.txt",
    "b47420469af6a01f4ca6ca11ff7223b38d251badf0ea7a8e241332e494d8917d"
  ],
  "764": [
    "cl1329_keyan11\\four_tables_28f\\run2.py",
    "e404945aaeb4840d3458d9d6c6a00326c715e8c329b10bb75447f33c77302e7c"
  ],
  "765": [
    "cl1329_keyan11\\four_tables_28f\\records\\run2.txt",
    "0146413c96cd9b116c0bee281bc73af06d99a5cd3c4124db61938cf621aa1b91"
  ],
  "769": [
    "cl1329_keyan11\\four_tables_28f\\records\\audit2.txt",
    "1bd6656273311f582f663bcc33c84d1438719dc9f323ace0db6d047559c8ac46"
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


owner=json.loads(v[734])
check('priority','四张表我同意做，表二先交。' in owner['original']['excerpt'],True)
answer=json.loads(owner['answer']['content'][0]['text'].split('>')[1].split('<')[0])[0]
check('owner Q',answer['question'],owner['ask']['text'].splitlines()[0])
check('owner A',answer['answer'],'同意，四表含甲乙及十层读法一起代转')
for i in (716,735,737,740,747,756,762):pair(i)
out=v[765].splitlines()
for k in [759,760,761,762,763]:
    file,h=pins[str(k)]
    for s in ('before','after'):
        key=s+' '+Path(file).name
        check(key,out.count(key+' observed '+h+' expected '+h),1)
check('new kernel carries original recurrence', '\n'.join(v[730].splitlines()[167:179])+'\n' in v[759],True)
check('three models only',ast.literal_eval(next(x for x in ast.parse(v[759]).body if isinstance(x,ast.Assign) and x.targets[0].id=='MODELS').value),('AutoBot','NDPNet','Wayformer'))
check('original draw type and generator',all(t in s for s in (v[216],v[759]) for t in ("PCG64(20261115)", "dtype='<i8'")),True)
check('three properties',[n for n in out if n.startswith('T2 property')],['T2 property '+str(i)+' PASS' for i in (1,2,3)])
for a,n in [('models',144),('pairs',450)]:
    check(a+' leaves',out.count(a+' number of leaves '+str(n)),1)
    line=next(s for s in out if s.startswith(a+' all points '))
    r=float(line.split(' observed ')[1].split(' expected ')[0])
    print('observed',r,'expected <=',1e-9)
    check(a+' within limit',0<=r<=1e-9,True)
for tag,want in zip(['mean H after gate','mean matched left','mean matched right','direct matched difference','H/E'],[11/3,26/9,40/9,-14/9,11/60]):
    line=next(s for s in out if s.startswith(tag+' observed '))
    actual=float(line.split(' observed ')[1].split(' expected ')[0])
    print(tag,'observed',actual,'expected',want)
    check(tag+' within limit', abs(actual-want)<=1e-9,True)
neg=[('same size wrong key','bijection'),('fold substitution','fold'),('wrong intersection','intersection'),('fourth model','three'),('missing R','menu'),('wrong eligibility','mask'),('gate flip','seed'),('different draw','draw-id'),('different seed pin','seed-draw')]
neg.extend((q,'aggregate-only') for q in ('extra field','average budget','short always left','drop nonpositive','maximize after seed mean','H denominator','mean ratios','subtract endpoints'))
for tag,why in neg:check(tag,out.count(tag+' observed '+why+' expected '+why),1)
for tag,want in [('empty resample',[1,None]),('zero E ratio',{'point':None,'A95':None,'invalid_draws':5}),('zero E gain retained',0.)]:
    line=next(s for s in out if s.startswith(tag+' observed '))
    check(tag,ast.literal_eval(line.split(' observed ')[1].split(' expected ')[0]),want)
for m in (1,3,7,15,777,1003):
    for tag,want in [('long one positive m=',17*m/1003),('weight m=',1.)]:
        name=tag+str(m)
        value=float(next(s for s in out if s.startswith(name+' observed ')).split(' observed ')[1].split(' expected ')[0])
        print(name,'observed',value,'expected',want)
        check(name+' within limit',abs(value-want)<=1e-9,True)
check('test child',out.count('child exit observed 0 expected 0'),1)
for i in (765,769):
    check('closure '+str(i),v[i].strip().splitlines()[-1],'exit observed 0 expected 0')
check('post',sha(script.read_bytes()),sys.argv[1])
