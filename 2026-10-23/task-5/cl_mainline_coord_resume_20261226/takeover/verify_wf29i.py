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
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "4038": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "4200": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_resume_29i.json",
  "1c4b42cccadab2712de105a5409ee88cdf4b39cef7305fd37670d5a1b1574e02"
 ],
 "4201": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12765_10.4.42.241/meta.json",
  "cbebeea7bdfc069fbb0e933c7e287ae674ad63282a6d0ef9ee059bf00c38c474"
 ],
 "4214": [
  "cl1328_wf_origin/p12_29h/fit_h/HANDOFF_WF_FIT_29H.md",
  "73d44a406f975319c387d584cd8da7c6a408b4ef7a4e960af524069e9c3ed872"
 ],
 "4215": [
  "cl1328_wf_origin/p12_29h/fit_h/CLAIMS_HANDOFF_WF_FIT_29H.txt",
  "d7302456da2939bc501d8f0eec1a9fe72bf685c3f24e38c6710b557ff8d09b81"
 ],
 "4222": [
  "cl_mainline_coord_resume_20261226\\takeover\\RESUME_PRIMARY_29I_r2.md",
  "28d154b6a7a86cbee459adc097e85544790422bf3e38aed36c1df5100f9e5180"
 ],
 "4223": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESUME_PRIMARY_29I_r2.txt",
  "97bbd1b5dcec7d0675c3dcb70203f94b2c77f777609f766851ae3b21f98ca460"
 ],
 "4250": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/preflight_241.sh",
  "5ecd02e156d8ea3c55da5e15c7ea1365c550c3c97e5ab4dc35bb79178cf65a09"
 ],
 "4251": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/records/request_r2.txt",
  "b06c05b19bb850da24f3ffea321dd83f683b8d3f08082c10650a517689587b01"
 ],
 "4252": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/records/outer_request_r2.txt",
  "13785e2138f81494bf60df1e53847e88c5273b981a10fdad2b1050953bab4659"
 ],
 "4253": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/records/request.diff",
  "fc1492a10fa46a6968586bb243c72dc6d30f66f43e7f398d1f429faf3ba8290d"
 ],
 "4254": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/recipe.py",
  "a10ecfcc29352fb88543bbf425733b1aca9c37ac9b99bbe21b79bc375c18f449"
 ],
 "4255": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/records/recipe.txt",
  "3e869d7c8a11caa98036be48b01df207b028316514c38141ffcec4cf2cb95b82"
 ],
 "4256": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/SCOPE.txt",
  "63372fe938fc5666a06950fa13a4fec74191e9ea01c0332f7a4804a920483765"
 ],
 "4257": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/CAUSE_REQUEST.txt",
  "c83467591aebcde42f19c8a63ef7a7273d1e986935ae29b5dafbc8b32dd55c5b"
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

for j in [4222,4214]:pair(j)
s=v[4250].splitlines()
check('tested',pins['4250'][1],'5ecd02e156d8ea3c55da5e15c7ea1365c550c3c97e5ab4dc35bb79178cf65a09')
check('wrapper and acceptance',all(pins[str(i)][1] in v[4252] for i in [4250,4251,4257]),True)
for k in (4251,4255):check('test'+str(k),v[k].strip().splitlines()[-1],'RESULT: PASS')
check('no data action',s[-1],'WF_P12_29I')
a=ast.parse('\n'.join(s[5:-1]))
d=json.loads(s[6].split('=',1)[1])
check('manifest',sorted(d['code']),['adapter','history','ledger','storage'])
check('stat only',sorted(d['fixed']),[x+'_'+y for x in ('06','07','08') for y in ('HEADER','INDEX')]+['F','cache','excluded','stage'])
check('fixed branches',sorted(ast.unparse(x) for x in ast.walk(a) if isinstance(x,ast.Call) and ast.unparse(x.func)=='fixed'),sorted(["fixed(p)","fixed(root + 'FILES.json', True)","fixed(root + rel, True)"]))
check('stop before read',v[4250].index('if not software:')<v[4250].index('with os.fdopen'),True)
check('data authorization absent','input_digests_checked=False,read_authorized=False' in v[4250],True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
