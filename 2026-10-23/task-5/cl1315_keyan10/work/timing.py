"""PC arithmetic using bounded administrative receipts only. Times are Taipei."""
from c15 import *
from progress import *
import ast
sys.path.insert(0,str(D/'mt'))
from compare import compare,N
r=p(7).parent.parent/'cl1312_139'
u=p(7).parent/'collect07c1312005.out'
s=r/'c1312005_139.out'
assert h(u)==j(u.with_suffix('.status'))['stdout']=='736658da710e0e074be12984b79f54b86c5c4e3b53d39b327a1c6cd7263bab68'
assert h(s)==j(s.with_suffix('.json'))['stdout']=='0a6185035a02d00eb604970de6b9c2a6914b94c7cac497722a179f46efbf25e8'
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
seq,ns=map(ast.literal_eval,re.findall(r'^C_RECENT_ZERO_BASE 1100 ACTIONS (.+) DIAG_NS (.+)$',b,re.M)[-1])
n=661805
assert len(seq)==len(ns)==int(counts[-1][1])-1100 and n==int(counts[-1][2])
cum=[n/float(x[0]) for x in rows('C_PID_ELAPSED_S ')]
v7=cum[-1]
recent=sum(seq[1:])*1e9/(ns[-1]-ns[0]);print("last 32",sum(seq[1:]),recent)
print('07 C',1133,n,seq,'mean',n/1133,'full mean',N/5858,'cumulative',cum,'after first',660874e9/(ns[-1]-1797432553114451198),'last 5',sum(seq[-5:])*1e9/(ns[-1]-ns[-6]))
g=rows('PROC certificate_produce ')
assert g[0][:4]==g[1][:4] and g[0][0]=='4126006' and g[0][2]=='2496744'
def dif(z,k):return int(z[1][k])-int(z[0][k])
dt=dif(rows('TIME_NS '),0)/1e9
cpu=rows('SYSTEM cpu ')
print('elapsed',dt,'CPU s',(dif(g,4)+dif(g,5))/100,'delay ticks',dif(g,6),'read write bytes delta',dif(g,8),dif(g,9),'host iowait %',100*dif(cpu,4)/sum(dif(cpu,i) for i in range(8)),'busy ms NVMe home',*[dif(rows('DISK '+dev+' '),9) for dev in ('nvme0n1p2','sda1')])
print('GPU0 memory used/free MiB, util %', [x[-3:] for x in rows('GPU0 ')], 'compute MiB',[x[-1] for x in g])
x=sshcheck(9656,241,W/'check241b.sh')
marks={int(k):(int(ns),int(v)) for k,ns,v in re.findall('MARK (\\d+) (\\d+) (\\d+)',x)}
last=max(marks)
assert list(marks)==list(range(2979,last+1)) and all(k+' '+str(last+1) in x for k in ['commits','certificate/w','diagnostics'])
def count(i):return 1662938+sum(marks[k][1] for k in range(2979,i+1))
assert count(3099)==1722086 and count(3999)==2184240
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
print('HP remaining before others',121046720512-75153630507-7068709556)
print('recent 50',v6(last-50),fmt(end6(v6(last-50))))
scenario('reference')
scenario('recovery',speed=28.81)
scenario('recent',speed=recent)
scenario('contention',prep=6,arm=1,tail=3,link=.5,extra=4,F=3.350938)
scenario('06_recent',six=v6(last-10))

for i in (0,30.38,30.48,56.88):
 print('handoff proxy HP ahead',i,'O done',fmt(end6(v)+2+i+.182),'O first HP done',fmt(end6(v)+2+.182+i))
print('ps',sshcheck(9658,241,W/'own241.sh').splitlines()[2])
print(sshcheck(9657,241,W/'limits241.sh')[:300])
