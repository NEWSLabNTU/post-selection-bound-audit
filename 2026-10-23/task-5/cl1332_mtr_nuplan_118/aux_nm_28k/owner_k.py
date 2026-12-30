"""28K. PC administrative records, no follow-through of links or filesystem discovery."""
from pathlib import Path
import hashlib,sys,json,html,re
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "C3600": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_and_status_28k.json",
  "4a60ed2d7126775e83420448d1a28c6724e91efaf28a9a8d71249b4bec025adb"
 ],
 "C3530": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_40_DEPENDENCIES_28J.html",
  "c02916c706c00a23e9dd28b5635707d21a194f2295e681cd0191215f894ada4c"
 ],
 "C3532": [
  "cl_mainline_coord_resume_20261226/takeover/records/check_receipts_28j.txt",
  "4ff6cbbd6099390ad38e6b00a6af7cf862aa6b9dc0da1ff4eba8f59e860ab05a"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/owner_k.txt').open('x',encoding='utf-8') as out:
    def log(*a):print(*a,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def read(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b.decode('utf-8-sig')
    def self_check():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    self_check()

    owner=json.loads(read('C3600'))
    log("C3600 field names only",list(owner) if isinstance(owner,dict) else type(owner).__name__)
    def project(v,name=''):
        if isinstance(v,dict):
            for k,t in v.items():
                if not re.search('assistant|other|private|held|restricted|thread|path|hash|digest|log',k,re.I):
                    project(t,k)
        elif isinstance(v,list):
            for t in v:project(t,name)
        elif isinstance(v,str) and len(v)<1600 and re.search('用户|执行|实跑|开工|并行|原岗|原任务|启动|补证|派发|MTR nuPlan',v) and not re.search(r'[/\\]|sha256|\.json|\.md|封存',v,re.I):
            log('C3600 owner/context observed',name,v[:600])
    project(owner)
    board=read("C3530")
    cells=[]
    for row in re.findall(r'<tr\b.*?</tr>',board,re.I|re.S):
        cols=[' '.join(html.unescape(re.sub('<[^>]+>',' ',a)).split()) for a in re.findall(r'<t[dh]\b[^>]*>(.*?)</t[dh]>',row,re.I|re.S)]
        if cols and any(re.search(r'\bN(?:07|08|09|10)\b',c) for c in cols[:2]):
            cells.append(cols[0])
            log("C3530 selected administrative cells observed",[c[:440] for c in cols if not re.search(r'[/\\]|[a-f0-9]{32}',c)][:10])
    log('C3530 row selector N07..10 observed',cells,'not an eligibility test')
    r=read('C3532')
    for i,line in enumerate(r.splitlines(),1):
        if re.search(r'C351[6789]\b|HANDOFF_NM(10_PARENT)?_28J',line) and len(line)<800:
            log("C3532 receipt pointer observed",i,line)
    self_check()
    log("Administrative observation only. No linked sources opened.")
print("28K assigned owner and administrative projection recorded")
