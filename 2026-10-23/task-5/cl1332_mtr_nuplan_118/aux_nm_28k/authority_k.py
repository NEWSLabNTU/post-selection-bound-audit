"""28K. PC administrative records, no follow-through of links or filesystem discovery."""
from pathlib import Path
import hashlib,sys,json,html,re
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "C3720": [
  "cl_mainline_coord_resume_20261226/takeover/AUX_BOARD_20261228_r11.html",
  "42bced69bb4984845086581b01b7bc67cd8f6580cb637bb75166f995299aae42"
 ],
 "C3721": [
  "cl_mainline_coord_resume_20261226/takeover/ORDER_AUX_NUPLAN_DEV_INDEX_20261228.md",
  "9a54bd49a04d012526c36e33b6114721ef1e7b29d10de4c9ce230d22b0f045c7"
 ],
 "C3722": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_AUX_NUPLAN_DEV_INDEX_20261228.txt",
  "07e029c1c37a874dc38e6870f77377f180153b5b509731c28062e78ef1d8a389"
 ],
 "C3723": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.md",
  "de2e90067bf43dc0d5e2a98608e608c39c4ec37ec8ec8c61d1986f57e4b4db40"
 ],
 "C3724": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.txt",
  "f92252043ee8ea44327ec746746bf78574607361ad35ad23cbb83619ce826184"
 ],
 "C3725": [
  "cl_mainline_mtr_nuplan_dev_20261226/GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md",
  "c7a508bfb2102d0b1266a498b307ffac081aedd20feb4b35eb1c7eea1e80bfc8"
 ],
 "C3726": [
  "cl_mainline_mtr_nuplan_dev_20261226/CLAIMS_GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.txt",
  "5d281853bf7c2570a96423dc22287b3dab3b3278586e5faf5307dae330497292"
 ],
 "C3727": [
  "cl1332_mtr_nuplan_118/DISPATCH_MTR_NUPLAN_118_20261222.md",
  "ed96ae0291a6681f58e78781a91dbd07da1d7a81389f86472d855b480113ede4"
 ],
 "C3728": [
  "cl1332_mtr_nuplan_118/exec/CLAIMS_REPORT_MTR_NUPLAN07_LEDGERS_118_20261224_r2.txt",
  "538970b31abe55dd58ab5c8461a279bc3e2f68ec9ccd59e43abfe3ecf80f47b7"
 ],
 "C3729": [
  "cl1346_mtr_nuplan08_release_20261225/RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md",
  "eb1247cbccad9b486565b18201a64902b3771ace05ee50a2b32c7a95c5cbd616"
 ],
 "C3730": [
  "cl1332_mtr_nuplan_118/exec/CLAIMS_REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.txt",
  "b81863d2a71a084084035e2b2abe292c39f9a06c11a76607d68ef7c33a1bb9b8"
 ],
 "C3731": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/DELIVERY_CL1017_27_31_S06_PACKAGES_AND_CHAINS_20261212_r2.md",
  "d56c68d50aaf59abc8fd3abc9d44e0cde00c907d7b2efe9833be35edcfccecdd"
 ],
 "C3732": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_AUX_28J_r2.md",
  "e0bf5f2cc9448abc815b43bbbd6908a2450eb80322cc575249271a4aa9bb5d5b"
 ],
 "C3733": [
  "cl_mainline_coord_resume_20261226/takeover/records/source_links_28j.json",
  "914ec328aa5debc96996385b3ca4150f373b28901a6f9dce2e5e1cc9fe277aa5"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/authority_k.txt').open('x',encoding='utf-8') as out:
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

    def pair(d,c):
        r=read(c).splitlines()
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return read(d)
    def select(k,t,rx,lines=(),cap=470):
        for i,line in enumerate(t.splitlines(),1):
            if line.startswith(chr(96)*3+'claims'): break
            if not (i in lines or (rx and re.search(rx,line,re.I))):continue
            if re.search(r'封存|留出|拒件|旧拒|受限|私表|\\ssh_log|日志载荷|\.npy|\.pkl|[\\/]records[\\/]|^\s*C\d+\s*\|',line,re.I):continue
            if not line.strip():continue
            x=re.sub(r'([0-9a-f]{64})','[digest]',line,flags=re.I)
            x=re.sub(r'\x60[^\x60]*[\\/][^\x60]*\x60','[path]',x)
            log(k,'source line',i,x[:cap])
    log('Administrative extracts only. Exact pins expected. No search of folders, dereference or job execution.')
    for k,m in [('C3721','C3722'),('C3723','C3724'),('C3725','C3726')]:
        t=pair(k,m)
        select(k,t,{'C3721':r'NM\b|N07|噪声|MTR|118','C3723':r'四笔|四套|噪声|实读|本次|评分|许可|^Action','C3725':r'噪声|评分|本批|四笔|四次|实读|此次|^Action|另单|另批|本人|签署'}[k])
    b=read("C3720")
    for i,line in enumerate(b.splitlines(),1):
        for m in re.finditer(r'\["N(?:07|08|09|10)",\s*"MTR",',line):
            row,_=json.JSONDecoder().raw_decode(line[m.start():])
            log("C3720 source line",i,'original board entry',row[:9])
    for k,c,ns in [('C3727','C3728',(4,6,10,46,48,49,57,59,68)),('C3729','C3730',(4,7,11,13,14,23,24))]:
        doc=read(k)
        select(k,doc,'噪声|noise',ns)
        rr=read(c).splitlines()
        eq(c+' last',rr[-1],'RESULT: PASS')
        for i,row in enumerate(rr,1):
            if pins[k][0].split('/')[-1] in row:
                log(c,'administrative line',i,'references',k,'original digest in line',pins[k][1] in row)
            if row.startswith('draft sha256 after fill: '):log(c,'administrative line',i,'has document reference',True)
    cat=read('C3731')
    select('C3731',cat,r'统筹|签发|噪声.*放行|签字|审批|批文|另行|许可|^Action|约束|不含|不读|不启|交给|移交|收件|释放')
    new=read('C3732')
    select("C3732",new,r'NM\b|N0[789]|N10|A04|MTR 开发|MTR nuPlan')
    links=json.loads(read('C3733'))
    log("C3733 administrative field names",list(links)[:30] if isinstance(links,dict) else type(links).__name__)
    def match(x,key=''):
        if isinstance(x,dict):
            for k,v in x.items():
                if not re.search(r'path|token|protected|log|sha|sealed|private',k,re.I):match(v,k)
        elif isinstance(x,list):
            for v in x:match(v,key)
        elif isinstance(x,str) and len(x)<750 and re.search(r'\bNM\b|A04|MTR nuPlan|MTR 开发|nuPlan 开发|开发集.*共同|共同.*开发集',x,re.I) and not re.search(r'[\\/]|[a-f0-9]{32}|日志|封存|留出|受限|私表',x):
            log("C3733 potential shared or NM scope only",key,x[:370])
    match(links)
    self_check()
    log("Quoted process scopes only. Neither release remainder nor research data observed.")
print("28K administrative authority trail recorded")
