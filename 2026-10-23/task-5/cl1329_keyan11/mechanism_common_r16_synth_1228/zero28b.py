from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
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


order=pair(A/'DISPATCH_AUX_RECEIPT_CHECK_28B.md','89f9ca488ff25ebc3fafd6839763c7249b3c70a6f616b5e477b5e56fb31e96b2','ca76cfe49feb6c675cb4b9ca1503634796e72a85e934fa5787e19be50c988a03')
orig=pair(A/'DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md','a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b','6f86d153b9863742abc0a16bd24df571361928c950e37106b2e0189234b25b1f')
for i,l in enumerate(order,1):
    if i in (3,5,8,9,11):print(i,l)
for i in [13,172,27,1800,181,183,187,189,220,222,223,224,225]:
    a=next(l for l in order if l.startswith('C'+str(i)+' | sha | '))
    k,_,f,h=a.split(' | ')
    fn=T/f[3:]
    if i==13:ck(k,h,'e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c')
    if i==172:ck(k,h,'1acd744353c8153b761c1d742d4c60ca760dd8a7aefe7d8d1eebcbcd894df76b')
    lines=read(fn,h)
    for j,s in enumerate(lines,1):
        if (i==27 and ('research-core' in s or 'research-analysis' in s)) or (i==183 and 30<=j<=33) or (i==181 and j in (34,51,69)) or (i==224 and j in (97,101,103,225)) or (i==222 and j>=36) or (i==223 and j>len(lines)-3) or (i==225 and j in (7,8)):
            print(k,j,s)
for name in ('research-core','research-analysis'):
    print('skill',name,hashlib.sha256((Path.home()/'.codex/skills'/name/'SKILL.md').read_bytes()).hexdigest())
src=read(D/'book16.py','6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83')
for j,l in enumerate(src,1):
    if 19<=j<=43:print('book',j,l)
read(D/'records/first16.txt','6f04ac5ec8c1171bb91adaa6f825c3cbe0636665745acc9f4e77d5c6cab4978f')
read(D/'records/launch16.txt','daa5de7064d4ecf093bb109d4a666eab453e53a3edcfb9a3f8fe0e151c798bc7')
print('RESULT: PASS')
