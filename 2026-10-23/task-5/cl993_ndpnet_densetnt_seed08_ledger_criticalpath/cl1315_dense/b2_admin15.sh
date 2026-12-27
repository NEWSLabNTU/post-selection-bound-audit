set -eu
date -Is
/usr/bin/python3 -IBS - <<'PY'
"""Administrative receipts only. No ticket, private log, inputs, prediction, table or product."""
from pathlib import Path
import hashlib,json,os,pwd,socket,stat,re,datetime
assert socket.gethostname()=='newslab-118-server' and pwd.getpwuid(os.getuid()).pw_name=='thsxw'
cases=[
('a01','dense_B2_cl1306','9063b9966e169390d459216122d7409e587c3890e18b7f8eedde4c77579ffcf7','031a9ea9d78714168c1e039e77a117997661c97f96f0f67bc3874d5377ebf8ca','b1db460f3535c5a5e469c669de7cc53a5909e76194c2cf17c1bb64d1bb3ae91a',1797491661),
('a02','dense_B2_cl1306_a02','3f711cce5d42799ef3b476b409df953bbf663973d644af6613a0436c4ab664b0','9d8da8911e989522189d5ad554adc55d28d50614c0dbe8571ef0810dbee4b3ff','215361bb454740cdea5e3f36782b2aa23766481159f4783435f0365f2f6da1db',1797491845)]
def h(b):return hashlib.sha256(b).hexdigest()
def pin(x):return type(x)==str and re.fullmatch('[0-9a-f]{64}',x) is not None
def get(rel):
    assert re.fullmatch(r'issue-initial/(?:arguments|cmd|time|end|rc)|all/(?:start|complete|STOP|2026100[678]\.[02]/(?:spawn|entered|exit|result))',rel)
    p=base/rel
    if not os.path.lexists(p):return None
    st=p.lstat()
    assert p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and st.st_uid==os.getuid() and st.st_nlink==1 and 0<st.st_size<=65536
    return p.read_bytes()
def scalar(name):
    v=get('issue-initial/'+name)
    if v is None:return None
    x=v.decode().strip()
    if name=='rc':return int(x)
    return datetime.datetime.fromisoformat(x).isoformat()
seeds=[20261006,20261007,20261008]
for tag,n,m,cmd,td,deadline in cases:
    base=Path('/mnt/renegade/thsxw/cl1148_ctrain')/n
    print('CASE',tag,flush=True)
    if not base.exists():
        print('ABSENT')
        continue
    assert base.resolve(strict=True)==base and base.is_dir() and base.stat().st_uid==os.getuid()
    a=get('issue-initial/arguments')
    if a is None:
        print('no arguments')
        continue
    shell,domain,issue,manifest,th=a.decode().splitlines()
    ok=shell.isdecimal() and (domain,issue,manifest,h(th.encode()))==('B2','initial',m,td)
    c=get('issue-initial/cmd')
    command=c is not None and c.split()[0].decode()==cmd
    print('arguments',h(a),'registered_args',ok,'command',command,'time',scalar('time'),'end',scalar('end'),'rc',scalar('rc'),flush=True)
    if not ok or not command:continue
    start=get('all/start')
    if not start:
        print('missing start')
        continue
    s=json.loads(start)
    same=s['manifest']==m and s['ticket']==th and s['seeds']==seeds and s['interpreter']=='/home/thsxw/cl820/cl823/venv/bin/python'
    print('start',h(start),'binding',same,'in_time',datetime.datetime.fromisoformat(s['at']).timestamp()<=deadline,'supervisor',s['pid'])
    if not same:continue
    end=get('all/complete')
    stop=get('all/STOP')
    print('stop',None if not stop else json.loads(stop)['rc'],'yield',(base/'all/YIELD').exists(),'complete',None if not end else h(end),flush=True)
    exits={}
    closed=[]
    for seed in seeds:
        forward=None
        for lane in (0,2):
            unit=f'{seed}.{lane}'
            path='all/'+unit+'/'
            spawn=get(path+'spawn')
            entered=get(path+'entered')
            out=get(path+'exit')
            if not any((spawn,entered,out)):continue
            worker=json.loads(spawn) if spawn else {}
            b=bool(worker and worker['parent']==s['pid'] and worker['ticket']==th and worker['manifest']==m and worker['card']==('' if lane==2 else 'GPU-24d17003-cd42-7adc-fa80-2da689e6f151'))
            e=bool(entered and json.loads(entered)['meta']==worker)
            x=json.loads(out) if out else {}
            print('unit',unit,'spawn',b,'entered',e,'rc',x.get('rc'),'exit_sha',h(out) if out else None,'model_markers',[v for v in ('before_load','after_load','actual','end') if (base/path/v).is_file()],flush=True)
            if not out:continue
            exits[unit]=h(out)
            if not (b and e and x['pid']==worker['pid'] and x['rc']==0 and pin(x.get('result'))):continue
            # Supervisor metadata only. The output subobject contains digests, byte count or disposition, never payload.
            result=get(path+'result')
            if not result or h(result)!=x['result']:continue
            doc=json.loads(result)
            if doc['meta']!=worker or doc['seed']!=seed:continue
            o=doc['output']
            if lane==0:
                if doc['events']==['before_load','after_load','actual','end'] and o.get('bytes')==36854*5845 and pin(o.get('sha')):forward=o['sha']
            else:
                good=bool(forward and o.get('independent') is True and pin(o.get('table')) and o.get('prediction')==forward)
                print('independent_receipt',seed,good)
                if good:closed.append(seed)
    if end:
        rec=json.loads(end)
        print('complete_bound',rec['manifest']==m and rec['ticket']==th and rec['roots']==s['roots'] and rec['seeds']==seeds and rec['receipts']==exits and len(exits)==len(set(exits.values()))==6,'all_three_independent',closed==seeds)
PY
date -Is
