"""From T5: python -I -B -X utf8 cl_mainline_step_design_20261221/design.py
Replays a pinned aggregate-only read, then exact-identity checks and synthetic cases.
No case data, no network, no experiment launch. Windows dates in +08:00.
"""
import sys, json, math, datetime, hashlib, runpy, io, contextlib, ast
from pathlib import Path
from statistics import mean
from types import SimpleNamespace
from fractions import Fraction as F
here=Path(__file__).resolve().parent
root=here.parent
pins={86: ('cl131_post_seed2_tools/phase_b/ssh_log/10360_10.4.42.241/stdout.txt', '28fdb2cf6e8c52578ebbc67ff125fd298b2a7a8f82d9d0de7cba3c760de58641'), 96: ('cl_mainline_overlap_20261221/audit.py', 'e88b7b2a3129d99dea756ba34347c2318e660a92c5f411757dd0f6f1841bdaa5'), 97: ('cl_mainline_overlap_20261221/CHECKS.txt', 'b2502b2c7e6f740230b986d56ac0b884367d1178da5981c38d81ef7381a491d7'), 139: ('cl_mainline_conditioning_20261221/REVIEW.txt', 'a09d33458671c1c6984c55012d56d6d21c071c542f343d11dea5c22f55677907'), 151: ('cl131_post_seed2_tools/phase_b/ssh_log/10372_10.4.42.241/stdout.txt', 'dd13f063b4df20c00b0f66a3ca7f848158015e2b34d7e9d7d08e1f7b8efec46f'), 152: ('cl131_post_seed2_tools/phase_b/ssh_log/10374_10.4.42.241/stdout.txt', 'a0ac72a2466d0d51d583b88c7301f95aa20d0abbadcbb40e00b618d4f19d2192'), 153: ('cl131_post_seed2_tools/phase_b/ssh_log/10375_10.4.42.241/stdout.txt', '05d992349f8e8253607e3996b8400e6c1dd498576b251961e97c8c6ad45d0505'), 161: ('cl1330_keyan10/ndp/s5_staged/code/parent.py', '1aaf2658de607c9d1972bac0ced74200218dd53be3a49f1ffa29a5f5e7e82be9'), 162: ('cl1330_keyan10/ndp/s5_staged/E9-S5-125705-a01-r3/grant.json', 'c314084e78c067871a7581c3b71270591f48ad1bbfc74ff6f98287478de2e819'), 163: ('cl1330_keyan10/ndp/s5_staged/code/site_resources.py', 'd2f3950250a3ba5896dc42a17553b5af52163f02986f143c4eae61d12022367b'), 164: ('cl1330_keyan10/ndp/s5_staged/code/first_bucket.py', '883d81647a31617902ec5223dfb04b499f16968ce76dbde25602484b795b7ec9'), 165: ('cl1330_keyan10/ndp/s5_staged/code/admission.py', 'f396686acedeace6aeab85945385b4609e67dd3457d541a4c1132ae8ba7a4038'), 166: ('cl1330_keyan10/ndp/s5_staged/code/FILES.json', 'b6dfe63e19d39df5188bdaae8eda574161beca047d452a36bcf27663c323e604')}
def checked(i):
    f,d=pins[i];p=root/f
    assert hashlib.sha256(p.read_bytes()).hexdigest()==d,str(p)
    return p
def read(i):
    return checked(i).read_text('utf-8-sig')
for i in pins:checked(i)
def same(x,y):
    assert math.isclose(x,y,abs_tol=2e-9,rel_tol=1e-12),(x,y)
def out(*args):print(' '.join('%.10f'%x if type(x)==float else str(x) for x in args))
with contextlib.redirect_stdout(io.StringIO()) as z:g=runpy.run_path(str(checked(96)))
assert z.getvalue().splitlines()==read(97).splitlines()
out('Python',sys.version.split()[0],'stdlib, deterministic, replay matched; mm, full-support weights unless marked.')
def need(a,q,w):return min(a*q,(1-a)*q+a*w)
def cap(a,v,w):return max(v/a,(v-a*w)/(1-a))
def best(q,w):return q/(2*q-w)
def tent(r,x,y,w):return (r/x)*y if r<=x else w+(1-r)/(1-x)*(y-w)
def setup():
    D=g['delta'];keys=g['keys']
    rows=[]
    for k,row in zip(keys,g['values']):
        s,w,d,T,da,O,to,u,v,aa,bb,hx,hy,p,q,ca,cb=row
        r=g['rates'][k];strict=g['data'](13)['systems'][k]['N6-1se - C-med']['value']
        assert r['N6-1se']['acted']<r['N6']['acted']
        m=g['geometry']['systems'][k]['groups']['V_prime']
        same(s,m['acted_U']);ms=s/m['acted_per_mm']
        rows.append((s,w,strict,w+2*hy,to,ms,hy))
    same(g['values'][-1][0],mean(r[0] for r in rows))
    return D,keys,rows+[tuple(map(mean,zip(*rows)))]
D,keys,rows=setup()
seeds=keys+['mean']
out('Delta',D,'WOMD AutoBot s w rho',g['ab']['W1']['point'],g['ab']['W4']['point'],g['ab']['W4']['point']/g['ab']['W1']['point'])
out('seed s w rho optimum n(.5) n(.62) n(.73) n(best) width(.5) width(best) upper_a_improves lower_rho(.62) 2rho')
for k,(s,w,*_) in zip(seeds,rows):
    rho=w/s;a=best(s,w)
    out(k,s,w,rho,a,s/2,need(.62,s,w),need(.73,s,w),a*s,s/2,(1-a)*s,min(1.,.5/(1-rho)),1-.5/.62,2*rho)
    assert need(.62,s,w)>s/2
out('Goal s-Delta; if w < goal, reorder probe and recompute')
for k,(s,w,*_) in zip(seeds,rows):
    q=s-D
    if w>=q:out(k,q,'already reached',w);continue
    out(k,q,w/q,best(q,w),need(.5,q,w),need(.62,q,w))
out('seed G thresholds (if using concavity at half / at best / exact quadratic), asymmetric and symmetric tests verified')
for k,(s,w,*_) in zip(seeds,rows):
    G=2*s+2*math.sqrt(s*(s-w))
    r=G/(2*(G-w));same(G*r-(G-w)*r*r,s)
    for a,H in [(.5,2*s-w),(best(s,w),2*s)]:same(H*a-(H-w)*a*a,need(a,s,w))
    out(k,2*s-w,2*s,G,r)
out('seed weakest smaller-neighbor b, guaranteed gap to w, Delta-gap for b=.5,.6,2/3,.75; all conditional')
for k,(s,w,*_) in zip(seeds,rows):
    bs=(.5,.6,2/3,.75);gap,b=min((need(a,s,w)-w,a) for a in bs)
    out(k,b,gap,*([need(a,s-D,w)-w for a in bs] if s-D>w else ['already']))
out('seed strict middle endpoint_oracle negative_sum uniform_half_needed two_group_needed delta_two_group_needed Y- Y+ singleton_needed')
loss=[]
for k,(s,w,h,ab,to,ms,hy) in zip(seeds,rows):
    r=w-h;l=max(0,-h)+max(0,-r);loss.append(l)
    same(max(0,h)+max(0,r),w+l)
    out(k,h,r,w+l,l,s/2,(s-l)/2,(s-D-l)/2 if s-D>w+l else 'already',hy,w+hy,(s-hy)/2)
s,w=rows[-1][:2];out('seed x gate independent: negative_sum endpoint_oracle necessary_half and vs Delta',mean(loss[:3]),w+mean(loss[:3]),(s-mean(loss[:3]))/2,(s-D-mean(loss[:3]))/2)
out('seed M_S s/M_S absY etaN_upper ratio_lower absY_I absY_I/M_S absY/M_S 0.65s-w absY-0.65M_S')
for k,(s,w,h,ab,to,ms,hy) in zip(seeds,rows):
    same(ab,w+2*hy)
    out(k,ms,s/ms,ab,w/ab,(s/ms)/(w/ab),ab-to,(ab-to)/ms,ab/ms,.65*s-w,ab-.65*ms)
    assert .65*s>w and .65*ms<ab
out('speed conditional N6 in slow,mid,fast; slow S,N6 day rates; slow native, C')
for k in keys:
    cells=[g['speed']['bands'][n][k] for n in ('v0<0.5','0.5<=v0<5','v0>=5')]
    slow=cells[0];J=slow['J_native']['value']
    out(k,*[a['N6 - C-med']['value'] for a in cells],*[slow[n+'_rate']['day_equal']['value'] for n in ('S','N6')],J,J-slow['C-med - S0']['value'])
k=keys[1];rates=g['rates'][k];slow=g['speed']['bands']['v0<0.5'][k]
n,A,N=g['row'](slow)[:3];line=[l for l in read(139).splitlines() if l.startswith(k+' I necessary counts')][0]
I,upper,mlo,hi,*_=map(float,line.split()[-7:]);assert I==1165 and mlo>.24042
nmax=rates['N6']['acted']-I
# Round the printed lower down by an extra 1e-9.
zmax=rates['N6']['day_equal_rate']-(mlo-1e-9)
out('07 slow n S F; Z min, all Z max, fraction min; full day mass Z slow min, all Z max, fraction min',n,A,N,N-A,nmax,(N-A)/nmax,(N-A)/4860,zmax,(N-A)/4860/zmax)
out('conditional mean reversal toy: two days 20 windows each, stratum 1 and 19, all other gains 0',(-2+1)/2,(-2*1+19*1)/40)
# a=.62 gives a larger line in all three fits; does not guarantee nesting.
s,w=rows[0][:2]
f=lambda r:tent(r,.62,4.,w)
assert f(.5)<s/2 and f(.62)>need(.62,s,w) and f(.62)<s
out('06 illustrative concave curve peak at .62: g(.5), U(.5), g(.62), U(.62)',f(.5),cap(.5,f(.5),w),f(.62),cap(.62,f(.62),w))
out('piecewise-linear ADE gain curves identical nodes 0,.5,1')
for x in [F(1,2),F(1,4)]:
    peak=2*(1-x);v=lambda r:tent(r,x,peak,0)
    # norm |r-x| with slope multiplier c and additive linear term b*r
    c=(peak/x+peak/(1-x))/2;b=peak/x-c
    for j in range(21):
        r=F(j,20)
        assert v(r)==c*(x-abs(x-r))+b*r
    out('x, peak, c, b; nodes',x,peak,c,b,*map(v,[0,F(1,2),1]))
# Exact rational probes on different tent peaks. No randomness. No inference from number of cases.
count=0
for w in [F(-1,2),F(0),F(1,4),F(3,4)]:
    q=F(1);star=best(q,w)
    for j in range(1,12):
        x=F(j,12)
        for p in [max(w,0)+F(i,8) for i in (1,2,4,7,10)]:
            f=lambda r:tent(r,x,p,w)
            for a in [F(i,12) for i in range(1,12)]+[star]:
                assert p<cap(a,f(a),w) or p==cap(a,f(a),w)
                if p>=q:assert f(a)>need(a,q,w)
                if f(a)<=need(a,q,w):assert f(star)<=need(star,q,w)
                z=lambda r:f(r)-r*w
                odds=a*(1-w)/(1-a)
                rel=lambda r:z(r)/(need(r,q,w)-r*w)
                assert 1<=rel(a)/rel(star)<=max(odds,1/odds)
                assert z(a)/min(a,1-a)>=2*z(F(1,2))
                count+=1
            for m in (2,3,4,5,8,16,32):
                h=F(1,m);nodes=[F(i,m) for i in range(m+1)]
                y=list(map(f,nodes));P=max(y);L=max(p/x,(p-w)/(1-x))
                assert P<=p<=min(P+L*h/2,(P+h*max(0,-w))/(1-h))
                for i,(a,b) in enumerate(zip(nodes,nodes[1:])):
                    l=(y[i]-y[i-1])/h if i else L
                    r=(y[i+2]-y[i+1])/h if i<m-1 else -L
                    t=min(max(x,a),b)
                    assert f(t)<=min(y[i]+(t-a)*l,y[i+1]-(b-t)*r)
out('scalar checks OK',count,'including negative endpoints. Positive ratios need 0<=rho<1 for half minimax.')
for a in [.5,.6,2/3,.75]:
    out('a; min n/q; min n/n*; max (n*-n)/q',a,min(a,1-a),min(a,2*(1-a)),max(a-.5,1-a))
l,h=.2,.6;a=1/(1+math.sqrt((1-l)*(1-h)))
out('illustrative bracket lower upper; best absolute n/q, best odds, max inflation',l,h,1/(2-l),a,math.sqrt((1-l)/(1-h)))
for m in (4,8,16,32):
    out('uniform intervals m, h, if w>=0 then maximum upper factor, 07 minimum sampled max if reach q=s, q=s-Delta',m,1/m,1/(1-1/m),(1-1/m)*rows[1][0],(1-1/m)*(rows[1][0]-D))
# Only authorized administrative summaries; no import of operational software.
zone=datetime.timezone(datetime.timedelta(hours=8))
def clock(ns):
    return datetime.datetime.fromtimestamp(ns/1e9,zone).isoformat(timespec='seconds')
def first(i):return json.loads(read(i).splitlines()[0])
launch=first(86);snapshot=first(152);grant=first(162);files=first(166)
assert launch['grant_sha']==snapshot['grant_sha']==pins[162][1]
assert launch['package']==grant['scope']['package_sha256']==pins[166][1]
for i in [161,163,164,165]:assert files[checked(i).name]==pins[i][1]
ticket=SimpleNamespace(**grant['ticket']);dec=snapshot['decision'];p0=snapshot['p0'];fc=dec['forecast'];last=snapshot['last_capacity']
assert launch['context']==snapshot['context']==ticket.context and launch['attempt']==snapshot['attempt']==ticket.attempt
out('launch, decision, ticket end (+08)',clock(launch['launch_ns']),clock(dec['at_ns']),clock(ticket.end_ns))
out('last capacity, returns count, io_clear, idle percent, admitted keys',clock(last['at_ns']),len(last['returns']),last['io_clear'],last['idle_pct'],list(snapshot['used']))
step=(p0['group_ns']*ticket.factor_permille+999)//1000
setup=p0['total_ns']-p0['group_ns'];assert step==fc['step_ns']
out('P0 raw h, step h, setup h per new bucket, reserve h, room bytes and GiB, width',p0['group_ns']/3.6e12,step/3.6e12,setup/3.6e12,ticket.reserve_ns/3.6e12,dec['room'],dec['room']/2**30,fc['width'])
out('observed peak, delta, earliest estimate lower, process cap (GiB)',*[x/2**30 for x in (p0['peak_bytes'],6*5858*(650*8+8*480),p0['peak_bytes']+6*5858*(650*8+8*480),ticket.worker_bytes)])
def forecast(width,delay_hours=0):
    # Counterfactual: if parallel workers may join after delay, start pending first jobs in same queue.
    # No later waiting, per-step padding as in parent, running workers continue.
    lanes=[11*step]+[int(delay_hours*3600*10**9)]*(width-1)
    for j in list(range(2,20))+[0]:
        i=lanes.index(min(lanes));lanes[i]+=setup+step*(7 if j==0 else 12 if j<=3 else 4)
    return max(lanes)+ticket.reserve_ns
assert forecast(1)==fc['remaining_wall'] and p0['total_ns']+forecast(1)==fc['projected_cpu']
for width,delay in [(1,0),(2,0),(3,0),(2,24),(3,24),(2,48),(3,48),(2,72),(3,72)]:
    span=forecast(width,delay)
    out('hypothetical width delay_h remaining_d checkpoint_plus_span',width,delay,span/8.64e13,clock(dec['at_ns']+span))
dense=[float(x.split()[-1]) for x in read(151).splitlines()[97:102]]
at=datetime.datetime.fromisoformat(read(153).split()[0].replace('+0800','+08:00'))
n=int(read(153).splitlines()[14].split()[1]);assert n==103
out('DenseTNT time, markers, seconds min avg max groups 97-101, ETA all 4 full groups at avg and at 1230 s',at.isoformat(),n,min(dense),mean(dense),max(dense),*[(at+datetime.timedelta(seconds=(107-n)*s)).isoformat() for s in [mean(dense),1230]])
