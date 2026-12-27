"""Reproduce from saved administrative counts and local sources. No SSH, model or data access.
Run at T5: python -B cl_mainline_review_1315_20261217/recheck.py
Python standard library only. No random draws. Dates in Asia/Taipei, GB=10**9 B.
"""
import csv, hashlib, pathlib, re, sys, zipfile
from datetime import datetime as D, timedelta as TD, timezone as TZ
P=pathlib.Path
q=P(__file__).resolve().parent
t5=q.parent
k=t5/'cl1315_keyan10'
base=t5/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'
pkg=base/'cl1308_dense_receive/B1_r2/package'
tz=TZ(TD(hours=8))
def raw(p):return p.read_text('utf-8-sig')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def stamp(t,hrs=0):return (t+TD(hours=hrs)).strftime('%m/%d %H:%M')
def hits(p):return re.findall(r'(?m)^C\d+ \| sha \| T5\\(.+?) \| ([a-f0-9]{64})',raw(p))
def rows(p):return list(csv.DictReader(raw(p).splitlines(),delimiter='\t'))
print('Python',sys.version.split()[0], 'OBS',sha(q/'OBS_CL1315.txt'))
for p in [k/'SUMMARY_CL1315_r2.md',k/'REQUEST_WF_CL1315_r2.md']:
    z=hits(p)
    assert all(sha(t5/x)==h for x,h in z)
    print(p.name,sha(p),'matched sources',len(z))
idx=rows(k/'INDEX_CL1315_r2.tsv')
assert all(sha(t5/r['relative_to_T5'])==r['sha256'] and (t5/r['relative_to_T5']).stat().st_size==int(r['bytes']) for r in idx)
with zipfile.ZipFile(k/'CL1315_20261217_r2.zip') as z:
    assert all((k/n).read_bytes()==z.read(n) for n in z.namelist())
    print('index rows',len(idx),'ZIP local contents',len(z.namelist()))
dr=rows(k/'records/DRIVE_CL1315_r2.tsv')
assert all(sha(k/r['filename'])==r['local_sha256']==r['drive_sha256'] and int(r['bytes'])==(k/r['filename']).stat().st_size for r in dr)
print('local Drive receipt rows',len(dr),'no online verification')
wf=[x.split('\t') for x in raw(k/'wf2/READS.tsv').splitlines()]
assert all(sha(t5/p)==h for h,p in wf)
print('WF list',len(wf),'digest',sha(k/'wf2/READS.tsv'))
# This search only detects named Python definitions in the specified roots.
roots=[t5/s for s in ['cl436_womd_reader_implementation','cl1257_womd_first_read_inputs','cl992_wayformer_womd_training_package','cl1027_k31_womd_reader_line']]
roots += [p for p in t5.glob('cl13*') if re.match(r'cl13(0[7-9]|1[0-5])_.*(keyan10|wf)',p.name)]
files=[x for r in roots for x in r.rglob('*.py') if not x.is_symlink() and x.stat().st_size<=2000000]
names='verify_bound_job_once commit_nonlabel_member authenticated_reservation match_draw_receipt record_private_qualification bind_private_exit_member original_cpu_runtime verify_original_release_and_priority'.split()
found=[]
for f in files:
    for name in re.findall(r'(?m)^\s*def (\w+)\(',f.read_text('utf8',errors='replace')):
        if name in names:found.append((str(f.relative_to(t5)),name))
print('WF local search only',len(roots),'roots',len(files),'files',names,'defs',found)
obs=raw(q/'OBS_CL1315.txt')
sites={}
for block in obs.split('\n## ')[1:]:
    server,pc=block.split()[:2]
    sites.setdefault(int(server),[]).append((D.fromisoformat(pc),block.split('\n--\n',1)[1]))
def site(host):return sites[host][-1]
def match(p,s):return re.search(p,s,re.M)[1]
_,receipt=site(118)
for p in [pkg/'boot.py',pkg/'control.py',pkg/'cl1306_keyan10/dense/storage.py']:
    assert sha(p) in receipt
loc=raw(k/'records/OWNER_B1_LOCATORS.txt')
assert all(v in receipt for v in re.findall('(?m)^[a-f0-9]{64}$',loc))
print('B1 host hashes match both locators and boot/control/storage')
# 118. Recover per-volume allocation from signed budget reconstruction and administrative receipt.
ad=raw(base/'n0_entry/records/cl1315_admission01')
pre=list(map(int,match(r'last=\[([\d,]+)\]',raw(base/'cl1315_dense/admission15.sh')).split(',')))
req=[v-int(match(r'disk %d .*?17h35_lower_slack_before_landed_credit_B (-?\d+)'%j,ad)) for j,v in enumerate(pre)]
floor=[30_000_000_000,15_000_000_000]
n1=3299254
nall=3*n1
aux=sum(req)-sum(floor)-5845*nall-int(match(r'wave_rounded_overhead_B (\d+)',ad))
assert aux==2*512_000_000
used=[req[j]-floor[j]-aux//2 for j in range(2)]
assert all(v%(3*4096)==0 for v in used)
print('118 plan incl floors+aux',req,'rounded payload',used,'scratch+index each',aux//2)
print('07 min free at worker entry (floor + remaining 2 seeds)',[floor[j]+2*used[j]//3 for j in range(2)])
for t,a in sites[118]:
    free=[min(map(int,re.findall(r'^/dev/'+disk+r'\s+(\d+) ',a,re.M))) for disk in ('nvme0n1p2','nvme1n1p1')]
    r=[list(map(int,m)) for m in re.findall(r'^20261006\.[01]/windows w=(\d+) a=(\d+) disk0=(\d+) disk1=(\d+) other=0$',a,re.M)]
    assert len(r)==2
    w,n,b0,b1=map(sum,zip(*r))
    b=[b0,b1]
    assert 0<=sum(b)-5845*n<4096*w
    difference=[free[j]+b[j]-req[j] for j in range(2)]
    print(stamp(t),'118 windows/actions',w,n,'free B',free,'written B',b,'difference B',difference,'GB',*[round(x/1e9,3) for x in difference])
    print('D0 vs reserved floor + data only',difference[0]+aux//2,'GB',round((difference[0]+aux//2)/1e9,3))
    sec=int(match(r'^\s*160922\s+160913\s+(\d+)',a))
    rate=n/sec
    print('B1 combined actions/s %.3f; seed06 %.2f%%; 3 seeds %.2f%%; seed06 & B1 pure ETA'%(rate,100*n/n1,100*n/nall),stamp(t,(n1-n)/rate/3600),stamp(t,(nall-n)/rate/3600))
    print('D0 expected after 06 if all else static',free[0]+b[0]-used[0]//3)
print('ideal B1 proxy 28.009 GPU hours /2',stamp(D.fromisoformat('2026-12-17T14:29:59+08:00'),28.009/2))
# 241. Time from the first post-resume marker. 1,662,938 committed before restart.
N=3150786
t6,a=site(241)
m6={int(i)+1:(1662938+int(n),float(tt)) for i,tt,n in re.findall(r'^mark \((\d+), ([.\d]+), \d+\) (\d+)',a,re.M)}
i6=max(m6);n6,ts=m6[i6]
assert n6>m6[4002][0]==2184279 and all(int(match(r'^%s (\d+)'%x,a))==i6 for x in ('commits','diagnostics','certificate/w'))
print('241 MTR06 C',i6,n6,'of',N,round(n6*100/N,2),'%')
for i in [2980,i6-500,i6-200,i6-50,4002]:
    v=(n6-m6[i][0])/(ts-m6[i][1])
    end=D.fromtimestamp(ts,tz)+TD(seconds=(N-n6)/v)
    print('base',i,'delta',n6-m6[i][0],'rate %.3f ETA'%v,stamp(end))
    if i==2980:release=end+TD(hours=2)
print('06 + 2h proxy',stamp(release),'WF-O first GPU projection',stamp(release,.182),'HP medium/slow + O',*[stamp(release,.182+h) for h in [30.38,30.48,56.88]])
ram=int(match(r'^Mem:.*\s(\d+)$',a))
hp=74832956439+2*41478758+71801520
one=7068709556+75618864
print('RAM',ram,round(ram/1e9,3),'GB; strict known HP',hp,'WF subtotal',one)
print('HP payload pair1',3985589386+226057337+30433317+3*3139908*(7233+64)+7*4817*5*30*2*8+3139908*2*30*2*4+2*17007168)
for limit in (121046720512,ram):
    print('other costs, net lower input',limit,'HP alone',limit-hp-1,'with WF',limit-hp-one-1,'GB',round((limit-hp-one-1)/1e9,3))
# 139. Use PC time as the origin and elapsed host time for rates, not subtraction across hosts.
t7,a=site(139)
m7={int(w):(int(n),int(ns)) for w,n,ns in re.findall(r'^diag_mark (\d+) (\d+) (\d+)',a,re.M)}
i7=max(m7);n7,ts=m7[i7]
sec=int(match(r'^4126006 2496744\s+(\d+)',a));v7=n7/sec
print('139 MTR07',i7,n7,'of',N,round(n7*100/N,2),'%','elapsed',sec)
def speed(j):return (n7-m7[j][0])*1e9/(ts-m7[j][1])
for j in [1,378,i7-200,i7-100,i7-32,1133]:
    print('base',j,'actions',n7-m7[j][0], 'duration s',round((ts-m7[j][1])/1e9,2),'speed %.3f ETA'%speed(j),stamp(t7,(N-n7)/speed(j)/3600))
t3,x=sites[139][0]
tick=lambda x:int(match(r'^dev sda1 busy (\d+)',x))
hosttime=lambda x:D.fromisoformat(re.findall('(?m)^2026-12-17T[0-9:+-]+$',x)[-1])
print('139 partition busy_ms (host, not process)',tick(a)-tick(x),'wall_s',(hosttime(a)-hosttime(x)).total_seconds())
f8=(1797432322804386464-1797425644640498299)/3.6e12
def scenario(t,n,v):
    # Independent closed form when C7 remains active through F8 & arm change.
    # prep 2h, F8 measured proxy, C7 alone for 0.5h between arms, then both C,
    # 2h close each. Sequential link 0.25h. Equal retention across F/C.
    c7,c8=(N-n)/v/3600,N/v/3600
    rest=c7-2-f8-.5
    assert 0<rest<c8
    serial=c7+2+.25+f8+.5+c8+2
    print('rate %.3f'%v,'07 compute/08 serial incl close',stamp(t,c7),stamp(t,serial),'break-even per process %.3f'%((f8+rest)/(serial-2-.5-2-c8+rest)))
    for r in (.45,.5,.6):
        shared=2+(f8+rest)/r+.5+c8-rest+2
        print('retention',r,'139 hours saved',round(serial-shared,2),'joint finish gain after medium HP and calibration',round((max(t+TD(hours=serial),release+TD(hours=30.38+.182+.94))-max(t+TD(hours=shared),release+TD(hours=30.38+.182+.94))).total_seconds()/3600,2))
scenario(D.fromisoformat('2026-12-17T17:34:22+08:00'),661805,9.829029934947414)
scenario(t7,n7,v7)
scenario(t7,n7,speed(i7-200))
# 142 training estimate from recent recorded epoch starts only.
t,a=site(142)
v=[float(x) for x in re.findall(r'"end_s":([\d.]+)',a)]
epoch=int(re.findall(r'"epoch":(\d+)',a)[-1])
assert epoch==19 and len(v)==6
print('142 epoch19 zero-based; ETA to 40 from last four/last one epoch lengths, no close',*[stamp(t,((40-epoch)*(v[-2]-v[-2-j])/j-(v[-1]-v[-2]))/3600) for j in [4,1]])
