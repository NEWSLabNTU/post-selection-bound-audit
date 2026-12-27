from pathlib import Path
import sys,hashlib,math
from collections import Counter
print('Local published aggregate only. No fitting. mm. Python',sys.version.split()[0])
def ck(label,x,ref,tol=0):
    print(label,'observed',x,'expected',ref,'tol',tol)
    assert (abs(x-ref)<=tol if tol else x==ref)
path=Path(r'cl1329_keyan11/b2_1226/look_item4b_02_done.txt')
buf=path.read_bytes()
ck('C14 SHA',hashlib.sha256(buf).hexdigest(),'ae4b29480ec46af141fa3a8c0179d3d61c23d87440cb7292b2d8a93fbf63f42b')
L=buf.decode('utf-8-sig').splitlines()
def at(i):return L[i-1]
def kv(line):return dict(s.split('=',1) for s in line.split() if '=' in s)
def numbers(s):return list(map(int,s.split(',')))
arms=('C|F0','CG|F0','N6|F0','M1','S|F0')
ps={};acts={}
for i in range(136,220):
    line=at(i); a=line.split()
    if line.startswith('I4_PARAM AutoBot '):
        p=kv(line)
        ps[(a[2],int(p['fold']),a[4])]=p
    if line.startswith('I4_ACTED AutoBot '):acts[a[2]]=kv(line)
seeds=sorted(acts)
ck('AB 3 fits',seeds,['20261006','20261007','20261008'])
ck('AB 3 fits x 5 folds x 5 params',len(ps),75)
ix=[(s,f) for s in seeds for f in range(5)]
def par(a,k):return [float(ps[s,f,a][k]) for s,f in ix]
for a in ('S|F0','CG|F0','C|F0','N6|F0'):ck('ridge '+a,set(par(a,'alpha')),{0.1})
for a in ('S|F0','CG|F0'):
    rates=[m/n for m,n in zip(par(a,'acted'),par(a,'S_size'))]
    print(a,'training selected proportion: min max, frequencies nearest percent',min(rates),max(rates),sorted(Counter(round(100*r) for r in rates).items()))
print('CG thresholds min / max',min(par('CG|F0','tau')),max(par('CG|F0','tau')))
tau={s:min(float(ps[s,f,'CG|F0']['tau']) for f in range(5)) for s in seeds}
print('CG least threshold per seed',tau)
cnt={k:[int(acts[s][k]) for s in seeds] for k in arms}
ck('AB N6 and M1 count',cnt['M1'],cnt['N6|F0'])
ck('AB ungated acts on replaceable',cnt['C|F0'],[4972]*3)
for k in arms[1:]:print('AB acted outside training',k,cnt[k],sum(cnt[k]),'over',3*4972,'proportion',sum(cnt[k])/(3*4972))
for m,n0,b0,pairs in [('AutoBot',253,650,[425,422,426,430]),('NDPNet',243,640,[302,299,303,307])]:
    r=kv(at(n0))
    n=numbers(r['counts']); eligible=numbers(r['replaceable_counts']); total=sum(n)
    ck(m+' n',total,5858)
    ck(m+' aggregate layer index order, n',[(at(i).split()[1],at(i).split()[2],int(kv(at(i))['n'])) for i in range(b0,b0+10)],[(m,'v'+str(j),n[j]) for j in range(10)])
    rows=[kv(at(b0+j)) for j in range(10)]
    dat={k.split('|')[0]:[float(q['inc:'+k]) for q in rows] for k in arms}
    dat['cal']=[float(q['E'])-float(q['B']) for q in rows]
    dat['zero']=[0.]*10
    ck(m+' S-CG stored by layer max gap',max(abs(dat['S'][j]-dat['CG'][j]-float(q['S-CG|F0'])) for j,q in enumerate(rows)),0.,1e-10)
    print(m,'all / selected, low / rest',total,sum(eligible),sum(n[:3]),sum(n[3:]),'eligible low/rest',sum(eligible[:3]),sum(eligible[3:]))
    print(m,'v0,v1,v2',[(k,dat[k][:3]) for k in dat if k!='zero'])
    def group(a,b):
        x=[n[j]*(dat[a][j]-dat[b][j]) for j in range(10)]
        return (sum(x[:3])/sum(n[:3]),sum(x[3:])/sum(n[3:]),sum(x[:3])/total,sum(x[3:])/total,sum(x)/total)
    print(m,'low conditional, rest conditional, low and rest contributions, all')
    for a,b in [('S','CG'),('S','N6'),('S','M1'),('M1','N6'),('M1','CG'),('S','zero'),('CG','zero'),('N6','zero'),('M1','zero'),('C','zero')]:
        print(m,a,b,*group(a,b))
    for i,(a,b) in zip(pairs,[('S','CG'),('S','N6'),('S','M1'),('M1','N6')]):
        ref=kv(at(i))
        ck(m+' '+a+'-'+b+' vs line '+str(i),group(a,b)[-1],float(ref['diff']),1e-10)
        print(m,a,b,'existing direct A95',ref['A95'],'existing SIM95',ref.get('SIM95','not given'))
    print(m,'S minus turn CG off low, leaving rest unchanged',group('S','zero')[2]+group('S','CG')[3])
    if m!='AutoBot':continue
    lo=sum(eligible[:3]); hi=sum(eligible[3:])
    smin=sum(max(0,t-hi) for t in cnt['S|F0'])
    smax=sum(min(lo,t) for t in cnt['S|F0'])
    gmax=sum(min(lo,t) for t in cnt['CG|F0'])
    sloss=-3*total*group('S','zero')[2]
    gloss=-3*total*group('CG','zero')[2]
    print('AB low S, CG net loss totals (fit x scene)',sloss,gloss)
    print('AB S min/max, CG total-count cap',smin,smax,gmax)
    print('S loss/act range, CG floor from total count',sloss/smax,sloss/smin,gloss/gmax)
    # Each active d > tau_s and d <= 2*J(cal)-inc. Per-speed relaxation.
    caps=[]
    for j in range(3):
        budget=3*n[j]*(2*dat['cal'][j]-dat['CG'][j])
        costs=sorted([tau[s] for s in seeds for _ in range(eligible[j])])
        left=budget+1e-6
        count=0
        for cost in costs:
            if cost>left:break
            left-=cost; count+=1
        caps.append(count)
        print('layer',j,'budget mm',budget,'cost at cap',math.fsum(costs[:count]),'cost at cap+1',math.fsum(costs[:count+1]) if count<len(costs) else 'no more slots','cap',count)
    gmax=min(gmax,sum(caps))
    print('AB CG safe cap using gate and triangle',gmax,'CG loss/act >=',gloss/gmax,'per-act gap >=',gloss/gmax-sloss/smin)
    print('AB S-CG component from first three layers / total',group('S','CG')[2]/group('S','CG')[4])
    print('AB M1-N6 fraction of difference from low three',group('M1','N6')[2]/group('M1','N6')[4])
print('Done. No group intervals generated, no private or scene-level data.')