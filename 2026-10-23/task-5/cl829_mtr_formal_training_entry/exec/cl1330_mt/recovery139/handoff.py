"""Reviewed parent callback candidate only. No CLI, daemon, SSH or retry."""
import datetime, os, pwd, subprocess, sys
from pathlib import Path
from . import builder as b, gate_pc as g

D = Path(__file__).resolve().parent
HOME = Path('/home/thsxw')
J = HOME / (g.RUN + '.CL1323')
TAG = 'collect07terminalCL1314'
REVIEW = '522fab41d42be08682ad34ae3e8fa2a29f406ff954930b63b24995ffd7d8a407'
CLAIMS = '4abe61de2eac9ff45a018b0258b694f148ac3160babddff3827d0a5651ed39df'
VERDICT = 'cb2957497fba907c6aa303531f0158e5be1b8ea11dbd3800874eec13e497253e'
need, sha, encode = g.need, g.sha, g.canonical

def syncdir(p):
    fd = os.open(p, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)

def save(name, data):
    with (J/name).open('xb') as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    syncdir(J)

def now():
    return datetime.datetime.now().astimezone().isoformat()

def capture(parent, tag, command, payload):
    start = now()
    cmd = encode(dict(command=command, stdin_sha=sha(payload), start=start))
    save(tag+'.command', cmd)
    if tag == TAG:
        need(command == g.COMMAND and sha(payload) == g.TERMINAL_SHA)
        argv = command.split()
    else:
        need(tag == 'issue08')
        argv = ['/bin/bash','--noprofile','--norc','-c',command]
    try:
        r = parent.direct(tag,cmd,argv, input=payload, capture_output=True, timeout=400,
            cwd=HOME, close_fds=True, env=dict(HOME=str(HOME), USER='thsxw',
            PATH='/usr/local/bin:/usr/bin:/bin', LC_ALL='C.UTF-8'))
    except subprocess.TimeoutExpired as e:
        save(tag+'.out', e.stdout or b'')
        save(tag+'.err', e.stderr or b'')
        raise
    save(tag+'.out', r.stdout)
    save(tag+'.err', r.stderr)
    st = encode(dict(start=start,end=now(),rc=r.returncode,stdout=sha(r.stdout),stderr=sha(r.stderr)))
    save(tag+'.status', st)
    parent.witness(tag,st)
    return cmd, st, r

def on_terminal(parent, source, reviews, approved_sha):
    # Parent verifies immutable package BEFORE import, host, principal, original event,
    # unused sole transaction, disabled PC issuers and private persistent journal.
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(os.getuid()==os.geteuid()==pwd.getpwnam('thsxw').pw_uid)
    need(g.digest(approved_sha))
    rows = b.verified(D/'DELTA.tsv',approved_sha).decode('ascii').splitlines()
    for row in rows:
        h,n = row.split('\t')
        need(Path(n).name==n and (D/n).resolve(strict=True)==D/n)
        b.verified(D/n,h)
    need(Path(g.__file__)==D/'gate_pc.py' and Path(b.__file__)==D/'builder.py')
    b.verified(D/'CALLER.tsv','12754a89498a158f9c771ce292c5d2cd7c3685c13b7cecfff659aa51c07769b9')
    b.verified(D/'REVIEW.tsv','cca7cc68061c7e8681bfc6fd09051fd05694759ab9ec0d2d4f2be9981bd3e2db')
    b.verified(D/'gate_pc.py','9c7d38b067c8aab81b446aec2cd8b972e3550ae9202c372342464fe4a18ae923')
    payload = b.verified(D/'terminal07.py',g.TERMINAL_SHA)
    b.verified(source/'release.py','36e4129b1851de910696fc3f5cc4bc4197505158b69ea4bd615f6b0acb6bded9')
    b.verified(source/'release07.json',g.RELEASE)
    for n,h in [('CHAIN.sha256',g.CHAIN),('PACKAGE.sha256',g.PACKAGE)]:
        b.verified(source/n,h)
        b.manifest(source/n)
    event = encode(dict(peer='10.4.42.139',run=g.RUN,start=g.START,release=g.RELEASE,
        candidate=approved_sha,terminal=TAG,next_run=b.run,journal=str(J)))
    need(parent.claim_sole_terminal(event) == sha(event))
    J.mkdir(mode=0o700)
    syncdir(HOME)
    phase = 'reserve'
    try:
        save('event',event)
        phase = 'terminal07'
        cmd,st,r = capture(parent,TAG,g.COMMAND,payload)
        ch,sh = parent.authenticate_capture(TAG,g.COMMAND,g.TERMINAL_SHA)
        result = g.accept_capture(cmd,st,r.stdout,r.stderr,trusted_command_sha=ch,
            trusted_status_sha=sh,approved_terminal_sha=g.TERMINAL_SHA)
        record = encode(result)
        save('review07.json',record)
        phase = 'clearance'
        # Passive delivery by independent verifier. No timer, status query or default.
        decision, facts, evidence = parent.wait_verified_decisions(event,record)
        closed = result['review']['closed']
        need(decision == encode(dict(event=sha(event),review=sha(record),run=g.RUN,
            closed=closed,next_run=b.run,science07='PASS',common='COMMON_CLEAR',
            facts_sha=sha(facts))))
        need(type(evidence) is bytes and len(evidence)>0)
        save('attestations',evidence)
        save('decision',decision)
        save('facts08.json',facts)
        phase = 'prepare08'
        rel,command,tar = b.build(source,'08',g.CHAIN,
            reviews/'CHAIN_139_CL1311_r2_review2.md',REVIEW,
            reviews/'CLAIMS_CHAIN_139_CL1311_r2_review2.txt',CLAIMS,
            reviews/'DECISION_139_CL1311_r2.json',VERDICT,
            J/'facts08.json',sha(facts),J/(TAG+'.out'),result['transport_stdout'])
        phase = 'release08'
        request = encode(dict(event=sha(event),decision=sha(decision),facts=sha(facts),
            release=sha(rel),command=sha(command.encode()),stdin_sha=sha(tar)))
        # Atomic fresh check and one-use grant, including admission window.
        grant = parent.consume_current_grant(request)
        if grant is None:
            save('DEFERRED',encode(dict(phase=phase,time=now())))
            return dict(state='DEFERRED_NO_ISSUE')
        need(grant == sha(request))
        save('grant.request',request)
        save('release08.json',rel)
        phase = 'issue08'
        _,_,p = capture(parent,'issue08',command,tar)
        need(p.returncode==0 and p.stderr==b'')
        lines = p.stdout.decode().splitlines()
        need(len(lines)==3 and lines[1:]==['DEPLOYED '+b.run+' '+g.PACKAGE+' '+sha(rel),
                                         'DISPATCHED '+b.run])
        return dict(dispatch=sha(p.stdout),ticket=sha(rel),state='DISPATCHED_ONLY')
    except BaseException:
        save('HOLD',encode(dict(phase=phase,time=now())))
        raise

