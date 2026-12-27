"""Run from T5 with python -I -B. Estimate using archived resource and progress snapshots only."""
from pathlib import Path
from datetime import datetime,timedelta
from hashlib import sha256
import ast,csv,io,json,sys,math,re,types,itertools,zipfile
P=Path(__file__).resolve().parent
T=P.parent
def read(path):return (T/path).read_text(encoding='utf-8-sig')
def sha(path):return sha256((T/path).read_bytes()).hexdigest()
def tsv(path):return list(csv.reader(io.StringIO(read(path)),delimiter='\t'))
def eq(a,b):assert abs(a-b)<1e-9,(a,b)
def fmt(*args):return ' '.join('%.9f'%x for x in args)
def avg(xx):return math.fsum(xx)/len(xx)
# Timing spans on each host, forecasts on Taipei wall clock.
a=read(P/'FINAL241.txt');b=read(P/'FINAL139.txt')
ad=json.loads(next(l for l in a.splitlines() if l.startswith('{"absent":')))
print('K6 original',ad['status'],'released',ad['released'],'post-cache elapsed hrs not G',(ad['at_ns']-ad['cache']['at_ns'])/3.6e12)
m=ad['host_memavailable_bytes']
print('HP07 available, minimum, gap GiB',fmt(m/2**30,107045211160/2**30,(107045211160-m)/2**30))
I=ad['cache']['init_seconds']
for hr in (48,64):
    cap=(hr*3600-I-7200)/133.5
    print('budget hours',hr,'I',I,'G cap',cap,'extra vs partial upper scenario s',cap-1267.1141666483406)
print('06 unconfirmed snapshot host, now -> last marker: minutes', (int(re.search(r'^now (\d+)',a,re.M)[1])-int(re.findall(r'^mark (?:\d+) (\d+)',a,re.M)[-1]))/60e9)
print('sensitivity 100s of G translates to budget hours',133.5*100/3600)
marks={int(k):(int(stamp),int(v)) for k,stamp,v in re.findall(r'^mark (\d+) (\d+) (\d+)',a,re.M)}
t0=datetime.fromisoformat(a[:25])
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


for key in ['SITE118_PIN','SITE243','SITE241','FINAL241']:
    host=read(P/(key+'.txt')).split('---\n')[-1]
    available=[int(x)*1024 for x in re.findall('^MemAvailable: +([0-9]+)',host,re.M)]
    print(key,'GiB available',fmt(*(v/2**30 for v in available)),'last vs HP07 floor GiB',fmt((available[-1]-107045211160)/2**30) if '241' in key else '-')
start=datetime(2026,12,19,8,30)
for hp in [0,30.48,56.88]:
    for k in [47.10027777777778,64]:
        print('test start',dstr(start),'hypothetical delay HP hours',hp,'K6 quote hours',k,'sum ends',dstr(start+timedelta(hours=k+hp)))
cutoff=(datetime(2026,12,23)-start).total_seconds()-30.48*3600
g=(cutoff-7200-I)/133.5
print('hours through 12/22 after 30.48',cutoff/3600,'G if no handoff',g,'difference vs partial',g-1267.1141666483406)
print('48h cap vs elapsed: quote would already fail if G includes active elapsed. No assumption of exit.')
print('rough cache+historic peak in GB, not necessarily concurrent',(3*9686609920+20629572*1024)/1e9)
print('stale marker sensitivity scenario on 241 using now vs latest mark: last 50,200')
now=int(re.search(r'^now (\d+)',a,re.M)[1])
for size in [50,200]:
    ts,start=marks[max(marks)-size]
    rate=(part-start)*1e9/(now-ts)
    end=t0+timedelta(seconds=(n-done)/rate)
    print('06',size,'incl pending',rate,dstr(end),dstr(end+timedelta(hours=2)))
