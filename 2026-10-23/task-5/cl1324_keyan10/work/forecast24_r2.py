from checkdoc24 import *
from datetime import datetime, timedelta, timezone
tz=timezone(timedelta(hours=8))
dt=lambda s:datetime.fromtimestamp(s,tz)
def label(s):return dt(s).strftime('%m-%d %H:%M:%S')
rows=[]
def note(*x):rows.append(' '.join(map(str,x)))
v=t(log(9692)).splitlines()
marks=[list(map(int,l.split()[1:])) for l in v if l.startswith('mark ')]
a,b,c=marks[-3:]
assert c[0]==4936 and marks[1][0]==4033 and c[2]+2202694-marks[1][2]==2654919
for j in a,b:
 rate=(c[2]-j[2])*1e9/(c[1]-j[1]);e=c[1]/1e9+(3150786-2654919)/rate
 note('241',4936-j[0],round(rate,5),label(e),'+2h',label(e+7200),'then +11m and hp medium or slow without other overhead',*[label(e+7200+660+3600*x) for x in [30.38,30.48,56.88]])
m=mt/'cl1311_mtr139_r2/collect07c1312013.out'
pc=datetime.fromisoformat(json.loads(t(m.with_suffix('.status')))['end']).timestamp()
now=int(t(m).split()[1])/1e9
assert 'COUNT certificate 2361 1323889' in t(m)
for tick,x in [(datetime.fromisoformat(t(q(18)).split('C_COUNT 2293 1299304 other 0')[1].split()[0]).timestamp(),1299304),(1797524796.8154104,923379)]:
 rate=(1323889-x)/(now-tick);e=pc+(3150786-1323889)/rate
 note('139',label(tick),round(rate,5),label(e),'08 close with +6.605h and same C rate',label(e+3150786/rate+6.605*3600))
s=t(rec/'cl1324_bytes')
def tick(txt,tag):
 return int(next(l for l in txt.splitlines() if l.startswith(tag+' ')).split("'time_ns': ")[-1].strip('}'))
start=tick(s,'20261006-export')
z=tick(s,'20261006-sent-footer')
a=tick(s,'20261006-acknowledged')
note('118 06',label(start/1e9),label(z/1e9),label(a/1e9),round((z-start)/1e9,3),'s',round(9678245617*1e3/(z-start),3),'ciphertext MB/s including publication',round(9676711982*1e3/(a-start),3),'logical MB/s incl ACK')
note('All estimates conditional, times Taipei, no lease, no approval. Source receipt ns retained as integers. PC projected for 139 after host deltas.')
with (B/'forecast24.txt').open('x',encoding='utf8') as f:f.write('\n'.join(rows)+'\n')
print(*rows,sep='\n')
