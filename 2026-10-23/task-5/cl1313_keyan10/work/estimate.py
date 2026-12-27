"""PC arithmetic using bounded administrative receipts only. Times are Taipei."""
from c13 import *
from progress import *
import ast
sys.path.insert(0,str(D/'mt'))
from compare import compare,N
r=p(7).parent.parent/'cl1312_139'
u=p(7).parent/'collect07c1312002.out'
s=r/'c1312002_139.out'
assert h(u)==j(u.with_suffix('.status'))['stdout']=='ec4a6c23d98d4df7234f95e9a73cd4c1ffb460742104e6f522e24d64b7f969a7'
assert h(s)==j(s.with_suffix('.json'))['stdout']=='2f462974f69df5556b7bdc042053433a7fef13beaf2110665a2045ef4d5620da'
assert h(r/'Csample.sh')==j(s.with_suffix('.json'))['request']
assert j(u.with_suffix('.status'))['rc']==j(s.with_suffix('.json'))['rc']==0
assert h(D/'mt/compare.py')=='d4e258cafecd4eca33ddc0d07438cebb11f20a75b4da295060d3d9e2bc9672a0'
a=t(u);b=t(s)
assert 'COUNT formal 5858 3150786' in a and 'PARENT_PID 2496744 True' in a and 'certificate_produce 4126006 True' in a
assert not re.search('^(HOLD|COMMON_STOP|PARENT_EXIT) ',a,re.M) and b.strip().endswith('END_FLAGS []')
assert re.search(r'^formal.json (\w+)$',a,re.M)[1]==b.splitlines()[0].split()[1]
pins,runtime=re.search(r'^ARM formal (.+) (\w+)$',a,re.M).groups()
pins=ast.literal_eval(pins)
assert set(pins)=={'RUN_IDENTITY.json','HEADER.json','LEDGER.jsonl','READBACK.json'}
assert all(re.fullmatch('[0-9a-f]{64}',x) for x in [*pins.values(),runtime])
print('F receipt',b.splitlines()[0],pins,runtime)
stages=[ast.literal_eval(v) for v in re.findall(r'^EXIT_STAGE (.+)$',a,re.M)]
assert [e['stage'] for e in stages]==['formal_produce','formal_original_readback']
for e in stages:
 assert e['rc']==0 and ('F_STAGE {stage} {pid} {begin} {end} {rc}'.format(**e) in b)
 print(e['stage'],e['pid'],'rc',e['rc'],stamp(e['begin']/1e9),stamp(e['end']/1e9),'139 local elapsed s',(e['end']-e['begin'])/1e9)
f8=(stages[0]['end']-stages[0]['begin'])/3.6e12
stamp7=datetime.fromisoformat(j(s.with_suffix('.json'))['end'])
def rows(prefix):
 return [l[len(prefix):].split() for l in b.splitlines() if l.startswith(prefix)]
counts=rows('C_COUNT ')
assert counts[0][1:]==counts[1][1:] and counts[-1][-1]=='True'
print('end PC',stamp7,'host',stamp(int(counts[-1][0])/1e9),'apparent lag s',stamp7.timestamp()-int(counts[-1][0])/1e9)
seq,ns=map(ast.literal_eval,re.findall(r'^C_RECENT_ZERO_BASE 0 ACTIONS (.+) DIAG_NS (.+)$',b,re.M)[-1])
n=sum(seq)
assert len(seq)==len(ns)==int(counts[-1][1]) and n==int(counts[-1][2])
cum=[n/float(x[0]) for x in rows('C_PID_ELAPSED_S ')]
v7=sum(seq[1:])*1e9/(ns[-1]-ns[0])
print('07 C',len(seq),n,seq,'mean',n/len(seq),'full mean',N/5858,'cumulative',cum,'after first',v7,'last 5',sum(seq[-5:])*1e9/(ns[-1]-ns[-6]))
g=rows('PROC certificate_produce ')
assert g[0][:4]==g[1][:4] and g[0][0]=='4126006' and g[0][2]=='2496744'
def dif(z,k):return int(z[1][k])-int(z[0][k])
dt=dif(rows('TIME_NS '),0)/1e9
cpu=rows('SYSTEM cpu ')
print('elapsed',dt,'CPU s',(dif(g,4)+dif(g,5))/100,'delay ticks',dif(g,6),'read write bytes delta',dif(g,8),dif(g,9),'host iowait %',100*dif(cpu,4)/sum(dif(cpu,i) for i in range(8)),'busy ms NVMe home',*[dif(rows('DISK '+dev+' '),9) for dev in ('nvme0n1p2','sda1')])
print('GPU0 memory used/free MiB, util %', [x[-3:] for x in rows('GPU0 ')], 'compute MiB',[x[-1] for x in g])
x=sshcheck(9636,241,W/'check241b.sh')
marks={int(k):(int(ns),int(v)) for k,ns,v in re.findall('MARK (\\d+) (\\d+) (\\d+)',x)}
last=max(marks)
assert list(marks)==list(range(2979,last+1)) and all(k+' '+str(last+1) in x for k in ['commits','certificate/w','diagnostics'])
def count(i):return 1662938+sum(marks[k][1] for k in range(2979,i+1))
assert count(3099)==1722086 and count(last)==1728735
def v6(k):return (count(last)-count(k))*1e9/(marks[last][0]-marks[k][0])
v=v6(2979)
base=datetime.fromtimestamp(marks[last][0]/1e9,tz)
def fmt(hr):return (stamp7+timedelta(hours=hr)).strftime('%m/%d %H:%M')
def end6(speed):return (base-stamp7).total_seconds()/3600+(N-count(last))/3600/speed
print('06 count, rate since first new and last10, compute',last+1,count(last),v,v6(last-10),fmt(end6(v)),fmt(end6(v6(last-10))))
print('F8 proxy h',f8,'C7 residue h',(N-n)/3600/v7,'C8 full h',N/3600/v7)
def scenario(label,speed=v7,six=v,prep=2,arm=.5,tail=2,link=.25,extra=0,F=f8):
    c7=(N-n)/speed/3600;c8=N/speed/3600
    def paths(r):
        A,B=compare(c7,F,c8,prep,arm,tail,link,*r)
        return A,tuple(i+extra for i in B)
    A=paths((1,)*4)[0];close=end6(six)+tail
    print(label,'prep arm tail handoff extra F8',prep,arm,tail,link,extra,F)
    print('A 07 08 06 three',*[fmt(w) for w in (*A,close,max(close,*A))])
    print('06 speed to match 139 pure compute / closes',(N-count(last))/((stamp7-base).total_seconds()+(c7+F+c8)*3600),(N-count(last))/((stamp7-base).total_seconds()+(max(A)-tail)*3600))
    # HP then O and MT, proxy time only, before real IO and pairing. Alternative if no HP available.
    queue=close+30.38+.182+.94
    print('train proxy after HP medium/slow; no HP',fmt(queue),fmt(queue+56.88-30.38),fmt(close+.182+.94))
    print('B retention 7duringF F8 7duringC C8; 07 08 three; delta hours for 139, three, after medium queue, no HP')
    for z in [(.45,)*4,(.50,)*4,(.60,)*4,(.75,.60,.55,.55),(.75,)*4]:
        B=paths(z)[1]
        print(z,fmt(B[0]),fmt(B[1]),fmt(max(close,*B)),*[round(max(g,*A)-max(g,*B),4) for g in (0,close,queue,close+.182+.94)])
    for title,cut in [('139',0),('three',close),('afterqueue',queue)]:
        lo=0.;hi=1.
        def gain(q):return max(cut,*paths((q,)*4)[1])<max(cut,*A)-1e-8
        if not gain(1):print(title,'no earlier finish possible');continue
        for k in range(55):
            mid=(lo+hi)/2
            if gain(mid):hi=mid
            else:lo=mid
        print(title,'break-even sum',hi*2)
oldsample=r/'c1312001_139.out'
assert h(oldsample)=='d5315cf47a4b999e43f7356ae8ab577b7fd593b95c28dd4348bb7ce2e81c3747'
assert b.splitlines()[:3]==t(oldsample).splitlines()[:3]
oseq,ons=map(ast.literal_eval,re.findall(r'^C_RECENT_ZERO_BASE 0 ACTIONS (.+) DIAG_NS (.+)$',t(oldsample),re.M)[-1])
assert seq[:len(oseq)]==oseq and ns[:len(ons)]==ons
oldrows=[l.split() for l in t(oldsample).splitlines() if l.startswith('C_COUNT ')]
print('paired ledger marks',n-sum(oseq),(int(counts[-1][4])-int(oldrows[-1][5]))/1e9,'rate',(n-sum(oseq))*1e9/(int(counts[-1][4])-int(oldrows[-1][5])))
print('HP headroom',118423392256-74832956439-6908580576)
scenario('reference')
scenario('short_closure',prep=1,arm=.1,tail=.5,link=.1)
scenario('contention',prep=6,arm=1,tail=3,link=.5,extra=4,F=3.350938)
scenario('startup_included',speed=cum[-1])
scenario('06_recent',six=v6(last-10))
scenario('pure',prep=0,arm=0,tail=0,link=0)

scenario('last5',speed=sum(seq[-5:])*1e9/(ns[-1]-ns[-6]))
scenario('six_fast',six=10.74)
