"""Original holder, PC-only readout proposal. Does not issue, reserve or connect.
The two-entry journal is closed to new requests. An independent, separately
approved, private administrative channel is required to carry the proposed bytes
and authenticate its single full log. Never call this to test for completion.
"""
import contextlib, hashlib, io, json, sys
from pathlib import Path
D=Path(__file__).resolve().parent
PORT='0e8a2b688876312fbb2489b05f5080ca8910d7fb8d9e9cb92cdebcfe3ff4cf94'
source=D/'port_p.py'
if source.resolve()!=source or hashlib.sha256(source.read_bytes()).hexdigest()!=PORT:
    raise ValueError('port')
sys.path.insert(0,str(D))
import port_p as a
if Path(a.__file__)!=source:raise ValueError('origin')
j=a.j
need=a.need
pack=a.dt.bridge.build_clean.pack_o
END='DT29P_RETURN'

def _render(*,receipt,last,request,link,observation):
    # Only the holder after cross-checks. Never get IDs from the six markers.
    ob=observation
    need(type(ob) is dict and set(ob)=={'key','control','generation','parent_pid','child_pid'}
         and j.wire(ob['key'])==j.wire(a.index()) and ob['control']==link['control']
         and ob['generation']==link['echo']['generation'] and
         all(type(ob[k]) is int and ob[k]>0 for k in ('parent_pid','child_pid'))
         and ob['parent_pid']!=ob['child_pid'],'observer')
    need(all(j.digest(v) for v in (ob['control'],ob['generation'],link['python'])) and
         last['fields']['request.txt']==j.sha(j.win(request)) and
         last['number']==2 and last['exit']==0 and j.sha(request)==link['request'],'wait-link')
    data=json.loads(receipt)
    payload=j.wire(dict(ids=[data[k] for k in ('parent','root','t5')],
            after=(a.index(),last),expected=a.EXPECTED,wrapper_exit=0,
            request_log_pin=j.sha(j.win(request)),lease=ob['control'],generation=ob['generation'],
            row=link['echo']['row'],parent_pid=ob['parent_pid'],child_pid=ob['child_pid']))
    frozen=a.file(D.parent/'held_exit.py',a.pins['held_exit.py'])
    tail=a.file(D/'readout_p.py.in',a.pins['readout_p.py.in'])
    code=(frozen+b'\n'+tail).decode('ascii')+'\nraise SystemExit(admin_only(bytes.fromhex('+repr(payload.hex())+')))'
    need(pack.PY==a.dt.r.PYTHON,'runtime')
    prefix=(a.dt.r.ENV+'\n'+"printf '%s  %s\\n' "+link['python']+" "+pack.PY+" | sha256sum -c --status -\n")
    with contextlib.redirect_stdout(io.StringIO()):
        command=pack.compile_command(prefix,code,END,True)
        pack.wrapper_check(command)
    need(command.count(b'\nexec ')==1 and b'--supervise' not in command and b'\r' not in command,'read-only')
    return command

def _verified(root,user,release,observation):
    x=a.x
    names={'ssh_log','ssh_log.py','prepared.json','INSTALL_29O.sh','CONTROL_AND_RUN.sh'}
    for n in ('1','2'):
        names.update(k+n+'.json' for k in ('wait','registration','issued','retained'))
        names.update('outer'+n+'.'+k for k in ('out','err'))
    need({v.name for v in root.iterdir()}==names,'exclusive')
    read=lambda name:x.read(root,user,name)
    requests=[read(name) for name in ('INSTALL_29O.sh','CONTROL_AND_RUN.sh')]
    groups,raw=x.history(root/'ssh_log',user,2)
    need(read('wait2.json')==j.wire(dict(outer=0)) and read('outer2.err')==read('outer1.err')==b'','no-wait')
    verified=j.reconcile(groups,raw,requests,0)
    receipt=groups[0]['stdout.txt']
    first={k:read(k+'1.json') for k in ('issued','registration','wait','retained')}
    a.dt.bridge.installation(**first,receipt=receipt)
    need(json.loads(first['retained'])['evidence']==verified[:1],'prior')
    issued=read('issued2.json')
    need(issued==j.wire(dict(key=a.index(),release=release['order_pin'],request=release['request_pin'],
                  wrapper=j.BASE,timeout=a.TIMEOUT)) and j.sha(requests[1])==release['request_pin'],'issued')
    need(read('retained2.json')==j.wire(dict(outer=0,issued=j.sha(issued),evidence=verified)),'retained')
    reg=read('registration2.json')
    link=json.loads(reg)['binding']
    need(reg==a._annex(root,user,release,j.wire(link)) and
         set(link)==set('key entry modules host wrapper timeout request control python grant software echo costs'.split())
         and j.wire(link['key'])==j.wire(a.index()) and link['entry']==PORT and link['modules']==a.FILES
         and link['host']==j.HOST and link['wrapper']==j.BASE and link['timeout']==a.TIMEOUT
         and link['software']==j.sha(receipt) and link['costs'][-2:]==[a.MAX_BYTES,a.MAX_INODES],'binding')
    return _render(receipt=receipt,last=verified[-1],request=requests[1],link=link,observation=observation)

def _once(command):
    consumed=False
    def accept(*,approved_request_pin,outer,group,raw_index):
        # Original holder only. Actual private admin issue (separate fresh one-call
        # wrapper, same pinned original program) and logs must be authenticated
        # independently and retained in that other domain. This never opens it.
        nonlocal consumed
        need(not consumed,'consumed')
        consumed=True
        need(type(outer) is int and outer==0 and approved_request_pin==j.sha(command)
             and type(group) is dict and set(group)==j.FILES and all(type(b) is bytes for b in group.values())
             and group['request.txt']==j.win(command) and group['stderr.txt']==b'','admin-audit')
        m=json.loads(group['meta.json'])
        need(type(m) is dict and set(m)==set('n host start end rc request_sha256 stdout_sha256 stderr_sha256'.split())
             and type(m['n']) is int and m['n']==1 and m['host']==j.HOST and type(m['rc']) is int and m['rc']==0
             and m['request_sha256']==approved_request_pin and m['stdout_sha256']==j.sha(group['stdout.txt'])
             and m['stderr_sha256']==j.sha(b'') and group['meta.json']==j.win(json.dumps(m,indent=1).encode())
             and type(raw_index) is bytes and raw_index==j.win((json.dumps(m)+'\n').encode()),'admin-meta')
        lo,hi=[j.datetime.datetime.fromisoformat(m[k]) for k in ('start','end')]
        need(lo.tzinfo and hi.tzinfo and lo<=hi,'admin-clock')
        out=group['stdout.txt']
        need(out in (b'00\n',b'10\n',b'01\n',b'11\n'),'status')
        flags=dict(elapsed_over=out[0]==49,observed_rss_over=out[1]==49)
        if any(flags.values()):return flags,None
        # The remote success code with both zero flags is emitted only AFTER
        # the reviewed original after_wait returns the exact matched tuple.
        return flags,a.EXPECTED
    return accept

def for_original_keeper(*,release,observation):
    """Review bytes and single-use in-process result verifier, both private.
    Check the original issuance as history, with no reuse of its time window.
    No transport, write, invented authority, recovered PID or new audit slot.
    """
    a.z.flags()
    a.slot(release)
    need(a.code()==a.pins,'code')
    with a.x.locked() as (root,user):
        command=_verified(root,user,release,observation)
    return command,_once(command)
