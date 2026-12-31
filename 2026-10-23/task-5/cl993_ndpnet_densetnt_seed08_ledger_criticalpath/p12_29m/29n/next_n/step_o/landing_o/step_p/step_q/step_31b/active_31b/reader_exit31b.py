"""Original holder only. In-memory builder and receipt adapter for a distinct
single-call administrative instance after verified business return.
No audit-domain creation, sender, main-audit read or authority here.
"""
import datetime, hashlib, json, sys, io, contextlib
from pathlib import Path
D=Path(__file__).resolve().parent
PREP='7117a283fb33926a1aa3b2c3a80d0634e8c5839d628b3e271b978298070a4f91'
REMOTE='362d1fe80a99610def842a72189d4c316bf9c91addc11769f169110c7c430968'
LABEL='P12_DT_31B01_EXIT'
OBSERVATION_KEY=('DenseTNT','exit-admin',LABEL,'P12_DT_31B_EXIT_AUDIT01',1)
B=D.parent/'work/landing_o/step_p/step_q'
def need(value,reason):
    if not value:raise ValueError(reason)
source=B/'binding_31b.py'
need(source.resolve()==source and hashlib.sha256(source.read_bytes()).hexdigest()==PREP,'binding')
sys.path.insert(0,str(B))
import binding_31b as b
need(Path(b.__file__)==source,'source')
a=b.port
j=a.j
def prepare(*,control_pin,python_pin,generation):
    need(j.digest(control_pin) and j.digest(generation) and j.digest(python_pin),'origin')
    pack=a.dt.bridge.build_clean.pack_o
    body=a.file(D/'status_exit31b.py.in',REMOTE).decode('ascii')
    body+='\nraise SystemExit(once('+repr(control_pin)+'))'
    head=a.dt.r.ENV+'\n'+"printf '%s  %s\\n' "+python_pin+' '+pack.PY+' | sha256sum -c --status -\n'
    with contextlib.redirect_stdout(io.StringIO()):
        command=pack.compile_command(head,body,'DT31B1_EXIT',True)
        pack.wrapper_check(command)
    need(command.count(b'\nexec ')==1 and b'\r' not in command,'single')
    request_pin=j.sha(command)
    done=False
    def accept(*,authorized_request_pin,outer,group,raw_index):
        """Only after direct authentication of the new isolated audit and its
        original wrapper, exact invocation, original command and complete exit.
        Both outputs, stay private. Retain the full receipt.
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
        need(type(data) is dict and set(data)=={'wait','exit','elapsed_ns','present','category'}
             and j.wire(data)+b'\n'==out,'frame')
        exists=data['present']
        need(type(exists) is dict and set(exists)=={'opened','returned','failed','incomplete','administrative'}
             and all(type(v) is bool for v in exists.values()) and type(data['wait']) is bool,'flags')
        if data['wait']:
            need((type(data['exit']) is int or data['exit'] is None) and
                 type(data['elapsed_ns']) is int and data['elapsed_ns']>=0,'child')
        else:
            need(data['exit'] is None and data['elapsed_ns'] is None,'absent')
        need((exists['failed'] and type(data['category']) is str and data['category'] in a.dt.e._CATEGORIES)
             or (not exists['failed'] and data['category'] is None),'classification')
        return dict(key=a.index(),control=control_pin,generation=generation,request=request_pin),data
    return command,accept
