"""Check exact two filenames, header tags and assistant bindings against untouched pins."""
from pathlib import Path
import hashlib,sys,difflib
W=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
old='7a978cde853e24cf568dc2d764c363515cec2a1c2cf6781a33c143edb4951f5f'
new='732dc251196d3d1d66ff0fd7e3d5d21fb5d84edd54874a0f127eb36c4e26c484'
with (W/'records/diff_citations_i.txt').open('x',encoding='utf-8') as f:
    def eq(k,x,y):
        print(k,'observed',x,'expected',y,file=f,flush=True)
        if x!=y:raise SystemExit(k)
    def pin():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    def get(n,h):
        b=(W/n).read_bytes()
        eq(n,sha(b),h)
        return b
    pin()
    a=get('nm10_cases_i.py',old)
    b=get('nm10_cases_i_r2.py',new)
    get('nm10_i.py','0fb5976966db20030a2953913e57f3eb509f3f88ba02766249d66f6db61470b9')
    h=get('PLAN_NM10_28I_r2.md','56380f15288a246b38b4928bcd27fb9129a6f8d1b88497460599c18d403bf7f3')
    want=a.replace(b'PLAN_NM10_28I.md',b'PLAN_NM10_28I_r2.md').replace(b'CLAIMS_PLAN_NM10_28I.txt',b'CLAIMS_PLAN_NM10_28I_r2.txt')
    eq('replacement bytes',sha(b),sha(want))
    eq('two lines',[i for i,(x,y) in enumerate(zip(a.splitlines(),b.splitlines()),1) if x!=y],[8,9])
    print(*difflib.unified_diff(a.decode().splitlines(True),b.decode().splitlines(True),'nm10_cases_i.py','nm10_cases_i_r2.py'),sep='',file=f)
    s=h.decode('utf-8')
    header='| 性质 | 检查脚本 | 正例 | 单字段反例及预期 [C4][C3117][C3120] | 依据 |'
    eq('line 13',s.splitlines()[12],header)
    eq('inserted header refs',s.count(' [C4][C3117][C3120]'),1)
    x=s.replace(' [C4][C3117][C3120]','').replace('nm10_cases_i_r2.py','nm10_cases_i.py').replace(new,old)
    eq('reverse to unchanged first draft, before timestamp',sha(x.encode('utf-8')),'5328ee93ddbff5f3e3ff11cf8ebf0d5f590a81e85c4abcf1c9eb5f8c46be8767')
    print(*difflib.unified_diff(x.splitlines(True),s.splitlines(True),'first pre-fill','new pre-fill',n=0),sep='',file=f)
    eq('first-run output already present',(W/'records/accept_i.txt').exists(),False)
    pin()
    print('RESULT: PASS',file=f)
print('Document header and two reference names only, no acceptance run yet')
