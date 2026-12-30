"""Private one-shot post-return status. No credentials, authority, transport or live observation.
Caller holds the original second journal and independently approved input.
"""
import datetime, hashlib, json, sys, io, contextlib
from pathlib import Path
D=Path(__file__).resolve().parent
PREP='f50781397bc2cd418306bb13541885e644ddb3b0f91fed825e3d1ab02173acc2'
REMOTE='5dcabf907792162dc68d91ba0545f63613bd2ec930b3f9f0b6d9d81fd9306736'
LABEL='P12_DT_29P01_STOP'
def need(value,reason):
    if not value:raise ValueError(reason)
source=D/'binding_q.py'
need(source.resolve()==source and hashlib.sha256(source.read_bytes()).hexdigest()==PREP,'binding')
sys.path.insert(0,str(D))
import binding_q as b
need(Path(b.__file__)==source,'source')
a=b.port
j=a.j
def prepare(*,approved,control_pin,python_pin,generation):
    """Pure generation for the prior failed assignment. No execution of the generated text."""
    import ast
    need(j.digest(control_pin) and j.digest(generation) and j.digest(python_pin),'origin')
    need(type(approved) is bytes and j.sha(approved)==control_pin,'control')
    check=a.dt.e.strict(approved)
    need(check['task']==a.dt.e.OP and check['interpreter']==python_pin and
         check['generation']==generation and check['entry']==a.dt.r.ENTRY and
         check['grant']=='81bf0e9501bbdd6714e5318fac73eb287397810269828217b165e7a444407fcf','lease')
    pack=a.dt.bridge.build_clean.pack_o
    core=a.file(a.O/'tree_o.py','66b29606e13fe8ef9e352949302038fbb23d31151c5caf30f4845d2ad234fc61')
    names={}
    def constant(n):
        if isinstance(n,ast.Constant) and type(n.value) is str:return n.value
        if isinstance(n,ast.Name) and n.id in names:return names[n.id]
        if isinstance(n,ast.BinOp) and isinstance(n.op,ast.Add):return constant(n.left)+constant(n.right)
        raise ValueError('software')
    for n in ast.parse(core).body:
        if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('NEW','ROOT','REL','ENTRY','PY'):
            names[n.targets[0].id]=constant(n.value)
    need(pack.PY==names['PY'] and names['REL']==a.dt.r.REL and names['ENTRY']==names['REL']+'/launch_dense.py','original')
    root=names['ROOT']+'/'+names['REL']
    need(root.endswith('/P12_DT_29O01/t5/'+a.dt.r.REL),'deployed')
    body=a.file(D/'stop_state_q.py.in',REMOTE).decode('ascii')
    args=(pack.PY,root,control_pin,len(approved),generation)
    body+='\nraise SystemExit(once(*'+repr(args)+'))'
    head=pack.HEAD+"printf '%s  %s\\n' "+python_pin+' '+pack.PY+' | sha256sum -c --status -\n'
    with contextlib.redirect_stdout(io.StringIO()):
        command=pack.compile_command(head,body,'DT29Q_STOP',True)
        pack.wrapper_check(command)
    need(command.count(b'\nexec ')==1 and b'\r' not in command,'single')
    request_pin=j.sha(command)
    done=False
    def accept(*,authorized_request_pin,outer,group,raw_index):
        """Only after direct authentication of the new isolated audit and its
        original wrapper, exact invocation, original command and complete exit.
        Both administrative outputs, stay private. Retain the full receipt.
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
             set(data)==set('operation control once present start claim wait'.split()) and
             data['operation']==LABEL and data['control'] in ('absent','different','exact') and
             all(type(data[k]) is bool for k in ('once','start','claim')) and
             data['wait'] in ('unknown','zero','nonzero'),'shape')
        present=data['present']
        if data['once'] and data['control']=='exact':
            need(type(present) is dict and
                 set(present)==set('start claim opened returned wait failed incomplete administrative'.split())
                 and all(type(s) is bool for s in present.values()),'markers')
            need(data['start']==present['start'] and data['claim']==(data['start'] and present['claim'])
                 and (data['wait']!='unknown')==(data['start'] and present['wait']),'origin')
        else:
            need(present is None and not data['start'] and not data['claim'] and data['wait']=='unknown','scope')
        # Keep evidence of conflicting or incomplete states. Never grant reuse or release.
        return dict(key=a.index(),control=control_pin,generation=generation),data
    return command,accept
