from closed12 import *
from contextlib import redirect_stdout
import io
def collect(n,seven,when):
 m=D/'mt'
 x=sshcheck(n,241,W/'check241b.sh')
 progress(n)
 md={int(i):(int(ts)*1e-9,int(a)) for i,ts,a in re.findall('MARK (\\d+) (\\d+) (\\d+)',x)}
 k=max(md)
 base=2979
 count=1662938+sum(a for ts,a in md.values())
 ts=datetime.fromtimestamp(md[k][0],tz)
 print('last member time, actions',ts.isoformat(),count)
 dt=md[k][0]-md[base][0]
 speeds=[]
 for start in [base,k-10]:
    act=sum(md[i][1] for i in range(start+1,k+1))
    elapsed=md[k][0]-md[start][0]
    speeds.append(act/elapsed)
    print('windows',start+2,k+1,'speeds',speeds[-1],'largest action count',max(md[i][1] for i in range(start+1,k+1)))
 f=T/'cl829_mtr_formal_training_entry/exec/cl1311_mtr139_r2'/seven
 assert h(f)==j(f.with_suffix('.status'))['stdout'] and j(f.with_suffix('.status'))['rc']==0
 z=t(f)
 assert 'PARENT_PID 2496744 True' in z and 'formal_produce 2497101 True' in z and not re.search('^(HOLD|COMMON_STOP) ',z,re.M)
 rows,act=map(int,re.search('COUNT formal (\\d+) (\\d+)',z).groups())
 print('07',rows,act,round(100*act/3150786,4),when,'Taipei',h(f))
 t0=lambda t:datetime.fromisoformat('2026-12-16T'+t+'+08:00')
 for a,b in [('20:58:32',16859),('21:52:52',1510924),('22:06:12',1905924)]:
    if a>=when:continue
    v=(act-b)/(t0(when)-t0(a)).total_seconds()
    print('139 F since',a,round(v,3),'to',t0(when)+timedelta(seconds=(3150786-act)/v))
 for speed in [*speeds,23.98]:
    cmd=[sys.executable,'-B',str(m/'compare.py'),'--epoch',t0(when).isoformat(),'--time06',ts.isoformat(),'--n06',str(count),'--v06',str(speed),'--n07','0','--prep','2','--arm','0.5','--tail','2','--tail06','2','--link','0.25','--f8',str(29.42*.11390)]
    print(subprocess.check_output(cmd).decode().replace('\r',''))
 print('scenario only, actual release/access never follows from a projection')
 for lo in (30.38,30.48,56.88):
    print('HP +',lo,'if started immediately after assumed two hours',ts+timedelta(hours=lo+2,seconds=(3150786-count)/speeds[0]))
 print('available minus base and simultaneous numeric-only gather example')
 ram=int(re.search(r'Mem:.*\s(\d+)\n',x)[1])
 print(ram,ram-74832956439,ram-74832956439-6908580576)
def disks():
 q=p(24).parent.parent/'n0_entry/records/cl1312_quota118_01'
 assert h(q)=='111058118c8110498c76bfa090e6a468045b867858f96c84b52a49cfee3fab13'
 z,= [json.loads(l) for l in t(q).splitlines() if l.startswith('[{')]
 assert len(z)==2 and all(d['block']==4096 and d['site_criterion'] for d in z)
 a,b=[d['available'] for d in z]
 for k in (3,2):
    fixed=512000000+k*5858*4095
    a0=a-fixed;b0=b-fixed-896234890
    v=5845*k;n=3299254
    slack=a0+b0-45000000000-v*n
    print('118 22:18:01 free',a,b,'copies',k,'slack B',slack)
    if slack<0:continue
    cap0,cap1=(a0-30000000000)//v,(b0-15000000000)//v
    x=(n+cap0-cap1)//2
    assert x-3736>=max(0,n-cap1) and x+3736<=min(cap0,n)
    print('target / lower residuals',x,a0-v*(x+3736),b0-v*(n-x+3736))
 for n in (9619,9620,9621,9622):
    s=ssh/f'{n}_10.4.42.241';meta=j(s/'meta.json')
    assert meta['rc']==255 and meta['stderr_sha256']==h(s/'stderr.txt') and 'timed out' in t(s/'stderr.txt')
    print('PC SSH timeout',n,meta['end'])
 for n,f in [(9623,W/'receivers241.sh'),(9624,W/'check241b.sh'),(9625,W/'own241.sh'),(9626,p(24).parent.parent/'cl1312_AB/site241_AB.sh'),(9629,p(24).parent.parent/'cl1312_AB/quota_AB.sh')]:
    print('PC #',n,sshcheck(n,241,f).splitlines()[0],h(f))
 print('B3 payload',3299254*2933*3,'block4096',3*((3299254*2933+4095)//4096)*4096)
if __name__=='__main__':
 disks();collect(int(sys.argv[1]),sys.argv[2],sys.argv[3])
