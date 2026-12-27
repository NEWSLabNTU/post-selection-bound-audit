"""PC receipt fixture. No grant, disk reservation, SSH, station program or stage call."""
from pathlib import Path
import hashlib,types
p=Path(__file__).resolve().with_name('desk142.py')
b=p.read_bytes()
if hashlib.sha256(b).hexdigest()!='20629ff22facc46bb8dcad261bd19f735751788ec1f3f652bd265f38f5e90809':
    raise ValueError('desk')
d=types.ModuleType('desk')
d.__file__=str(p)
exec(compile(b,str(p),'exec'),vars(d))
kit=d.verify()
t=d.ticket(d.H(b'not a grant, synthetic receipt only'))
script=d.render(t,kit)
begin='2026-12-20T00:00:00+08:00'
end='2026-12-20T02:00:00+08:00'
m=dict(start='2026-12-20T00:00:12+08:00',end='2026-12-20T00:00:16+08:00')
def packet(x):
    return d.pack(dict(x,done=d.H(d.pack(x))))+b'\n'
def valid(raw,meta=m):
    return d.checked(raw,t,begin,end,meta)
start=d.instant(m['start'])+500000000
x=dict(ticket=t,host='arm-a100',status='SOFTWARE_ONLY',root=d.ROOT,dev=23,ino=34,uid=56,files=29,directories=4,
       logical_bytes=208174,allocated_bytes=352256,available_before=8000000,available_after=9000000,
       started_ns=start,completed_ns=start+500000000,
       reservation=d.H(d.pack(dict(ticket=t,started_ns=start))))
y=valid(packet(x))
assert y['reservation']==x['reservation'] and y['available_after']>y['available_before']
bad=[]
def reject(tag,f,*a):
    try:f(*a)
    except ValueError:bad.append(tag);return
    raise AssertionError(tag)
for k,v in dict(ticket=dict(t,grant='1'*64),host='241',status='ready',root=d.ROOT+'/other',files=28,
        directories=5,dev=True,uid=0,ino=0,started_ns=start-1,completed_ns=start-2,logical_bytes=208175,
        allocated_bytes=127,available_after=-1,extra=0,reservation='a'*64).items():
    reject(k,valid,packet(dict(x,**{k:v})))
reject('end exclusive',valid,packet(dict(x,completed_ns=d.instant(end))))
reject('ssh time',valid,packet(x),dict(m,end=end))
reject('trailer',valid,packet(x)+b'\n')
reject('done',valid,d.pack(dict(y,done='0'*64))+b'\n')
reject('wrong program',d.render,dict(t,program='4'*64),kit)
reject('changed zip',d.render,t,(kit[0],kit[1]+b'!',*kit[2:]))
assert len(bad)==22
assert not d.os.path.lexists(d.I)
print('PC synthetic only, wrapper request compiled in memory',len(script),'bytes')
print('Single receipt synthetic match, rejects',len(bad),bad)
print('No issue, no station or SSH, no real grant')
