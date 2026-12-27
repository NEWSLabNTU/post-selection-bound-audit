from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

from difflib import unified_diff
dispatch=root/'cl_mainline_coord_resume_20261226/takeover'
b=(dispatch/'POSTJOINT_PLAN_HEADER_20261227.md').read_bytes()
ck('change order',sha(b),'b46b7e9348c1db9484a49a63c312daa02b869d0f448c5e231d336ab4f17dab80')
pins={k:(root/p,h) for k,p,h in re.findall(r'(?m)^(C\d+) \| sha \| T5\\([^|\r\n]+?) \| ([a-f0-9]{64})\s*$',b.decode('utf-8-sig'))}
files={}
for k in ['C91','C90']+['C'+str(j) for j in range(501,508)]:
    path,h=pins[k]
    files[k]=path.read_bytes()
    ck(k+' '+str(path),sha(files[k]),h)
    if k=='C91':
        ref=files[k].decode('utf-8-sig').splitlines()
        ck('original end',ref[-1],'RESULT: PASS')
        ck('original after fill',[v for v in ref if v.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+pins['C90'][1]])
ck('no test output yet',(rec/'check27.txt').exists(),False)
ck('unchanged document checker',sha((rec/'docs27.py').read_bytes()),'47da9d9a30a19679395318cd636ca4eb900db9e787664ce94542b84c6fe19d9c')
orig=files['C501'].decode('utf8').splitlines(keepends=True)
old='|性质与来源|通过例和预期|单字段反例和拒绝点|'
ck('original header',orig[12].strip(),old)
reason='line 13: expectation without claim tag: '+old
ck('only original refusal',files['C502'].decode('utf8').splitlines()[-3:],['flags: 1',reason,'RESULT: REFUSE'])
ck('first transcript',reason in files['C503'].decode('utf8'),True)
say('Reason: header reference missing. This revision supersedes the refused plan only. No input, test, source or expected value changes.')
draft=orig.copy()
draft[4]=re.sub(r'(?<=台北 )\d{4}-\d\d-\d\d \d\d:\d\d','{{NOW}}',draft[4]).replace(' [C90]。',' [C90]。本版取代未通过文证的 PLAN_PC27.md，仅为表头补核对脚本的出处，其余验收内容不变 [C95]。')
draft[12]=draft[12].replace('通过例和预期','通过例和预期 [C95]')
ck('changed lines',[i for i,(a,z) in enumerate(zip(orig,draft),1) if a!=z],[5,13])
ck('only header attribution',draft[12].replace(' [C95]',''),orig[12])
ck('properties through claims identical',draft[13:]==orig[13:],True)
ck('timestamp placeholder',draft[4].count('{{NOW}}'),1)
say(''.join(unified_diff(orig,draft,fromfile='PLAN_PC27.md',tofile='PLAN_PC27_r2.md')))
f=home/'PLAN_PC27_r2.md'
body=''.join(draft).encode('utf8')
with f.open('xb') as h:
    h.write(body)
ck('new draft',sha(f.read_bytes()),sha(body))
ck('after',sha(src.read_bytes()),sys.argv[1])
