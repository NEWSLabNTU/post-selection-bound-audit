"""Offline cross-check of local non-sensitive CL1311 artifacts and fixed read-only snapshots."""
from pathlib import Path as P
import os, csv, json, re, hashlib, zipfile, sys, datetime as dt
from statistics import mean
R = P(__file__).resolve().parent
os.chdir(R.parent)
K=P('cl1311_keyan10')
S=K/'SUMMARY_CL1311_r4.md'
A=P('cl829_mtr_formal_training_entry/exec/cl1311_mtr139_r2')
def read(p): return p.read_text(encoding='utf-8-sig')
def lines(p): return read(p).splitlines()
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def tab(p): return list(csv.DictReader(lines(p),delimiter='\t'))
def js(p): return json.loads(read(p))
def claims(p):
    return {int(i):(P(f[3:]),h) for i,f,h in re.findall(r'^C(\d+) \| sha \| (T5\\.+?) \| ([0-9a-f]{64})',read(p),re.M)}
def verified(p,h):
    assert p.resolve().is_relative_to(R.parent) and sha(p)==h, str(p)
    return p
def stamp(t): return t.strftime('%m/%d %H:%M:%S')
def eta(t,sec): return stamp(t+dt.timedelta(seconds=sec))
print('python -B '+str(P(__file__).resolve().relative_to(R.parent)), '| CPython',sys.version.split()[0], 'stdlib | deterministic, no RNG | Asia/Taipei | decimal GB')
obs=R/'observations.json'
raw=js(obs)['samples']
assert all(x['shell_rc']==0 for x in raw)
print('snapshots SHA256',sha(obs),'|',len(raw),'calls, 6 hosts | command and PC times inside observations.json')
print('summary',sha(S))
ix=K/'INDEX_CL1311.tsv'
zz=K/'CL1311_20261216.zip'
print('index',sha(ix))
print('zip',sha(zz))
ixrows=tab(ix)
for x in ixrows:
    p=verified(P(x['relative_to_T5']),x['sha256'])
    assert p.stat().st_size==int(x['bytes'])
c=claims(S)
for p,h in c.values(): verified(p,h)
def src(i): return c[i][0]
with zipfile.ZipFile(zz) as z:
    names=z.namelist()
    assert len(names)==len(set(names))
    for name in names: assert z.read(name)==(K/name).read_bytes()
print('Matched index rows, sources, zip members:',len(ixrows),len(c),len(names))
def check_manifest(f):
    rows=[line.split(None,1) for line in lines(f) if line.strip()]
    for h,path in rows: verified(f.parent/path,h)
    return len(rows)
print('139 chain, package entries:',check_manifest(A/'CHAIN.sha256'), check_manifest(A/'PACKAGE.sha256'))
stats=[]
for suff in ['06','07']:
    f=A/('collect07a'+suff+'.out')
    st=js(f.with_suffix('.status'))
    verified(f,st['stdout'])
    assert st['rc']==0 and sha(A/'release07.json') in lines(f)[0] and sha(A/'PACKAGE.sha256') in lines(f)[0]
    w,n=map(int,re.search('COUNT formal (\\d+) (\\d+)',read(f)).groups())
    stats.append((dt.datetime.fromisoformat(st['end']),w,n))
    print('139 07 F admin:',st['end'],w,n)
def ss(i): return raw[i-1]['stdout']
def extract(i,pat): return re.search(pat,'\n'.join(ss(i)),re.M)
sm=[]
for i in (1,2):
    values=[int(y[4]) for y in map(str.split,ss(i)) if len(y)==15 and y[0]=='0' and y[4].isdigit()]
    sm.extend(values)
    print('139 F dmon slice',i,raw[i-1]['taipei_pc'][0],len(values),'mean %.3f%%'%mean(values))
print('139 both',len(sm),'SM mean %.3f%%'%mean(sm),'range',min(sm),max(sm),'below 50 / at least 90:',sum(v<50 for v in sm),sum(v>=90 for v in sm),'| PID GiB',int(extract(3,r'^2497101, (\d+) MiB')[1])/1024)
for j in (3,9):
    prior=dt.datetime.fromisoformat(raw[j-1]['taipei_pc'][0])
    win,cnt=map(int,extract(j,r'^F (\d+) (\d+)').groups())
    print('139 interim admin',stamp(prior),win,cnt)
print('139 latest PID GiB',int(extract(12,r'^2497101, (\d+) MiB')[1])/1024)
N=3150786
w,n=map(int,extract(12,r'^F (\d+) (\d+)').groups())
t=dt.datetime.fromisoformat(raw[11]['taipei_pc'][0])
print('139 07 F admin:',stamp(t),w,n,'%.3f%%'%(100*n/N), '| 08 dir not seen:',bool(extract(12,'^directory_not_seen .*-08-a01')))
for prev,_,count in stats:
    speed=(n-count)/(t-prev).total_seconds()
    print('139 F actions/s since',stamp(prev),round(speed,3),'F-only ETA',eta(t,(N-n)/speed))
print('139 historical sample F/C pure time proxy share C %.3f%%'%(100*30.753923/(30.753923+3.953048)))
start=dt.datetime.fromisoformat('2026-12-16T20:56:58+08:00')
end139=start+dt.timedelta(hours=30.83+29.42)
print('139 historical serial compute proxy 07',eta(start,30.83*3600),'08',stamp(end139),'no I/O, checks, or turnover')
need=N*17113+5858*60+11*10**9
avail=int(extract(12,r'^/dev/nvme\S+\s+(\d+) /$')[1])
rest=(N-n)*17113+(5858-w)*60
print('139 NVMe bytes current / remaining raw 07 F / after / 08 F requirement / indicative deficit',avail,rest,avail-rest,need,need-(avail-rest))
marks=[tuple(map(int,r)) for r in re.findall(r'^MARK (\d+) (\d+) (\d+)',read(src(31)),re.M)]
assert [i for i,_,_ in marks]==list(range(2979,3043))
base=1662938
print('241 #9613 actions',base+sum(m[2] for m in marks),'excluding first new:',sum(m[2] for m in marks[1:]),'rate',round(sum(m[2] for m in marks[1:])*1e9/(marks[-1][1]-marks[0][1]),5))
point=[(int(i),float(t),int(n),int(total)) for i,t,n,total in re.findall(r'mark \((\d+), ([\d.]+), (\d+)\) (\d+)','\n'.join(ss(13)))]
l,r=point[0],point[-1]
done=base+r[3]
assert (r[0]+1,done)==(3050,1694507) and 'C_PROGRESS 3050 5858 1694507' in '\n'.join(ss(13))
rate=(r[3]-l[3])/(r[1]-l[1])
now=dt.datetime.fromtimestamp(r[1],dt.timezone(dt.timedelta(hours=8)))
print('241 06 C',stamp(now),r[0]+1,done,'%.3f%%'%(100*done/N),'delta',r[3]-l[3],round(r[1]-l[1],3),'actions/s',round(rate,5))
print('241 ETA shared',eta(now,(N-done)/rate),'old 23.98',eta(now,(N-done)/23.98),'to match 139 serial proxy: %.4f actions/s'%((N-done)/(end139-now).total_seconds()))
print('Gap shared 06 less 139 serial proxy in hours',round(((N-done)/rate-(end139-now).total_seconds())/3600,3))
print('241 06 then HP07 then WF-O earliest start proxy excl. reviews/CPU/I/O',*[eta(now,(N-done)/rate+h*3600) for h in (30.38,56.88)])
print('241 HP07 before extras: available minus known minimum',int(extract(13,r'^Mem:.*\s+(\d+)$')[1])-74832956439,'bytes. O index',9446433*48)
seen=dt.datetime.fromisoformat(raw[12]['taipei_pc'][0])
assert all('commits 3050' in ss(x) for x in (4,10,13))
committed=(r[3]-l[3])/(seen.timestamp()-l[1])
print('241 including open interval (committed throughput only):',stamp(seen),round(committed,4),eta(seen,(N-done)/committed),'crossover',round((N-done)/(end139-seen).total_seconds(),4))
wf=P('cl1304_keyan10_execution')
refs={r['code']:r for r in tab(wf/'work/p7.refs')}
def source_line(link):
    key,no=link.split(':')
    r=refs[key]
    p=verified(P(r['path']),r['sha256'])
    return lines(p)[int(no)-1]
sealed=tab(wf/'wayformer/SEALED39.tsv')
for row in sealed:
    assert source_line(row['source_admin'])==row['original_console']+':'+row['original_line']+':SEALED '+row['seal_printed_sha256']
    event=source_line(row['source_event'])
    event=json.loads(event[event.index('{'):])
    assert event['rc']==0 and event['sealed'] and event['n']==int(row['phase_number']) and event['segment']==row['segment']
public=js(src(54))['counts']
roots=tab(src(59))
assert len(public)==len(roots)
for p,q in zip(public,roots):
    assert all(p[k]==int(q[v]) for k,v in [('root_index','root_index'),('records','h_count'),('scenarios','converted')])
print('WF P7 seals & events',len(sealed),'WF-T roots',len(public),'scenarios/records/included',*[sum(p[k] for p in public) for k in ('scenarios','records','included')])
admin=js(src(12))
tim=admin['chronology_taipei']
assert tim['pc_accept_once']<tim['shell_evidence_after_accept'] and admin['downstream_release']==False
print('WF TABLE',admin['status'],admin['recorded_at'],'downstream_release',admin['downstream_release'])
g=claims(src(11))
binding=tab(verified(*g[12]))
for r0 in binding: verified(P(r0['path_from_T5']),r0['sha256'])
size=[]
for i in (13,14):
    p=verified(*g[i])
    for k,h in js(p).items(): verified(p.parent/k,h)
    size.append(len(js(p)))
print('118 local source bindings, B1/B2 package checks',len(binding),*size)
shards=sum(int(row.split()[0]) for row in ss(14) if re.match(r'^\s*\d+\s+2026100[678]$',row))
times=sorted(dt.datetime.fromisoformat(r.split()[0]) for r in ss(14) if ' SHARD_RC ' in r and ' rc=0 ' in r)
for span in (4,8):
    remain=(times[-1]-times[-1-span]).total_seconds()/span*(288-shards)
    print('118 subset',shards,'of 288, last',span,'ETA',eta(times[-1],remain),'production-only +14.39h',eta(times[-1],remain+14.39*3600))
free=[int(r.split()[1]) for r in ss(14) if r.startswith('/dev/nvme')]
assert len(free)==2
bound=[f-rows*5845*3-3736*5845*3-5858*4095*3-512000000-i*896234890 for i,(rows,f) in enumerate(zip((1442593,1856661),free))]
print('118 conditional bytes after full B1 and specified allowances',*bound,'| compare 30/15 GB retained and B2 disk 2 >=20 GB')
H=P('cl1005_multi_object_autobot_dev/heldout_port')
caller=verified(*claims(src(36))[26])
reader=H/'code/v2/ho_reader.py'
print('Q6 cited caller, reader SHA256',sha(caller),sha(reader))
print('End. Matching receipts only. Estimates are conditional, not timings of completed work.')
