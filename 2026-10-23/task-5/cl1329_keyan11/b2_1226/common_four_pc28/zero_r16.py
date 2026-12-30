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

doc=pair(A/'DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md','a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b','6f86d153b9863742abc0a16bd24df571361928c950e37106b2e0189234b25b1f')
U=T/'cl_mainline_second_use_20261226'
stem='DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5'
def r16(n,a,c):
    k=stem+'_SUPP03_r16_'+n
    r=read(U/('CLAIMS_'+k+'_2.txt'),c)
    ck('tail '+n,r[-1],'RESULT: PASS')
    ck('binding '+n,r[1],'draft sha256 after fill: '+a)
    return read(U/(k+'.md'),a)
three=r16('THREE_TABLES','7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752','67e0d7dfcb7715bbca183bcd62c2c340880c590f858e6a301082b1884bff4d19')
signed=r16('SIGNING_PAGE','5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9','e4663a781b901d67d912201393b9bcbcae95a990be70c26bdead8edcd4a28d60')
base=read(U/(stem+'.md'),'437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e')
one=read(U/(stem+'_SUPP01_GATE_CLOSURE_AND_QMIN.md'),'a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6')
two=read(U/(stem+'_SUPP02_r9_MERGED_FINAL.md'),'f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519')
own=read(A/'OWNER_1308_20261226.txt','e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c')
decision=read(A/'records/owner_r16_decisions_28.json','bc7068e34aa62d1fdfbd29c9e7fc2b2465c4d232e3100be91667532bed7aa41d')
import re
for lab,src in [('D',doc),('S',signed),('M',three),('B',base),('A',one),('R',two),('O',decision)]:
    for n,l in enumerate(src,1):
        if l.startswith(chr(96)*3+'claims'):break
        if not l.strip() or re.search(r'/home/|/mnt/|[\\/]private|[\\/]restricted|[\\/]heldout|[\\/]ssh_log|\.sqlite|[\\/]trace.cut',l,re.I):continue
        print(lab,n,re.sub('[a-f0-9]{64}','[h]',l))
