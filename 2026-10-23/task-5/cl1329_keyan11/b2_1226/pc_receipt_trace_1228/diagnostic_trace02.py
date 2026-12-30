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
s=(D/'records/upstream_trace02.txt').read_text('utf-8-sig').splitlines()
print(*s[-11:],sep='\n')
for p in [A/'RECEIPT_WOMD_FOUR_FIELDS_PC_20261227.md',A/'RECEIPT_WOMD_FIRST_ID_241_20261227.md',A/'RECEIPT_CARD27_BYTE27_20261227.md',D.parent/'pc_fields_four_1227/HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md',D.parent/'pc_byte27_1227/HANDOFF_BYTE27_CARD243_PC_20261227.md']:
    print('source',p.name)
    for i,l in enumerate(p.read_text('utf-8-sig').splitlines(),1):
        if re.match(r'^C(1808|1809|1810|1811|1855|1856|1970|1971|2097|2098) ',l) and 'cl1329_keyan11' in l:print(i,l)
