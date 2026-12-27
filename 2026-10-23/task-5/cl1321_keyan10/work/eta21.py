from c21 import *
from datetime import datetime,timedelta,timezone
import math
def dt(x):return datetime.fromisoformat('2026-12-17T'+x+'+08:00')
def plus(a,seconds):return a+timedelta(seconds=seconds)
def out(*arg):print(*[v.isoformat(timespec='seconds') if isinstance(v,datetime) else v for v in arg])
ar=Path.home()/'.codex/automations/08f0552a-a2d7-42bb-87de-e4abfab23a50/automation.toml'
for b in ('status = "ACTIVE"','BYHOUR=8;BYMINUTE=9;BYSECOND=0','COUNT=1','01a279ce-2ada-7b43-a86a-dfd5b1985e6f'):
 assert b in t(ar)
out('existing handoff check',datetime.now(timezone(timedelta(hours=8))),h(ar),'ACTIVE, target verified, 08:09 once')
a=dd/'n0_entry/records/cl1321_c05_01'
assert h(a)=='a4a8aceb2e105da832bb9e24c05d68572b77ff883b6cdf786382097364f40e3b'
rows=[tuple(map(int,r)) for r in re.findall('windows w=(\\d+) a=(\\d+) disk0=(\\d+) disk1=(\\d+) other=0',t(a))]
assert len(rows)==4
for i,(f,req,prior) in enumerate([(36282843136,57357765632,728683520),(35136929792,46555235840,3565742592)]):
 credit=sum(r[2+i] for r in rows)
 net=f+credit-req
 out('D',i,'free credit requirement full startup net movement',f,credit,req,net,net+512000000,net-prior)
z=dt('23:07:42')
span=(z-dt('20:23:07')).total_seconds()
for done,total in [(sum(r[1] for r in rows[2:]),3299254),(min(r[1] for r in rows[2:]),1649627)]:
 v=done/span
 d=plus(z,(total-done)/v+54.06)
 e=plus(d,total/v+54.06)
 out('conditional 07 08 B3 transfer proxy',v,d,e,plus(e,14291))
for start in ('2026-12-19T09:42:37.855922+08:00','2026-12-19T05:35:49.422242+08:00'):
 out('06 + O + HP compute proxy',start,*[plus(datetime.fromisoformat(start),11*60+s*3600) for s in (30.38,30.48,56.88)])
out('K6 illustrative only, t=300,1800; max t',(48-2)*3600/133.5, *(math.ceil(133.5*e)+7200 for e in (300,1800)))
