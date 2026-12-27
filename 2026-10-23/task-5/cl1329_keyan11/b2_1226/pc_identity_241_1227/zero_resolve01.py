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
orders=[["RESOLVE_W4ID241_DOC_20261227","722ea30974c0ab46c285c17f55c8313ccf83b07285e24e25c965c68177737c3f","19bc718712c6e13e0fc86a87cd5f2c85d0d71c92684714e4e0dc5667b7c78a64"],["DISPATCH_WOMD_FIRST_ID_241_20261227","5f89a5f95d0a5304cae96f124276395fe112c1d48351a2dd5df8747a2c6a53ac","090f1f1e3786fa5ad2c870e71cf099187fd683a350dbd8e9c444451c1cad0113"]]
d1,d2=[pair(A/(s+'.md'),h,c) for s,h,c in orders]
for d in [d1,d2]:
    for i,s in enumerate(d,1):print(i,s)
