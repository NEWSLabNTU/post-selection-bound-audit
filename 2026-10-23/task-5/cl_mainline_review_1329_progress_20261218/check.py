"""From the T5 root: python -I -B cl_mainline_review_1329_progress_20261218/check.py
Only archived administrative evidence, approved aggregates and hand-coded toys.
No model environment, remote access, row-level data or reader. Deterministic.
"""
from pathlib import Path
from datetime import datetime,timedelta
from hashlib import sha256
import ast,csv,io,json,sys,math,re,types,itertools,zipfile
sys.stdout.reconfigure(encoding='utf-8')
P=Path(__file__).resolve().parent
T=P.parent
def read(path):return (T/path).read_text(encoding='utf-8-sig')
def sha(path):return sha256((T/path).read_bytes()).hexdigest()
def tsv(path):return list(csv.reader(io.StringIO(read(path)),delimiter='\t'))
def eq(a,b):assert abs(a-b)<1e-9,(a,b)
def fmt(*args):return ' '.join('%.9f'%x for x in args)
def avg(xx):return math.fsum(xx)/len(xx)
print('Python',sys.version.split()[0],'stdlib only, no randomness.')
D=Path('cl1329_keyan11')
R=D/'REPORT_NEXT_KEYAN11_20261218_r2.md'
A=D/'CLAIMS_REPORT_NEXT_KEYAN11_20261218_r2.txt'
assert sha(R)=='4cad381744175a7169834db3811a3ac38a6840b99bd40b4e7b4ce9f3a8fcec65'
assert sha(A)=='0653f4fa7aa576f14bbc5fadc21dab4629ca892fc72cb6b13d9fd2b07b70643c'
checks=re.findall(r'^C(\d+) \| sha \| T5\\(.+?) \| ([0-9a-f]{64})\s*$',read(R),re.M)
assert len(checks)==52
for i,path,digest in checks:assert sha(path)==digest,(i,path)
print('r2 and CLAIMS digests match. Matched local source digests',len(checks))
d=D/'da29'
checks=read(d/'e2e_02/E2E_CHECKS.txt').splitlines()
assert sum(s.startswith('ok ') for s in checks)==47 and checks[-1]=='checks=47 failed=0'
print('Logged 47/47; below recompute outputs from synthetic data, without running their harness.')
data=next(ast.literal_eval(node.value) for node in ast.parse(read(d/'run_e2e_r2.py')).body if isinstance(node,ast.Assign) and node.targets[0].id=='DATA')
expected={}
for s,x in data.items():
    a,b,c,n=zip(*[((u-v)*(k in 'XZ'),(u-v)*(k not in 'XZ'),v*(k in 'XZ'),int(k in 'XZ')) for k,u,v in x])
    expected[str(s)]=[avg(a),avg(b),avg(c),sum(n),len(n)]
expected['mean']=[avg(v) if i<3 else sum(v) for i,v in enumerate(zip(*expected.values()))]
for k in ['T1','MTR']:
    head,*rows=tsv(d/('e2e_02/E2E_'+k+'.tsv'))
    assert len(head)==24 and len(rows)==4 and [r[2] for r in rows]==list(expected)
    for r in rows:
        assert len(r)==24 and r[23]=='same_read'
        for v,e in zip(r[18:23],expected[r[2]]):eq(float(v),e)
        eq(float(r[18])+float(r[19]),float(r[3]))
    print(k,'synthetic 4 rows x 5 values plus status match. D_A:',fmt(*(float(r[18]) for r in rows)))
code=d/'executed29.py'
assert sha(code)==sha(d/'cand/mtr/executed29.py')=='53669d72700dfe3c5dd95ea0ef6ef48b0907ce6747c51f0ca0a902c188a95a70'
# Isolate only the reviewed arithmetic. No import of the production package.
mod=types.ModuleType('review_arithmetic')
nodes=ast.parse(read(code))
assert all(isinstance(n,(ast.ImportFrom,ast.Assign,ast.FunctionDef,ast.ClassDef,ast.Expr)) for n in nodes.body)
assert {n.module for n in nodes.body if isinstance(n,ast.ImportFrom)}=={'math','numbers'}
exec(compile(nodes,'<signed_arithmetic>','exec'),vars(mod))
print('Toy X=(2,0) Y=(1,-2) W2 vector=(1,2); original count=1 held fixed.')
for label,flag in [('actual',(True,False)),('swapped',(False,True)),('missing',(True,None))]:
    e=mod.seed([2.,0.],[1.,2.],flag,[1.,2.],1,1e-9)
    cell=mod.close(e,1.,1.5,1e-9)
    y=sum(v for v,a in zip((1.,-2.),flag) if a)/2
    print(label,'accepted by helper D_A, returned N_A, true sum(A*Y) using supplied mask',cell['D_A'],cell['N_A_vs_C'],y)
print('This probes helper robustness, not evidence of any production misalignment.')
# Validate the identities for all strict orders, ties, negative examples and S-off.
for x,y in itertools.product((-3.,-1.,0.,1.,2.),repeat=2):
    for a in ([1,0] if not x else [1]):
        z=x-y
        p=max(x-max(y,0),0)
        n=max(min(0,y)-x,0)
        assert a*max(z,0)>=p and a*max(-z,0)>=n
        assert a*abs(z)>=max(p+n,2*p-a*z,2*n+a*z)
        off=(1-a)*z; t=abs(off)
        eq(max(x,0)-max(y,0)+(t-off)/2,a*(max(x,0)-max(y,0)))
        eq(max(-y,0)-max(-x,0)-(t+off)/2,a*(max(-y,0)-max(-x,0)))
        eq(a*(x-max(0,y)),x-max(0,y)+(t-off)/2)
print('25 ordered pairs, both action states at X=0: all sign/identity checks passed.')
ab=json.loads(read('cl1323_arm241/RECEIPT_9679.json'))
wf=json.loads(read('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt').splitlines()[2].split(' ',3)[3])
dis=tsv('cl1303_keyan10_mainlines/paper/DISPLACEMENT.tsv')
order=tsv(D/'supp_w2/r2/W2_ORDERING_WOMD.tsv')
known=tsv(D/'supp_w2/r2/DA_EXISTING.tsv')
print('model member W2 a b P Q gross share_A D_A_lo D_A_hi gross_A_lo gross_A_hi fraction_min mean_abs_A_lo mean_abs_A_hi')
for j,(model,obj) in enumerate([('AutoBot',ab),('Wayformer',wf)]):
    acc=[]
    for k,(v,g) in enumerate(zip(obj['W2_side_mm'],obj['gain_appendix_mm'])):
        w,a,b=v[3:]
        hs,hn,p,q,cp,n,r=g[3:]
        assert v[:3]==g[:3]
        eq(a,p-cp);eq(b,q-n);eq(w,a+b);eq(w-hn,r)
        row=order[1+j*4+k]
        sid=str(v[1][0]) if k<3 else 'mean'
        assert row[:2]==[model,sid]
        for val,original in zip((w,hs,hn,p,q,b,a,p,cp,q,n,p+q,cp+n,r),row[2:]):eq(val,float(original))
        gross=p+q+cp+n
        if j==0:
            u,=[line for line in dis if line[:3]==['WOMD','pool' if k==3 else sid,'S-N6']]
            lo=hi=float(u[9]);eq(lo,float(known[1+k][3]))
            if k<3:active=int(u[4])/5858
        else:
            lo=p-(cp+n);hi=p+q-n
            eq(lo,float(known[9+k][6]));eq(hi,float(known[9+k][7]))
            if k<3:
                s,counts=wf['support'][k];assert str(s)==sid and sum(counts)==5858
                active=counts[2]/5858
        lower=max(p+n,2*p-hi,2*n+lo)
        upper=gross-max(0,lo-w,w-hi)
        if k<3:acc.append([active,lower,upper,lo,hi])
        else:
            active,low2,high2,ld,hd=map(avg,zip(*acc))
            eq(ld,lo);eq(hd,hi)
            lower=max(lower,low2);upper=min(upper,high2)
        print(model,sid,fmt(w,a,b,p,n,gross,active,lo,hi,lower,upper,lower/gross,lower/active,upper/active))
# Signed net contribution of large-displacement fifth in earlier summaries.
for line in dis:
    if line[1] in ('pool','average') and line[2]=='S-N6':
        print('top group and rest',line[0],ascii(line[3]),fmt(*map(float,line[9:13])))
# Timing spans on each host, forecasts on Taipei wall clock.
a=read(P/'LATE241.txt');b=read(P/'LATE139.txt')
ad=json.loads(next(l for l in a.splitlines() if l.startswith('{"absent":')))
print('K6 original',ad['status'],'released',ad['released'],'post-cache elapsed hrs not G',(ad['at_ns']-ad['cache']['at_ns'])/3.6e12)
m=ad['host_memavailable_bytes']
print('HP07 available, minimum, gap GiB',fmt(m/2**30,107045211160/2**30,(107045211160-m)/2**30))
I=ad['cache']['init_seconds']
for hr in (48,64):
    cap=(hr*3600-I-7200)/133.5
    print('budget hours',hr,'I',I,'G cap',cap,'extra vs synthetic high 1267 s',cap-1267)
print('old synthetic share of three fits [low with low, high with high]',30163/38738.06,45499/54357.06)
print('sensitivity 100s of G translates to budget hours',133.5*100/3600)
marks={int(k):(int(stamp),int(v)) for k,stamp,v in re.findall(r'^mark (\d+) (\d+) (\d+)',a,re.M)}
t0=datetime.fromisoformat(a.strip().splitlines()[-1][:25])
def dstr(x):return x.strftime('%m-%d %H:%M')
last,part=marks[max(marks)]
orig=read('cl131_post_seed2_tools/phase_b/ssh_log/9769_10.4.42.241/stdout.txt')
assert 'mark 5323 1797587675954123159 1203070' in orig
done=2866008+part-1203070
n=3150786
for size in (50,200):
    ts,start=marks[max(marks)-size]
    rate=(part-start)*1e9/(last-ts)
    end=t0+timedelta(seconds=(n-done)/rate)
    print('06 since',size,'windows',max(marks),done,round(rate,4),'actions/s C ends',dstr(end),'plus 2 h',dstr(end+timedelta(hours=2)))
w7,v7=map(int,re.search(r'^C_COUNT (\d+) (\d+) other 0',b,re.M).groups())
life=int(re.search(r'^ *4126006 +2496744 +\w +(\d+)',b,re.M)[1])
t7=datetime.fromisoformat(b[:25])
tns=int(re.findall(r'^(\d{19})$',b,re.M)[-1])
speeds=[]
for file in ('k11c001_139.out','c1312018_139.out'):
    prev=read('cl829_mtr_formal_training_entry/exec/cl1312_139/'+file)
    ts0,sid,v0=map(int,re.findall(r'^C_COUNT (\d+) (\d+) (\d+)',prev,re.M)[-1])
    speeds.append((str(sid),(v7-v0)*1e9/(tns-ts0)))
for name,rate in speeds+[('start',v7/life)]:
    end=t7+timedelta(seconds=(n-v7)/rate)
    print('07 since',name,'windows',w7,v7,round(rate,4),'actions/s C ends',dstr(end),'08 extrapolated incl 6.605h',dstr(end+timedelta(seconds=n/rate,hours=6.605)))
print('HP07+new K6 order, hypothetical start Dec 19 06:00. Excludes all waiting and HP07 overhead. NOT a runtime forecast.')
for hp in (30.48,56.88):
    for k6 in (47.10,64.):
        print('h',hp,k6,'end',dstr(t0.replace(day=19,hour=6,minute=0,second=0)+timedelta(hours=hp+k6)))
print('Evidence checks of interfaces, not reader calls:')
archive='cl1327_keyan10/cpu/wf24/WF21_tree.zip'
frozen=json.loads(read('cl1328_keyan10/wf/freeze28.json'))
assert sha(archive)==frozen['A']['zip_sha256']
with zipfile.ZipFile(T/archive) as z:
    for key,nos in [('cl245_core',(61,63,64,65)),('cl298_core',(292,293,299,356,370,379)),('independent',(121,287))]:
        path='wf16/readers39/'+key+'.py'
        raw=z.read(path);sig=sha256(raw).hexdigest()
        assert sig in str(frozen)
        if key=='independent':
            assert sig+'\tindependent.py' in read('cl829_mtr_formal_training_entry/exec/cl1327_mt/OVERLAY.tsv')
        print(path,sig)
        for i in nos:print(i,raw.decode('utf8').splitlines()[i-1].strip())
print('Active counts in approved summaries, 5858 windows per seed')
for j in ('AutoBot','Wayformer'):
    print(j, [int(r[4]) for r in dis if r[0]=='WOMD' and r[1]!='pool' and r[2]=='S-N6'] if j=='AutoBot' else [a[1][2] for a in wf['support']])
print('Constructive toy: same X,Y, W2, p,q,hS,hN, active count and D_A but different active harm contributions')
for mask in ('111100','110011'):
    X=[3,-1,0,0,0,0]; Y=[0,0,2,-2,0,0]
    rows=list(zip(map(int,mask),X,Y))
    assert all(a or not x for a,x,y in rows)
    net=avg([a*(x-y) for a,x,y in rows])
    off=avg([(1-a)*(x-y) for a,x,y in rows])
    u=avg([(1-a)*abs(x-y) for a,x,y in rows])
    ga=avg([a*(max(0,x)-max(0,y)) for a,x,y in rows])
    gb=avg([a*(max(0,-y)-max(0,-x)) for a,x,y in rows])
    eq(net,1/3);eq(off,0);eq(gb,1/6-(u+off)/2);eq(ga+gb,net)
    print(mask,'D_A D_off T_off a_active b_active',fmt(net,off,u,ga,gb))
assert order[4][:2]==['AutoBot','mean'] and known[4][:2]==['AutoBot WOMD','pool']
break_even=2*float(order[4][order[0].index('net_avoid_b')])-float(known[4][known[0].index('D_off')])
eq(break_even,2*(ab['gain_appendix_mm'][-1][4]-ab['gain_appendix_mm'][-1][3])-float(known[4][4]))
print('AutoBot WOMD b_active=0 threshold for T_off',break_even)
