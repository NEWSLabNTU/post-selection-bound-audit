from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
import json,re
lines=read(T/'cl1329_keyan11/b2_1226/b2_item4b_01.py','b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683')
doc=read(T/'cl_mainline_coord_resume_20261226/takeover/AUX_BOARD_20261228_r10.html','8983347b742589d4fb9d4f8861f4a0d3115f4c12239586dc64501379b175b565')
for k in ('A09','A10','A11','A24','A25','A26','A27'):
    raw=doc[28]
    pat='["'+k+'",'
    ck(k+' index',raw.count(pat),1)
    i=raw.index(pat)
    row,_=json.JSONDecoder().raw_decode(raw[i:])
    ck('row',row[0],k)
    print('scope',k,'L29',i+1,row[2],row[5])
for a,b in [(168,423),(451,555),(620,735),(827,844),(847,1259)]:
    print('source span',a,b)
    for i in range(a,b+1):
        s=lines[i-1].strip()
        if not s or re.search(r'(?i)dense|mtr|[a-f0-9]{32}|/mnt/|/home/|[A-Z]:\\',s):continue
        if re.search(r'\d+\.\d{4,}',s) and not re.search(r'percentile|quantile|assert|isclose',s):continue
        print(i,s)
print('RESULT: PASS')
