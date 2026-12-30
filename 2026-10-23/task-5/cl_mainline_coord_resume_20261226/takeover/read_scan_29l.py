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
 "5160": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_AUX_PARALLEL_29L.md",
  "4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41"
 ],
 "5161": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt",
  "e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76"
 ],
 "5280": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_dev/join_dev.py",
  "23477bc01dddc12f0eb94756d5ea5c1c678e3966c11859d3e199b183e2c6f2ae"
 ],
 "5281": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_dev/test_dev.py",
  "3cc086357ed492ee155375687a1addfb1644027929305a7105c595dc71cc04ec"
 ],
 "5282": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_dev/PLAN.tsv",
  "0bfc3ed63f5f77f66425ec701279bb41b14611db157251f943535d6587ef53e9"
 ],
 "5283": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_dev/records/first.txt",
  "a194116b9e9e4b36adfda7104045b113f554257855db686cec754d1794eb8899"
 ],
 "5284": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_dev/records/scan.txt",
  "07a7b54b79759ed42ad0c65171ecf76858c0be07805c9f0be44519f62fae69a7"
 ],
 "5285": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_dev/records/diagnosis.txt",
  "aba4798984600528237fd3b49cfef14d22569087950a3cc3ff2e94b71764e41c"
 ],
 "5286": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_dev/scan.diff",
  "bba0ce7ba7805259d5755ca66af95b6a05113c038d628ea0b4af4b36bbc95ee2"
 ],
 "5287": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_dev/scan_dev_e.py",
  "601f23fa806ca849a3a42cecc6173702851ef1ea638eb5a57760a042fa1b963b"
 ],
 "5288": [
  "cl_mainline_coord_resume_20261226\\takeover\\aux_29l_dev/records/scan_e.txt",
  "bc5c82e785dd7bddf0b54726b216e907b0a475fb4e3fdd18f9b962b788dc6940"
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

for j in [5160]:pair(j)
tree=ast.parse(v[5281])
def one(xs):
    y,=xs
    return y
def fn(t,n):return one(x for x in t.body if isinstance(x,ast.FunctionDef) and x.name==n)
r=fn(tree,'run')
local=fn(r,'call')
check('local function line',local.lineno,142)
check('body',ast.unparse(local.body[0]),'return json.loads(fn(scope, evidence, ref, offers=offers, **dict(kw, **changes)))')
check('provider',ast.unparse(r.body[0].value),'fixture(model)')
check('local returns',sorted(ast.unparse(n.value.elts[0]) for n in ast.walk(fn(tree,'fixture')) if isinstance(n,ast.Return)),['j.autobot','j.mtr','j.wayformer'])
check('call not reassigned',[x.lineno for x in ast.walk(r) if isinstance(x,ast.Name) and x.id=='call' and isinstance(x.ctx,ast.Store)],[])
check('names',[(x.name,x.asname) for x in ast.walk(tree) if isinstance(x,ast.alias) and x.asname in ('j','call')],[('join_dev','j')])
calls=[x for x in ast.walk(tree) if isinstance(x,ast.Call) and ast.unparse(x.func)=='call']
check('lines',sorted(c.lineno for c in calls),[146,178,183,185,188,190,194,214,219,221,222])
check('in run',all(x in set(ast.walk(r)) for x in calls),True)
check('scan reported exact flags',sorted(i for i,k in ast.literal_eval(v[5288].split('destructive/remote ')[-1].split(' expected')[0]) if k=='call'),sorted(x.lineno for x in calls))
check('first',v[5283].strip().splitlines()[-1],'PASS 116 synthetic and source checks')
print('Local references only. Both rejected scanner outputs are retained and have not been run again.')
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
