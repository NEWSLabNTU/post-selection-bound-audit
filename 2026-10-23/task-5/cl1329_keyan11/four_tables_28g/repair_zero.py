from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise SystemExit(1)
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
r=pair(A/'REPAIR_PACK_COUNT_28G.md','04ec91c78812e9cc259588273e43c4b1279cc2b0a03daa43e665197e3c723143','567b5f6706de33d3269af5cf5c56dac56be13f47dbdd7a57ffad1339af279fe1')
print('\n'.join(r))
pair(A/'DISPATCH_THREE_WOMD_ORIGINAL_28G.md','d0239b3a233f16962b1505a4d6035143b35b32855ab4ac0f1add960673192336','19649cbf857e16f1502e340349500e5988f854fb8a150f7b75cbbd89f2c79001')
read(T/'cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md','32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd')
read(D/'pack_g.py','1cf7dae85c5832c219b6dc7fc513cad1dffd7fd5a4ddf9d25c8b023d5e128905')
read(R/'pack_g.txt','adbd01c4d9ee8a373c687234a9a44200b3aeb35ac1dd3c4672b8b47102d581ba')
ck('request exists',(D/'request28g.sh').exists(),False)
print('RESULT: PASS')
