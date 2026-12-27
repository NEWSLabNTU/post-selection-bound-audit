"""Before first execution, correct the token index for the lower limit from the A95 label to its following value. Criteria unchanged. Only compare already cited aggregate lines of two older models. No MTR files or velocity interface."""
from pathlib import Path
import sys,re,hashlib
from decimal import Decimal as D
def pin(b):return hashlib.sha256(b).hexdigest()
def eq(k,x,y):
    print(k,'observed',x,'expected',y)
    if x!=y: raise AssertionError(k)
def me():eq('self',pin(Path(__file__).read_bytes()),sys.argv[1])
me()
p={"C900":["cl_mainline_threeway_20261226\\JUDGEMENT_CODEX_SPEED_AND_CALIBRATION_20261227.md","9ed6f2a512c0fd9688aa708bca91746009046ba12fcc7fd42359052b37bedfeb"],"C901":["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX02_BASE_VS_S.md","9aed0eab34f54019c21e11ff580967d7a3188144cbbe8fe274513b27a267fd6a"],"C911":["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md","338591f39bff233c72062533f2ab0645792b55e96cd248b08572e98e1c0784ce"],"C912":["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX01_READING_AND_TIES.md","e90bf999a9de1a74882c9bdebe1b6aa0ebb699685c1b512a9101d991a729089e"],"C941":["cl_mainline_private_20261226\\fixed_decisions_20261227\\SPEED_AND_CALIBRATION_REVIEW_20261227.md","556a8e61d11cfe8d42e18d443f229c082593e9ebec75a37bab10e1c1dea65b4e"],"C944":["cl_mainline_private_20261226\\fixed_decisions_20261227\\records\\layer_choice.txt","f1653698b00553fe900aa62ce64d7b800d20dff1862ebe3e3cc405435cb3ef3b"]}
t={}
for k,(name,h) in p.items():
    raw=Path(name).read_bytes()
    eq(k,pin(raw),h)
    t[k]=raw.decode('utf-8-sig')
rows=[s.split() for s in t['C944'].splitlines() if re.match(r'^v[0-9] n ',s)]
eq('two models',len(rows),20)
for j,name in enumerate(('AutoBot','NDPNet')):
    a=rows[10*j:10*j+10]
    expect=next(s.split('|')[2:6] for s in t['C900'].splitlines() if s.startswith('| '+name+' |'))
    eq(name+' levels',[r[0] for r in a],['v'+str(i) for i in range(10)])
    for label,(start,end),ref in zip(('low','middle','high','all'),((0,3),(3,7),(7,10),(0,10)),expect):
        sub=a[start:end]
        n=sum(int(r[2]) for r in sub)
        value=sum(D(r[r.index('S-best')+1])*int(r[2]) for r in sub)/n
        eq(name+' '+label+' n '+str(n),value.quantize(D('.001')),D(re.fullmatch(r'\s*([+−-]?\d+\.\d+)(?:\s*(?:\[[CN][0-9]+\])+)?\s*',ref).group(1).replace('−','-')))
    if j==1:
        for k in ('S-C','S-CG'):
            eq(name+' low '+k+' lower above 0 per level',[float(r[r.index(k)+4].split(',')[0])>0 for r in a[:3]],[True]*3)
# Pure algebra, invented scalar errors. Use same wrong arm twice and the equality still holds.
def closure(base,student,combined,s):
    return (base-s,(base-student)+(student-combined)-(s-combined))
eq('correct',closure(4,3,1,2),(2,2))
eq('internally consistent substitute',closure(1,3,1,2),(-1,-1))
eq('direct from independently keyed base vs substitute',closure(4,3,1,2)[0]==closure(1,3,1,2)[0],False)
me()
