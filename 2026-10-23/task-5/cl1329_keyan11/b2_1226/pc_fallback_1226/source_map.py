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
def pair(p,h,c,suffix=''):
    r=read(p.with_name('CLAIMS_'+p.stem+suffix+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
doc=pair(A/'DISPATCH_FALLBACK_PC_20261226.md','c966943896b750615e8b8059c5c37929423dc4eb2dae75a0723bb0e14577f4c1','0b97ea805fa913f71eb583ce70373476a666d27f9f37401ae7de9fba8a320e07')

r={}
for item in doc[23:43]:
    key,ty,f,h=item.split(' | ')
    p=T/f[3:]
    ck(key+' bound',hashlib.sha256(p.read_bytes()).hexdigest(),h)
    r[key]=(p,h)
for m,n in (('C01','C02'),('C09','C10'),('C11','C12')):
    data=r[n][0].read_text(encoding='utf-8-sig').splitlines()
    ck(n+' tail',data[-1],'RESULT: PASS')
    ck(n+' binding',data[1],'draft sha256 after fill: '+r[m][1])

B=D.parent
def lines(w,t,indices):
    for i in indices:print(w,'L'+str(i),t[i-1])
for k,I in {
    'C04':[67,68,69,70,76,619,621,628,629,630,632,633,635,649,650,651,652,726,728,729,733,734],
    'C08':[106,263,266,275,280,287,293,294,295,296,299,300,301,305,306,317,319,333,336,337,338,342,
           350,362,365,366,379,380,387,388,389,390,394,398,417,419,420,451,463,465,468,469,470,472,476,
           487,500,501,503,504,878,880,895,897,898,937,998,1021,1161,1166,1167,1175,1229,1231],
    'C17':[494,505,510,515,522,534,535,538,540],'C18':[174,176,191,196,199,204,209,211,212,214,511,514,524,530],
    'C19':[108,110,111,112,113],'C22':[3,4,14,19],'C15':[21]
}.items():lines(k,read(*r[k]),I)
lines('deep',read(B.parent/'deep_1225/deep_02.py','72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2'),[70,71,73,76,77,81,95,169,170,171,172,176,185,191,192,193,195,198,201,203,288,301,332,345,349,353,359,374,375,379])
lines('step',read(B/'pc_handover_1226_01/STEP1_WOMD_R5_20261226.md','ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f'),[64,65,66,67])
lines('4A',read(B/'deliv/B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md','c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9'),[37,38,49,50,51,200,370])
p=B/'make_b2_tables_01.py'
print('C22 direct dependency observed',hashlib.sha256(p.read_bytes()).hexdigest(),'expected local source only, no independent hash given')
lines('display',p.read_text(encoding='utf-8-sig').splitlines(),[69,72,75,79,80])
print('Only source lines, no results or record fields established beyond the cited sources.')
