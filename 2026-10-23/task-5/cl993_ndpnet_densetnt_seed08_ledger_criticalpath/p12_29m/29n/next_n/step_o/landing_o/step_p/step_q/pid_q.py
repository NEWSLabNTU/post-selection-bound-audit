"""Original holder only. In-memory builder and receipt adapter for a distinct
single-call administrative instance during the one live business attempt.
No audit-domain creation, sender, main-audit read or authority here.
"""
import datetime, hashlib, json, sys, io, contextlib
from pathlib import Path
D=Path(__file__).resolve().parent
PREP='f50781397bc2cd418306bb13541885e644ddb3b0f91fed825e3d1ab02173acc2'
REMOTE='bc5b9424e6ac0d2edc79e7d291cb0c4e1de625115453169a90d156b9311900ca'
LABEL='P12_DT_29P01_PID'
def need(value,reason):
    if not value:raise ValueError(reason)
source=D/'binding_q.py'
need(source.resolve()==source and hashlib.sha256(source.read_bytes()).hexdigest()==PREP,'binding')
sys.path.insert(0,str(D))
import binding_q as b
need(Path(b.__file__)==source,'source')
a=b.port
j=a.j
def prepare(*,supervisor,approved,control_pin,python_pin,generation):
    """Trusted, exact parent locator only. Never discover processes.
    Original keeper authenticates the actually issued control, independent
    PID source, only live assignment, separate administrative grant and slot.
    No access to the exclusive business lock or incomplete business logs.
    """
    a.z.flags()
    need(type(supervisor) is int and supervisor>1 and j.digest(control_pin)
         and j.digest(generation) and j.digest(python_pin),'origin')
    need(type(approved) is bytes and j.sha(approved)==control_pin,'control')
    check=a.dt.e.strict(approved)
    need(check['task']==a.dt.e.OP and check['interpreter']==python_pin and
         check['generation']==generation and check['entry']==a.dt.r.ENTRY,'lease')
    pack=a.dt.bridge.build_clean.pack_o
    body=a.file(D/'observe_pid_q.py.in',REMOTE).decode('ascii')
    body+='\nraise SystemExit(once('+str(supervisor)+','+repr(control_pin)+','+repr(generation)+'))'
    head=a.dt.r.ENV+'\n'+"printf '%s  %s\\n' "+python_pin+' '+pack.PY+' | sha256sum -c --status -\n'
    with contextlib.redirect_stdout(io.StringIO()):
        command=pack.compile_command(head,body,'DT29Q_PID',True)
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
             set(data)==set('operation control generation parent_pid parent_tick child_pid child_tick'.split())
             and data['operation']==LABEL and data['control']==control_pin
             and data['generation']==generation and data['parent_pid']==supervisor and
             all(type(data[k]) is int and data[k]>0 for k in ('parent_pid','child_pid','parent_tick','child_tick'))
             and data['child_pid']>1 and data['child_pid']!=supervisor
             and data['parent_tick']<=data['child_tick'],'pair')
        observation=dict(key=a.index(),control=control_pin,generation=generation,
                         parent_pid=supervisor,child_pid=data['child_pid'])
        return observation,data
    return command,accept
