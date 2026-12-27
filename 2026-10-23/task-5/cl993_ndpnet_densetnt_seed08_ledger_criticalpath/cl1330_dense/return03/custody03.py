"""Original PC role, conditional a03 close only. No watcher and no self-authorization.
Caller verifies direct assignment, original exit facts and exclusive slot outside this helper.
Arguments: exit|project, authenticated assignment JSON path, independently supplied SHA,
and for project only: accepted original ssh_log number and PC exit241.json SHA.
No command to create an assignment. No action on import.
"""
from pathlib import Path
import hashlib,json,sys,os,time,subprocess,re,shlex
D=Path(__file__).resolve().parent
T=D.parents[2]
K=T/'cl1329_keyan11/newnum/a03/r2'
E=K/'e9_a03/event'
LOG=T/'cl131_post_seed2_tools/phase_b/ssh_log.py'
GRID=K/'numeric_a03/k6r3/GROUPS_CL1318.tsv'
THREAD='01a2747b-aabd-7103-94aa-b78314d8e14e'
AUTH=T/'cl1330_keyan10/t1/DELEGATED_K6_RETURN.txt'
PERMIT='ce2063cf17dbb5bd2402b8558d38c0a33f1d83ce9d41c3c3da6380e580b1b98e'
RULE='5ef0fd9fdc10334a38677422adfb8724a3a858fbd22afdbca719d157dfb2f96f'
def check(b):
    if not b:raise ValueError('hold')
def sha(b):return hashlib.sha256(b).hexdigest()
def exact(p,h=None):
    check(p.resolve(strict=True)==p and p.is_file() and p.stat().st_nlink==1)
    b=p.read_bytes()
    if h is not None:check(sha(b)==h)
    return b
def load_project():
    from types import ModuleType
    p=ModuleType('approved_projection')
    exec(compile(exact(D/'project03.py'),str(D/'project03.py'),'exec'),p.__dict__)
    return p
def verify_inputs(p):
    exact(AUTH,RULE)
    exact(LOG,'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
    exact(E.parent/'pc24.py','312995b950b8abacd2f9aed8e1a15e23ecfc52f85edcec2a3fdc01b4ec9c2dcd')
    exact(E.parent/'admin24.py','03f18f841bc7021b1c4f0500d53b71ed34190dd2b0ed45dc1bc4f7afaf913fed')
    exact(K/'numeric_a03/runtime24.py','fbf82aff2d98c15189101e8e6baf15381e060b5c58673944025cb2bb03505a6c')
    exact(K/'numeric_a03/k6r3/series19.py','2db37581577595ba56c093c074aca9c1ea4acbb85ae5027d08479ea8f53d3b2f')
    a=p.decode(exact(K/'stage_a03.json',PERMIT),p.wire)
    check(exact(E/'permit.json',PERMIT)==p.wire(a) and a['terminal_by']==p.DEADLINE)
    f=p.decode(exact(K/'grant_a03.json',p.GRANT),p.wire)
    check(f['attempt']==a['attempt']==p.A and f['expires_ns']==p.EXPIRES)
    check(f['sessions']['241']==p.EVENT==sha(exact(E/'stage241.json')))
    go=p.decode(exact(E/'issue.json',p.GO),p.wire)
    bind=p.decode(exact(E/'bind241.json',go['prepared']),p.wire)
    check(bind['authorization']==go['grant']==p.GRANT and bind['configuration']==p.CFG)
    check(bind['plans'][2]==p.READER and bind['sessions']==f['sessions'])
    d=p.decode(exact(E/'detach241.json','a8139e318ad52c1a8bbb25cd6dd13c4ecb23f0238a7667ad519c51d80bef91d0'),p.wire)
    check(d['pid']==p.PID)
    raw=exact(GRID,p.PLAN)
    p.order(raw)
    return raw
def validate(p,a,mode):
    check(mode in ('exit','project') and a['op']==mode and a['attempt']==p.A)
    check(a['operator']==THREAD and a['authority']==RULE and a['session']==p.EVENT and a['go']==p.GO)
    check(a['exclusive'] is True and a['slot241'] is True and a['in_flight'] is False)
    check(a['terminal_confirmed'] is True and a['fault'] is False)
    check(type(a['until'])==int and time.time()<a['until']<=p.DEADLINE)
    p.pin(a['terminal_evidence_sha256'])
    p.pin(a['allocation_sha256'])
    p.exit_ok(a['terminal'])
    if mode=='exit':
        check(a['role11']=='offline_not_collecting' and a['no_prior_request'] is True)
    else:
        check(a['role11'] in ('offline_not_collecting','exit_collected_and_handed_back'))
        check(a['original_exit_accepted'] is True and a['no_prior_projection'] is True)
def pack(p,raw,exit_hash):
    p.pin(exit_hash)
    body=exact(D/'project03.py')+b'\n'+exact(D/'domain03.py')
    tail=("\ntry:\n    result=restricted_once("+repr(exit_hash)+","+repr(raw)+")\n"
          "    print('K6_PROJECTION',wire(result).decode())\n"
          "except BaseException:\n    raise SystemExit('HOLD K6 projection') from None\n")
    return b"set -eu\nulimit -c 0\n/usr/bin/python3 -IB - <<'K6DONE'\n"+body+tail.encode()+b'K6DONE\n'
def log_receipt(p,num,raw,tag):
    check(num.isdigit() and int(num)>0)
    folder=LOG.parent/'ssh_log'/('%04d_10.4.42.241'%int(num))
    meta=json.loads(exact(folder/'meta.json'),object_pairs_hook=p.unique)
    check(meta['n']==int(num) and meta['host']=='10.4.42.241' and meta['rc']==0)
    check(meta['request_sha256']==sha(raw))
    check(exact(folder/'request.txt').replace(b'\r\n',b'\n')==raw)
    out=exact(folder/'stdout.txt',meta['stdout_sha256'])
    check(not exact(folder/'stderr.txt',meta['stderr_sha256']))
    check(out.startswith(tag) and out.count(b'\n')==1 and out.endswith(b'\n'))
    return p.decode(out[len(tag):-1],p.wire)
def once(path,data):
    with path.open('xb') as f:
        check(f.write(data)==len(data))
        f.flush();os.fsync(f.fileno())
def check_original(p,num,h,terminal):
    # Read the existing request; never reconstruct it in the event directory.
    raw=exact(E/'exit241.sh')
    lines=raw.decode().splitlines()
    check(lines[:3]==['set -eu','umask 077','ulimit -c 0'] and len(lines)==4)
    check(lines[3].startswith("printf '%s' 'PN6Q====' | base32 -d | "))
    check(shlex.split(lines[3].split(' | ')[-1])==['/usr/bin/python3','-IB',
        p.ROOT.as_posix()+'/code/admin24.py','exit','241',p.EVENT,sha(b'{}')])
    check(lines[3].count('|')==2)
    x=log_receipt(p,num,raw,b'E9_ADMIN ')
    check(exact(E/'exit241.json',p.pin(h))==p.wire(x)==p.wire(terminal))
    p.exit_ok(x)
def run(args):
    mode,path,digest,*rest=args
    check(__debug__ and sys.flags.isolated and sys.dont_write_bytecode)
    p=load_project()
    a=json.loads(exact(Path(path),p.pin(digest)),object_pairs_hook=p.unique)
    for name in ('custody03.py','project03.py','domain03.py'):
        exact(D/name,p.pin(a['code'][name]))
    raw=verify_inputs(p)
    validate(p,a,mode)
    if mode=='exit':
        check(not rest and not any(os.path.lexists(E/n) for n in ('exit241.sh','exit241.json')))
        once(D/'exit.intent',p.wire(dict(assignment=digest,operator=THREAD,attempt=p.A)))
        check(time.time()<a['until'])
        subprocess.run([sys.executable,'-IB',str(E.parent/'pc24.py'),'exit','stage_a03.json',PERMIT],
                       check=True,cwd=T)
        check(exact(E/'exit241.json')==p.wire(a['terminal']))
        print('ORIGINAL_EXIT',sha(exact(E/'exit241.json')))
        return
    num,h=rest
    check(num==str(a['exit_log']) and h==a['exit_sha256'])
    check_original(p,num,h,a['terminal'])
    data=pack(p,raw,h)
    check(sha(data)==a['projection_sha256'])
    check(not os.path.lexists(D/'read241.sh') and not os.path.lexists(D/'receipt.json'))
    once(D/'projection.intent',p.wire(dict(assignment=digest,operator=THREAD,attempt=p.A,request=sha(data))))
    once(D/'read241.sh',data)
    check(exact(D/'read241.sh')==data and time.time()<a['until'])
    pr=subprocess.run([sys.executable,'-B',str(LOG),'10.4.42.241','--script',str(D/'read241.sh'),'--timeout','160'],
                      cwd=T,capture_output=True,check=True)
    [n]=re.findall(rb'\[ssh_log\] #([0-9]+) host=10\.4\.42\.241 rc=0',pr.stdout)
    v=log_receipt(p,n.decode(),data,b'K6_PROJECTION ')
    check(v['exit_sha']==h and v['attempt']==p.A and v['go']==p.GO and v['configuration']==p.CFG)
    check(v['release'] is False and v['certified'] is False and len(v['passing'])==107)
    once(D/'receipt.json',p.wire(v))
    print('PROJECTION_ONLY',n.decode(),sha(p.wire(v)))
if __name__=='__main__':
    try:run(sys.argv[1:])
    except Exception:raise SystemExit('HOLD; preserve evidence, no retry') from None
