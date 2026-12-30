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
 "4668": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "4783": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/worker_wf_k.py",
  "74247c4156e925360edb918fb63d37317b9647e2861e0a02447ad8def6a44577"
 ],
 "4784": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/stage_k.py",
  "43c592cc27e025ebe5429778c30d8d17da8a3565e8bfda9f425fcac5610ef7d9"
 ],
 "4785": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/WF_29K_STAGE.tsv",
  "91d6144546573582bc5edbd9e3b80b4b0f60d1f78f42206e7792e98e4b384299"
 ],
 "4786": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/WF_29K_RUNTIME.tsv",
  "e7c04c383dfe1503ca6dfeb24529d1290af8b709107ea5b17d00416343579a3e"
 ],
 "4787": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/measured_wf_k.py",
  "42e76f7e2d332a869fcd42dccc12dea66d9589c89b4bcdd91c8185ddca308f78"
 ],
 "4797": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/records/outer_check_k.txt",
  "d0bd1e16c5d9028ab3fc01581b24fc30ec53bedd62d22ea79f44daac1dd4e04a"
 ],
 "4816": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/HANDOFF_WF_29K.md",
  "4b40520e70d8114563dc9c0bd75e076cb757693442266f163ef7ccae98fdec8d"
 ],
 "4817": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfdeploy29k/FILES.tsv",
  "c914a80b23111ecf0ad3a6ad2d112448acd65106d63c11814fd7e654c1f19a0b"
 ],
 "4818": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfdeploy29k/build.py",
  "4044dd2bad3b773b182fa6adecca98c1aac329b236937825828d4f95fc1203d4"
 ],
 "4819": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfdeploy29k/install.py.in",
  "ec42d6ebb90475894e34bc09fa8ab2ac4d3cdec438eb31d15f64123349c314d1"
 ],
 "4820": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfdeploy29k/records/build.txt",
  "d393296d06ff1ffe992071fd35100b7f23230c85be1e02f73c87d6159a49b14a"
 ],
 "4821": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfdeploy29k/request.sh",
  "9c94d97ac64b34cd54187364fd12a3159d3fc537bd3e2ed9f4106c50c95861f5"
 ],
 "4822": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/CLAIMS_HANDOFF_WF_29K.txt",
  "00db419bcdf5aa1f3a7905c93aa499c0a084c15ccbe5fc4823e28ed8028ee645"
 ],
 "4824": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfdeploy29k/test_deploy.py",
  "2c0d60de8ab65cbff017b9ffbcbcc92814f220897224e3e07e24f50e41dd932c"
 ],
 "4825": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfdeploy29k/PLAN.txt",
  "146b155ddc2fab75e86f875e6bc3c36191ee3656612da6edff80c90aa10867a7"
 ],
 "4826": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfdeploy29k/records/test.txt",
  "b1e413e9c104e10b1b79ef8c4fcb51f99c9a40054e3cb787c02a8b32d914b1c3"
 ],
 "4827": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfdeploy29k/records/pre.txt",
  "66af6bc57bcaf5d0ed09b2eceaf6394abd2572d82afee262ca4cc45fed76e379"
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

for j in []:pair(j)
import zlib
check('old refusal retained', 'C194 REFUSED protected-looking path' in v[4822] and v[4822].strip().endswith('RESULT: REFUSE'),True)
tab=[line.split('\t') for line in v[4785].splitlines()[1:]]
check('STAGE',len(tab),32)
check('MAPPING',[(a,b) for a,b,h in tab if a!=b],[(pins['4787'][0],pins['4668'][0].replace(chr(92),'/'))])
r=dict(row.split('\t') for row in v[4786].splitlines()[1:])
check('runtime',len(r),31)
check('runtime refs',r=={b:h for a,b,h in tab[:-1]},True)
check('runtime pins',tab[-1][-1],pins['4786'][1])
source,entry,h=tab[-3]
check('original producer reference',v[4797].count(source+' '+h),2)
check('first control',h in v[4783] and h in v[4787],True)
check('strict length',len(v[4787].splitlines()),len(v[4668].splitlines()))
check('meter only', [j+1 for j,(a,b) in enumerate(zip(v[4787].splitlines(),v[4668].splitlines())) if a!=b],[74])
check('package',dict(l.split('\t') for l in v[4817].splitlines())=={'t5/'+b:h for a,b,h in tab},True)
t=ast.parse(v[4821].split("<<'PY_WF_29K'\n",1)[1].removesuffix('PY_WF_29K\n'))
members=ast.literal_eval(t.body[-2].value)
raw={p:zlib.decompress(bytes.fromhex(s)) for p,s in members}
check('packed',(len(members),len(raw),sum(map(len,raw.values()))),(32,32,225396))
check('packed hashes',{p:sha(data) for p,data in raw.items()}=={'t5/'+b:h for a,b,h in tab},True)
check('test',v[4826].splitlines()[-1].startswith('PASS PC ONLY.'),True)

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
