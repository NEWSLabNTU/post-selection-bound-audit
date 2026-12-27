"""Only PC evidence and synthetic outputs, no imports from the candidate."""
from pathlib import Path
import difflib,hashlib,re,math,ast
root=Path(__file__).resolve().parents[2]
def check(k,x,y):
    print(k,'observed',repr(x),'expected',repr(y))
    if x!=y:raise AssertionError(k)
def take(p,h):
    raw=(root/p).read_bytes()
    check(p,hashlib.sha256(raw).hexdigest(),h)
    return raw.decode('utf-8')
files={
 "C01": [
  "cl1331_wf_nuplan_142\\pc_join_fault_1226\\ACCEPTANCE_FAULT.md",
  "a2fce9dcedfff5e45687f1a2de1bdd9d81ef51a09d71c62b122ceeec4f826302"
 ],
 "C02": [
  "cl1331_wf_nuplan_142\\pc_join_fault_1226\\fault_case.py",
  "d07331fbf5edfd9ec11cc32f09e4910e3c1892efefc76861f0ac42a3fcca3698"
 ],
 "C03": [
  "cl1331_wf_nuplan_142\\pc_join_fault_1226\\repair.diff",
  "bac221e0fa5611b7fc3d5ab756ad73a6a062c0c10f5e8f32fddd1556f4f5df2d"
 ],
 "C04": [
  "cl1331_wf_nuplan_142\\pc_join_fault_1226\\three_join.py",
  "089b33085ed84eb9187c08123c4d50d6f55fb2b828b1b3539a3c1599d549dbea"
 ],
 "C05": [
  "cl1331_wf_nuplan_142\\pc_join_fault_1226\\join_pc.py",
  "3b8c06247ea918a4b2a39b55e54b4b22c2739f0912bd53708180c83e2c805f38"
 ],
 "C06": [
  "cl1331_wf_nuplan_142\\pc_join_fault_1226\\final_join.py",
  "f31412bae9f29530de54e846519559d107ea9637afdbb7de1535f0edb012083e"
 ],
 "C07": [
  "cl1331_wf_nuplan_142\\pc_join_fault_1226\\records\\sources.txt",
  "ab21167f248d8598d1addd80dce562618a40ec3084af1c929f71803c541fb909"
 ],
 "C08": [
  "cl1331_wf_nuplan_142\\pc_join_fault_1226\\records\\fault_first.txt",
  "dff7bf358281a8edca3340608722c0027f30ecc9e05e65b5e142244f42203848"
 ],
 "C09": [
  "cl1331_wf_nuplan_142\\pc_join_fault_1226\\prepare_fault.py",
  "3193b957aba4b975ec0f5dc8b07913098991b9b001cdaba3d00af49977789b21"
 ],
 "C10": [
  "cl_mainline_coord_resume_20261226\\takeover\\WF_JOIN_PC_ACCEPT_AND_REPAIR_20261226_r2.md",
  "84fa08d62bbd5129d100ff14c627c67cf69ed7ae63c4df6287a1dcd91915538d"
 ],
 "C11": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_WF_JOIN_PC_ACCEPT_AND_REPAIR_20261226_r2.txt",
  "01361794c4091fdc98049e99c3a4096ea48911ad608a8903a382f9bdcf1a93a8"
 ],
 "C84": [
  "cl1331_wf_nuplan_142\\pc_join_1226\\pins.tsv",
  "17790a126b6b19c1130f5c9a1063cf40268b504858b10f87f9b1d06829355019"
 ],
 "C86": [
  "cl1331_wf_nuplan_142\\pc_join_1226\\three_join.py",
  "4b69b0cfbbcc6bb1247853e83fbe1ff589d9f7ecc30571c47cb06bc8817741f0"
 ],
 "C89": [
  "cl1331_wf_nuplan_142\\pc_join_1226\\final_join.py",
  "e2f2310e9eda70d1fed791adba352b3d8a554ad7d7b7ff2ad62ea2454f6cc18f"
 ],
 "C90": [
  "cl1331_wf_nuplan_142\\pc_join_1226\\join_pc.py",
  "a44187c54d678792514b9aa8e7c8dc1feba4e94e70b849764474b0e0c04d8554"
 ],
 "C92": [
  "cl1331_wf_nuplan_142\\pc_join_1226\\synthetic_join.py",
  "64ab709c68b3cb16c8658136149299813bfbe2008c8a006c9b6771f01bd1bd21"
 ],
 "C93": [
  "cl1331_wf_nuplan_142\\pc_join_1226\\records\\synthetic.txt",
  "ae9c672decbe376753c8dee54b6f743001add2a1378766493efc5ef0f95ee219"
 ]
}
src={k:take(*pair) for k,pair in files.items()}
check('receipt',src['C11'].splitlines()[1],'draft sha256 after fill: '+files['C10'][1])
check('receipt last',src['C11'].splitlines()[-1],'RESULT: PASS')
check('rows on old list',len(src['C84'].splitlines()),29)
deps={}
for line in src['C84'].splitlines():
    name,p,h=line.split('\t')
    check('prefix',p[:3],'T5\\')
    take(p[3:],h)
    deps[name]=h
delta=[]
for a,b in (('C86','C04'),('C89','C06'),('C90','C05')):
    name=Path(files[a][0]).name
    delta.extend(difflib.unified_diff(src[a].splitlines(True),src[b].splitlines(True),
                 fromfile='pc_join_1226/'+name,tofile='pc_join_fault_1226/'+name))
check('complete three-source delta',hashlib.sha256(''.join(delta).encode()).hexdigest(),files['C03'][1])
for k in ('C02','C03','C04','C05','C06'):
    check('plan records '+k,files[k][1] in src['C01'],True)
for line in src['C07'].splitlines()[:-1]:
    k,t=line.split(' observed ',1)
    actual,expected=t.split(' expected ',1)
    check(k,actual,expected)
check('generation',src['C07'].splitlines()[-1],'PASS source binding and draft production only')
def parsed(line):
    k,v=line.split(' observed ',1)
    actual,expected=v.split(' expected ',1)
    return k,actual.replace('np.int64(0)','0'),expected
z=src['C08'].splitlines()
check('length',len(z),89)
check('phase markers',[x for x in z if ' observed ' not in x],
      ['BEGIN normal','BEGIN fault','PASS two scoped properties / synthetic PC only / no other run'])
d={}
for line in z:
    if ' observed ' not in line:continue
    k,x,y=parsed(line)
    if y.endswith(' absolute tolerance 1e-9'):
        print(k,'observed',x,'expected',y)
        if not abs(float(x)-float(y.split()[0]))<=1e-9:raise AssertionError(k)
    else:check(k,x,y)
    d[k]=x
check('distinct comparisons',len(d),86)
for key,alias in [('toy helpers','C92'),('C84','C84'),('fault_wire','C05'),('fault_final','C06'),
                  ('fault_three_normal','C04'),('fault_three_fault','C04'),('fault_three_control','C04')]:
    check('loaded '+key,d[key],files[alias][1])
for line in z[2:21]:
    key,x,_=parsed(line)
    check('loaded '+key,x,deps[key])
before={k:x for k,x,_ in [parsed(v) for v in src['C93'].splitlines() if ' observed ' in v]}
for tag in ('normal','fault'):
    check(tag+' raw',d[tag+' draw bytes'],before['donor bytes'])
    check(tag+' primary',d[tag+' primary retained'],before['main unchanged'])
check('old normal',d['normal prior retained'],before['old v2 v1 output unchanged'])
for key in ('20261006','20261007','20261008','shared3'):
    check('amount '+key,d[key+' original forced amount'],before[key+' original denominator'])
check('independent',sorted(k.split(' ',1)[1] for k in d if k.startswith('independent ')),
      sorted(('primary','original_menus','menu_service','healthy_calibration','healthy_forced','transfer','bilateral')))
check('healthy and affected counts',ast.literal_eval(d['fault usable rows']),(0,62,62))
r=ast.literal_eval(d['fault release and later valid pools'])
check('first and subsequent',r,([(20261006,0,('SyntheticCalibrationError','_calibrated'))],59))
check('matched trace',ast.literal_eval(d['fault confirmation']),
 ['primary','private','verified','predictions','draws','old arithmetic','released','prior returned','supplement'])
for name in ('20261006','shared3'):
    check(name+' no imputation',ast.literal_eval(d[name+' dependent']),
       {'status':'unavailable','reason':'upstream calibration failure'})
for k,reason in (('wrong donor on fault','donor order'),('wrong donor on next live seed','donor order'),
                 ('wrong next key after fault','selected order'),('spent after fault','already consumed')):
    check('reject '+k,ast.literal_eval(d[k]),('Conflict',reason))
for typ in ('PermissionError','IdentityError'):
    check('guard '+typ,ast.literal_eval(d['latched '+typ]),(True,True))
print('PC only: reconciled first synthetic output and 3-source diff. Real data and services excluded.')
