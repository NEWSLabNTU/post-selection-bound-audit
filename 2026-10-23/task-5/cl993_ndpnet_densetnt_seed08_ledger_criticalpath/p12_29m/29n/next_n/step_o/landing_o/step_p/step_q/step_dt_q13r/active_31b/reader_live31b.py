"""Original holder only. In-memory builder and receipt adapter for a distinct
single-call administrative instance during the one live business attempt.
No audit-domain creation, sender, main-audit read or authority here.
"""
import datetime, hashlib, json, sys, io, contextlib
from pathlib import Path
D=Path(__file__).resolve().parent
PREP='30b7ec3bceca43952710431cfb34a469e215bb6928cc1f6d4df50d884a3f9323'
REMOTE='5477d0ff761b8794a3223ffde510dbc4ae2c77f5bfa9939a5ae4754ccc5959c7'
LABEL='P12_DT_31B03_LIVE'
OBSERVATION_KEY=('DenseTNT','live-PID',LABEL,'P12_DT_31B_PID_AUDIT03',1)
B=D.parent/'work/landing_o/step_p/step_q'
def need(value,reason):
    if not value:raise ValueError(reason)
source=B/'binding_31b03.py'
need(source.resolve()==source and hashlib.sha256(source.read_bytes()).hexdigest()==PREP,'binding')
sys.path.insert(0,str(B))
import binding_31b03 as b
need(Path(b.__file__)==source,'source')
a=b.port
j=a.j
PAIR=('parent_pid','parent_tick','child_pid','child_tick')
def deltas(data):
    frames=data['frames']
    need(type(data['hz']) is int and 0<data['hz']<=100000,'hz')
    need(type(frames) is list and len(frames)==2,'samples')
    rows=[]
    for f in frames:
        need(type(f) is dict and set(f)=={'start','at','end','parent','child','workers'} and
             all(type(f[k]) is int and f[k]>0 for k in ('start','at','end')) and f['end']>=f['start'],'frame')
        need(type(f['workers']) is list and len(f['workers'])==6,'workers')
        team=[f['parent'],f['child'],*f['workers']]
        for x in team:
            need(type(x) is dict and set(x)=={'state','pid','tick','utime','stime'} and
                 x['state'] in ('R','S','D','T','t','Z','X','I') and
                 all(type(x[k]) is int and x[k]>=0 for k in ('pid','tick','utime','stime')) and
                 x['pid']>1 and x['tick']>0,'counter')
        need(len({x['pid'] for x in team})==8 and
             tuple(data[k] for k in PAIR)==tuple(x[k] for x in team[:2] for k in ('pid','tick')) and
             all(x['tick']>=data['child_tick'] for x in team[2:]),'generation')
        rows.append(team)
    first,last=frames
    need(last['start']-first['end']>=60000000000 and last['at']>first['at'],'gap')
    out={}
    for i,(x,y) in enumerate(zip(*rows,strict=True)):
        need((x['pid'],x['tick'])==(y['pid'],y['tick']),'same')
        u=y['utime']-x['utime']
        s=y['stime']-x['stime']
        need(min(u,s)>=0,'reversal')
        who=('parent','child')[i] if i<2 else 'worker'+str(i-1)
        out[who]=dict(utime=u,stime=s,cpu=(u+s)/data['hz'],state=[x['state'],y['state']])
    return out
def prepare(*,approved,control_pin,python_pin,generation):
    need(j.digest(control_pin)
         and j.digest(generation) and j.digest(python_pin),'origin')
    need(type(approved) is bytes and j.sha(approved)==control_pin,'control')
    check=a.dt.e.strict(approved)
    need(check['task']==a.dt.e.OP and check['interpreter']==python_pin and
         check['generation']==generation and check['entry']==a.dt.r.ENTRY,'lease')
    pack=a.dt.bridge.build_clean.pack_o
    body=a.file(D/'pair_live31b.py.in',REMOTE).decode('ascii')
    body+='\nraise SystemExit(once('+repr(control_pin)+','+repr(generation)+'))'
    head=a.dt.r.ENV+'\n'+"printf '%s  %s\\n' "+python_pin+' '+pack.PY+' | sha256sum -c --status -\n'
    with contextlib.redirect_stdout(io.StringIO()):
        command=pack.compile_command(head,body,'DT31B3_LIVE',True)
        pack.wrapper_check(command)
    need(command.count(b'\nexec ')==1 and b'\r' not in command,'single')
    request_pin=j.sha(command)
    done=False
    def accept(*,authorized_request_pin,outer,group,raw_index):
        """Only after direct authentication of the new isolated audit and its
        original wrapper, exact invocation, original command and complete exit.
        Both outputs, including ticks, stay private. Retain the full receipt.
        """
        nonlocal done
        need(not done,'consumed')
        done=True
        need(authorized_request_pin==request_pin and type(outer) is int and outer==0
             and type(group) is dict and set(group)==j.FILES and all(type(u) is bytes for u in group.values())
             and group['request.txt']==j.win(command) and group['stderr.txt']==b'','audit')
        m=json.loads(group['meta.json'])
        out=group['stdout.txt']
        need(type(m) is dict and set(m)==set('n host start end rc request_sha256 stdout_sha256 stderr_sha256'.split())
             and type(m['n']) is int and m['n']==1 and m['host']==j.HOST and type(m['rc']) is int and m['rc']==0
             and m['request_sha256']==request_pin and m['stdout_sha256']==j.sha(out)
             and m['stderr_sha256']==j.sha(b'') and group['meta.json']==j.win(json.dumps(m,indent=1).encode())
             and type(raw_index) is bytes and raw_index==j.win((json.dumps(m)+'\n').encode()),'meta')
        lo,hi=[datetime.datetime.fromisoformat(m[k]) for k in ('start','end')]
        need(lo.tzinfo and hi.tzinfo and lo<=hi,'clock')
        data=json.loads(out)
        need(type(data) is dict and j.wire(data)+b'\n'==out and
             set(data)==set('operation control generation parent_pid parent_tick child_pid child_tick hz frames'.split())
             and data['operation']==LABEL and data['control']==control_pin
             and data['generation']==generation and type(data['parent_pid']) is int and data['parent_pid']>1 and
             all(type(data[k]) is int and data[k]>0 for k in ('parent_pid','child_pid','parent_tick','child_tick'))
             and data['child_pid']>1 and data['child_pid']!=data['parent_pid']
             and data['parent_tick']<=data['child_tick'],'pair')
        deltas(data)
        observation=dict(key=a.index(),control=control_pin,generation=generation,
                         parent_pid=data['parent_pid'],child_pid=data['child_pid'])
        return observation,data
    return command,accept

