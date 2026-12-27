"""New PC adapter only. All command exchange in memory, no transport or external execution."""
import sys,types,json,hashlib,time
from pathlib import Path
from unittest.mock import patch
W=Path(__file__).resolve().parent
sys.path.insert(0,str(W))
import wire139 as w,sharing139 as s,dispatch30 as d
from bound import sha,enc
manifest=''.join(sha(p.read_bytes())+'  '+p.name+'\n' for p in sorted(W.glob('*.py'))).encode()
pin=sha(manifest)
pkg=sha((W/'FILES').read_bytes())
a=dict(run=s.old.RUN,start08=s.START,closed08='f'*64,issue08=s.ISSUE,epoch_ns=1,boot='fixture',
       state='READY',ram=16*s.G,free_mib=12288,cores=32,load1=33,space=3*s.G,inodes=300,fd=1024,
       gpu=s.CARD,driver=s.DRIVER,id=[90]*3,**{n:[0]*3 for n in ('si','so','bi','bo','wa')})
slot=enc(dict(seed='07',run=a['run'],start08=a['start08'],closed08=a['closed08'],issue08=a['issue08'],
              epoch_ns=1,from_ns=1,until_ns=2400*10**9+1,reserve_ns=600*10**9,boot='fixture',
              resource_sha=sha(enc(a)),package=pkg,budget_sha=sha(b'fixture review'),sample_sha=s.SAMPLE,sample_mib=6718,
              margin_mib=5570,trace_mib=12288,trace_bytes=16*s.G,upper_bound=False,other_unfunded_bytes=0,
              other_unfunded_mib=0,continuous_window=True,cpu_io_ok=True,throughput_ok=True,priority_clear=True))
mem={W/'REVIEW.sha256':manifest,W/'f.review':b'fixture review',W/'f.slot':slot}
old=Path.read_bytes
def raw(p):
    if p in mem:return mem[p]
    assert p.parent!=w.L
    return old(p)
events=[]
def fake(tag,cmd,payload=b''):
    assert tag==w.TAG+['admit','issue','collect01'][len(events)]
    if not events:
        assert cmd==w.command() and not payload
        out=enc(a)
    elif len(events)==1:
        assert cmd=='/bin/bash --noprofile --norc -s' and payload.startswith(b'set -eu')
        import ast
        data=ast.literal_eval(ast.parse(payload.split(b"<<'INSTALL'\n")[1].split(b'\nINSTALL\n')[0]).body[2].iter.func.value)
        assert data['slot']==slot and data['admission']==enc(a)
        out=(sha(data['order'])+'  order\nSUBMITTED\n').encode()
    else:
        assert cmd==w.collect_cmd(order) and not payload
        out=b'fixture'
    events.append(tag)
    for k,v in {'cmd':cmd.encode(),'input.sha256':sha(payload).encode(),'out':out,'err':b'',
                'status':b'["2026-12-20T12:00:00+08:00","2026-12-20T12:00:01+08:00",0]'}.items():
        mem[w.L/(tag+'.'+k)]=v
    return out
args=(pkg,str(W/'f.review'),sha(b'fixture review'),str(W/'f.slot'),sha(slot))
with patch.object(w,'transport',return_value=fake),patch.object(Path,'read_bytes',raw):
    w.main('admit',pin)
    err=w.L/(w.TAG+'admit.err');mem[err]=b'bad'
    try:w.main('issue',pin,*args)
    except ValueError:pass
    else:raise AssertionError()
    assert len(events)==1
    mem[err]=b''
    with patch('builtins.print'):w.main('issue',pin,*args)
    order=mem[w.L/(w.TAG+'issue.out')].split()[0].decode()
    w.main('collect',pin,order,'01')
assert len(events)==3
print('PASS synthetic wire admit -> nonempty error rejected -> fixture issue -> same-order collect. No SSH.')
