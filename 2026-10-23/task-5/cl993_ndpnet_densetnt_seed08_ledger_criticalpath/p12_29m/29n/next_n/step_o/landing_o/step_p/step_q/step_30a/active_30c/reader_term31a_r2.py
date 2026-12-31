"""Original holder only. In-memory builder and receipt adapter for a distinct
single-call administrative instance during the one live business attempt.
No audit-domain creation, sender, main-audit read or authority here.
"""
import datetime, hashlib, json, sys, io, contextlib
from pathlib import Path
D=Path(__file__).resolve().parent
PREP='289a6f8469997476c201015d6de7c1cdcf97918c0d1549647eebdf95d044dbcd'
REMOTE='b5d4d26dd0640c6ba6306fed70a4200e6efc686a7f8d5c8951c27a6937d45145'
LABEL='P12_DT_30A01_TERM'
OBSERVATION_KEY=('DenseTNT','term-PID',LABEL,'P12_DT_30A_TERM_AUDIT02',1)
B=D.parent/'work/landing_o/step_p/step_q'
def need(value,reason):
    if not value:raise ValueError(reason)
source=B/'binding_30a.py'
need(source.resolve()==source and hashlib.sha256(source.read_bytes()).hexdigest()==PREP,'binding')
sys.path.insert(0,str(B))
import binding_30a as b
need(Path(b.__file__)==source,'source')
a=b.port
j=a.j
PAIR=('parent_pid','parent_tick','child_pid','child_tick')
IO=('rchar','wchar','syscr','syscw','read_bytes','write_bytes')
def valid(pair):
    need(type(pair) is tuple and len(pair)==4 and all(type(v) is int and v>0 for v in pair)
         and min(pair[0],pair[2])>1 and pair[0]!=pair[2] and pair[1]<=pair[3],'witness')
def prepare(*,approved,control_pin,python_pin,generation,pair,prior_request):
    valid(pair)
    need(j.digest(control_pin)
         and j.digest(generation) and j.digest(python_pin),'origin')
    need(type(approved) is bytes and j.sha(approved)==control_pin,'control')
    check=a.dt.e.strict(approved)
    need(check['task']==a.dt.e.OP and check['interpreter']==python_pin and
         check['generation']==generation and check['entry']==a.dt.r.ENTRY,'lease')
    pack=a.dt.bridge.build_clean.pack_o
    body=a.file(D/'pair_term31a_r2.py.in',REMOTE).decode('ascii')
    body+='\nraise SystemExit(once('+repr(control_pin)+','+repr(generation)+','+repr(pair)+'))'
    head=a.dt.r.ENV+'\n'+"printf '%s  %s\\n' "+python_pin+' '+pack.PY+' | sha256sum -c --status -\n'
    with contextlib.redirect_stdout(io.StringIO()):
        command=pack.compile_command(head,body,'DT30A1_TERM',True)
        pack.wrapper_check(command)
    need(command.count(b'\nexec ')==1 and b'\r' not in command,'single')
    # Match the actual prior command in the original private audit byte for
    # byte, including the interpreter hash check, control, generation and pair.
    old=a.file(D/'pair_term30c.py.in','2ec1e67362cd3d7cb6f98328a89598aef25a9867f505b722c69918634061862f').decode('ascii')
    expected=command.replace(a.file(D/'pair_term31a_r2.py.in',REMOTE),old.encode('ascii'),1)
    need(expected!=command and type(prior_request) is bytes and prior_request==expected,'previous')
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
        if type(data) is dict and data.get('sent') is False:
            need(j.wire(data)+b'\n'==out and set(data)==set(
                'operation control generation sent missing_open missing_signal checked reason'.split())
                and data['operation']==LABEL and data['control']==control_pin
                and data['generation']==generation and data['reason']=='PRIOR_NOT_EXCLUDED'
                and data['missing_open'] is False and data['missing_signal'] is False
                and type(data['checked']) is int and data['checked']>0,'no-signal')
            return None,data
        need(type(data) is dict and j.wire(data)+b'\n'==out and
             set(data)==set('operation control generation parent_pid parent_tick child_pid child_tick sent at checked worker_exited missing_open missing_signal'.split())
             and data['operation']==LABEL and data['control']==control_pin
             and data['generation']==generation and type(data['parent_pid']) is int and data['parent_pid']>1 and
             all(type(data[k]) is int and data[k]>0 for k in ('parent_pid','child_pid','parent_tick','child_tick'))
             and data['child_pid']>1 and data['child_pid']!=data['parent_pid']
             and data['parent_tick']<=data['child_tick'],'pair')
        need(tuple(data[k] for k in PAIR)==pair and data['sent'] is True and
             type(data['worker_exited']) is bool and type(data['at']) is int and
             type(data['checked']) is int and 0<data['at']<=data['checked'],'term-status')
        need(type(data['missing_open']) is bool and type(data['missing_signal']) is bool
             and (data['missing_open'] or data['missing_signal']),'native-proof')
        observation=dict(key=a.index(),control=control_pin,generation=generation,
                         parent_pid=data['parent_pid'],child_pid=data['child_pid'])
        return observation,data
    return command,accept

