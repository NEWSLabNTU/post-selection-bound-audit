"""Read-only CL1325 comparison of public aggregates, code and operational evidence."""
from pathlib import Path
from datetime import datetime,timezone,timedelta
import ast,hashlib,json,math,statistics,re
R=Path(__file__).resolve().parent
T=R.parent
K=T/'cl1325_keyan10'
Z=T/'cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020'
D=T/'cl1324_keyan10/dense/numeric_a02_r2'
E=T/'cl829_mtr_formal_training_entry/exec'
L=T/'cl131_post_seed2_tools/phase_b/ssh_log'
FY=T/'cl1314_wfo/entry'
def lines(p):return p.read_text('utf-8-sig').splitlines()
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def log(j):return L/(str(j)+'_10.4.42.241')/'stdout.txt'
report=K/'SUMMARY_CL1325_r2.md'
assert h(report)=='ed1e61298246bdc94306199f1374512b0854eb46953977f614b584942579dcb2'
c=[s.split(' | ') for s in lines(report) if ' | sha | ' in s]
assert len(c)==62
for code,typ,p,d in c:assert p.startswith('T5\\') and h(T/p[3:])==d,p
print('CL1325 digest, bindings',h(report),len(c))
files={'LAYOUT.json':K/'coord/LAYOUT.json','registrar.py':K/'coord/registrar.py','bridge25.py':T/'cl1325_wf_origin/bridge25.py',
'original24.py':T/'cl1324_wf_origin/operator24/schedule24/original24.py','supply25.py':E/'cl1325_mt/supply25.py',
'wf_commit24.py':T/'cl1324_keyan10/hp/wf_commit24.py','hp25.py':K/'coord_r2/hp25.py'}
for i in (9733,9734):
    l=lines(log(i))
    for s in l[1:]:
        name,size,d=s.split()
        assert files[name].stat().st_size==int(size) and h(files[name])==d
    print('code installation',i,len(l)-1,'byte counts and hashes match')
for f in ['ref_xy30.py','wfledger/adapter.py']:
    assert h(Z/'code/p7'/f)==h(FY/f)
    print('P7 vs O',f,h(FY/f))
def fn(file,name):
    src=file.read_text('utf-8-sig')
    return ast.get_source_segment(src,next(t for t in ast.parse(src).body if getattr(t,'name','')==name))
recv=K/'dense/closed_k6_25.py'
assert fn(recv,'quote')==fn(D/'budget21_r2.py','quote')
src=fn(recv,'need')+'\n'+fn(recv,'quote')+'\n'+fn(recv,'read_ns')+'\n'+fn(recv,'check_budget')
# Local pure arithmetic only, no reader or job entry.
func={'TAIL':7200}
exec(compile(src,'arith','exec'),func)
for i in [60*10**9,615419642186]:
    lim=(165600*2*10**9-2*i)//267
    for g in [lim-1,lim,lim+1]:
        t=(i+g)/1e9
        b=dict(first_seconds=t,init_seconds=i/1e9,group_seconds=g/1e9,estimate_seconds=func['quote'](i,g))
        try:func['check_budget'](b,t);ok=True
        except ValueError:ok=False
        assert ok==(g<=lim)
        print('I_ns G_ns quote_seconds pass',i,g,b['estimate_seconds'],ok)
old=D/'k6r3/capture19.py';new=K/'dense/k6r3/capture19.py'
assert fn(old,'fit')==fn(new,'fit')
assert fn(old,'scoring').split('    extra=')[0]==fn(new,'scoring').split('    need(not short')[0]
assert fn(old,'scoring').split('    ids=')[1]==fn(new,'scoring').split('    ids=')[1]
print('capture fit and scoring before/after controls unchanged; D3 fits planned to omit',3*3*5*5)
s=lines(Z/'records/MEMTEST_SMALL_console.txt')
lg=lines(Z/'records/FIRST_RETURN_241.txt')
get=lambda i:json.loads(s[i-1])
for label,i,j,k in [('default',10,5,26),('expandable',12,7,24)]:
    p,q,u=get(i),get(j),json.loads(lg[k-1])
    assert [a['batch'] for a in [p,q,u]]==[12,24,128]
    for a in (p,q,u):
        t=a['comparisons']['same_batches_again']
        assert a['rc']==0 and t['identical_top1'] and t['identical_probability'] and t['identical_trajectory'] and t['windows']==5858
    a,b,c=[w['process_peak_mib'] for w in (p,q,u)]
    print(label,'sampled 12,24,128',a,b,c,'31 proxy from 12-24 & 24-128',round(b+7*(b-a)/12,1),round(b+7*(c-b)/104,1))
print('B24 vs B1 max xy30 mm and top switches',get(5)['comparisons']['one_window_per_batch']['max_abs_xy30_m']*1000,get(5)['comparisons']['one_window_per_batch']['top1_changes'])
for host in (241,139):
    l=lines(R/f'OBS_{host}.txt')
    start=l.index('sample_free_used_util_mem')+1
    g=[list(map(int,v.split(', '))) for v in l[start:start+10]]
    print('GPU',host,'MiB min_free, util min/avg/max',min(v[0] for v in g),min(v[2] for v in g),statistics.mean(v[2] for v in g),max(v[2] for v in g))
    if host==241:
        mem=int(next(v for v in l if v.startswith('MemAvailable:')).split()[1])*1024
        print('241 RAM GiB, short to HP in GiB, device free after 18GiB MiB, free if MTR gone MiB',mem/2**30,(107045211160-mem)/2**30,g[0][0]-18*1024,g[0][0]+6476)
        cap=datetime.fromisoformat(l[0].split()[0]).timestamp()
        start=json.loads(lines(T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1324_dense/e9_a02_r3/event/cached241.json')[0])['cache']['at_ns']/1e9
        print('elapsed after cache, not G; scenario required speedup',round(cap-start,2),(cap-start)/(lim/1e9))
Z8=timezone(timedelta(hours=8))
for root in (log(9732),R/'OBS_241.txt'):
    marks=[list(map(int,l.split()[1:])) for l in lines(root) if l.startswith('mark ')]
    w,t,a=marks[-1]
    n=a+2202694-next(v[2] for v in marks if v[0]==4033)
    for w1,t1,a1 in marks[-3:-1]:
        v=(a-a1)*1e9/(t-t1)
        calc=datetime.fromtimestamp(t/1e9+(3150786-n)/v,Z8)
        print('241',w,n,w-w1,round(v,3),calc.isoformat(timespec='seconds'),(calc+timedelta(hours=2)).isoformat(timespec='seconds'))
l=lines(R/'OBS_139.txt')
i=next(i for i,v in enumerate(l) if v.startswith('C_COUNT '))
now=datetime.fromisoformat(l[0].split()[0])
w,a=map(int,l[i].split()[1:3]);t=int(l[i+1])
for j in (14,15):
    f=E/f'cl1312_139/c13120{j}_139.out'
    t1,w1,a1=map(int,lines(f)[3].split()[1:4])
    v=(a-a1)*1e9/(t-t1)
    hleft=(3150786-a)/v/3600
    print('139',w,a,w-w1,round(v,3),(now+timedelta(hours=hleft)).isoformat(timespec='seconds'),'h saved 60%,45%',*[round(hleft*(2-1/r),1) for r in (0.6,0.45)])
f=lines(R/'FS_241.txt')
mem=int(next(v for v in f if v.startswith('MemAvailable:')).split()[1])*1024
print('later RAM GiB, HP short GiB',mem/2**30,(107045211160-mem)/2**30)
