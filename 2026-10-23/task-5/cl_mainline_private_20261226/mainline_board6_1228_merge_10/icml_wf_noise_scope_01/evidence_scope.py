import hashlib,re,sys
from pathlib import Path
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def test(x,actual,expected):
    print(x, 'observed',actual,'expected',expected)
    if actual!=expected: raise SystemExit(1)
def pair(doc,expect=None,rec=None,pin=None):
    f=Path(doc)
    r=Path(rec) if rec else f.with_name('CLAIMS_'+f.stem+'.txt')
    test(str(r)+' exists',r.is_file(),True)
    if pin: test('receipt',sha(r),pin)
    lines=r.read_text('utf-8-sig').strip().splitlines()
    test('receipt last line',lines[-1],'RESULT: PASS')
    h=next(l.split(': ')[-1] for l in lines if l.startswith('draft sha256 after fill:'))
    if expect: test('pinned receipt binding',h,expect)
    test(str(f),sha(f),h)
pair("cl_mainline_coord_resume_20261226\\takeover\\AUX_PRODUCE_30G.md",'5d172ca573dbc1c7c14170ffbf7a356df3fed799c2f9ec563368c926419157d2')
# Synthetic positive, negative, and abstention cases. Integers in mm, keyed by physical replacement identity.
from fractions import Fraction as F
def gain(j):
    return {a: j['S0']-v for a,v in j.items() if a in ('x','y')}
def act(j):
    d=gain(j)
    return max(d,key=d.get) if max(d.values())>0 else 'S0'
def score(j,a):
    return j['S0']-j[a]
B={'S0':100,'x':92,'y':104,'del':60}
A={'S0':100,'x':104,'y':92,'del':60}
C={'S0':100,'x':102,'y':100,'del':60}
Bp={'S0':110,'y':105,'x':112,'del':70}
orig=[act(j) for j in (B,A,C)]
test("own, other1, other2; no deletion or zero gain winner",orig,['x','y','S0'])
def measures(j):
    h=score(j,act(j))
    return h, [score(j,a) for a in orig]
test('original H, signed gains for frozen actions',measures(B),(8,[8,-4,0]))
test('perturbed H, signed gains for frozen actions',measures(Bp),(5,[-2,5,0]))
h,d=measures(B)
hp,dp=measures(Bp)
r=F(dp[0],hp)
t=F(sum(d[1:]),2*h)
tp=F(sum(dp[1:]),2*hp)
test('R,T,Tprime',(r,t,tp),(F(-2,5),F(-1,4),F(1,2)))
test('S,Sprime',((r-t)/(1-t),(r-tp)/(1-tp)),(F(-3,25),F(-9,5)))
test('if the target picks again',F(score(Bp,act(Bp)),hp),1)
test('if the wrong baseline is used',B['S0']-Bp[orig[0]],-12)
# Same S0, winner, peak and perturbed target as above, but unseen original y has error 120.
B2=dict(B,y=120)
test('same original own winner/ceiling',(act(B2),measures(B2)[0]),('x',8))
test('other-arm T changes',F(sum(measures(B2)[1][1:]),2*measures(B2)[0]),F(-5,4))
test('31 slots x 32',31*32,992)
