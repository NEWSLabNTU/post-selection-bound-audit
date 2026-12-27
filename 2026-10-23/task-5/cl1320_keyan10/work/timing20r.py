from c20 import *
from datetime import datetime,timedelta,timezone

def dt(x):return datetime.fromisoformat('2026-12-17T'+x+'+08:00')
def plus(a,seconds):return a+timedelta(seconds=seconds)
def out(*arg):print(*[v.isoformat(timespec='seconds') if isinstance(v,datetime) else v for v in arg])
ar=Path.home()/'.codex/automations/08f0552a-a2d7-42bb-87de-e4abfab23a50/automation.toml'
for b in ('status = "ACTIVE"','BYHOUR=8;BYMINUTE=9;BYSECOND=0','COUNT=1','01a279ce-2ada-7b43-a86a-dfd5b1985e6f'):
 assert b in t(ar)
out('on-device handoff check, no execution observed',datetime.now(timezone(timedelta(hours=8))),h(ar),'ACTIVE, target verified, 08:09 once')
z=dt('22:26:14')
for v,left in [(1150685/7387,3299254-1150685),(565043/7387,1649627-565043)]:
 d=plus(z,left/v+54.06)
 e=plus(d,(3299254 if v>100 else 1649627)/v+54.06)
 out('118 07 08 B3 proxy',v,d,e,plus(e,14291))
for f,c,tgt in [(45852180480,12234268672,57357765632),(36329144320,13791834112,46555235840)]:
 out('full/start',f+c-tgt,f+c-tgt+512000000)
m=t(src/'9673_10.4.42.241/stdout.txt')
markers={int(n):(int(ts)/1e9,int(cnt)) for n,ts,cnt in re.findall('mark (\\d+) (\\d+) (\\d+)',m)}
count=2280152-617214+markers[4210][1]
assert count==2310158
for i in (2980,4010):
 v=(markers[4210][1]-markers[i][1])/(markers[4210][0]-markers[i][0])
 end=plus(datetime.fromtimestamp(markers[4210][0],z.tzinfo),(3150786-count)/v)
 slot=plus(end,7200)
 out('241 06 C estimated-ready and HP after O',v,end,slot,*[plus(slot,660+x*3600) for x in (30.38,30.48,56.88)])
for v in (37909/3619.94,827749/84351.43):
 end=plus(dt('22:18:02'),(3150786-827749)/v)
 out('139 07 C and 08 close',v,end,plus(end,3150786/v+6.605*3600))
b=6.535844386441481
out('WOMD inherited arithmetic only',b,6.82134158816824,b-6.82134158816824,15.406134165012304,b+15.406134165012304,1.20861750134694,16.614751666359243,b+16.614751666359243)
