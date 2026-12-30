from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)

import re
for p,h in [(D.parents[1]/'REPORT_T1_START_20261224.md','0ee000518075ba4186baa5ff3424458a56fd3753eaee41fface6b5cfb3f0c5d9'),(D.parents[1]/'ndp_t1_prelaunch/RELEASE_NDP_T1_FINAL03_20261224.md','2714a4112753e47b8cb43ab0582bbaf670ba1fb8d1e104a8903cbd6c9addfcb0')]:
    lines=read(p,h)
    for i,s in enumerate(lines,1):
        if s.startswith('C42 |') and 'RELEASE_NDP_T1_FINAL03' in s: print(i,'C42 -> RELEASE_NDP_T1_FINAL03_20261224.md')
        if ' | sha | ' in s: continue
        for part in re.split('[。；]',s):
            if not re.search('起跑|科研|统筹|接收|接受|受理|执行方|受托|保管|回执|签收|归档|启动|主线|移交|待交|行政|首颗|六件|accept|交付|登记|交还',part,re.I):continue
            if re.search('受限|样本|研究数|私|真值|标签|Dense|米|收益|评分|误差|区间|数值|分数|^C[0-9]|trace.cuts|密钥',part,re.I):continue
            print(i,re.sub(r'\S+[\\/]\S+|[a-fA-F0-9]{8,}|\d+\.\d+','<omitted>',part)[:225])
print('two named administrative documents only')
