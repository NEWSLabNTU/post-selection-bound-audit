"""Original PC executor only. Enter solely on authenticated reviewer relay identifying CHAIN.json and matching original bytes."""
from pathlib import Path
import sys,os,hashlib,re,base64,subprocess,time,json
D=Path(__file__).resolve().parent
T=D.parent
L=D/'link'
# The separate source revision retains the original PC single-attempt namespace.
R=T/'cl1312_wf_a_site'/'WF-A-CL1312-a01'
ROLES=('export','receive')
ORDER=ROLES[::-1]
WRAPPERS=['cl471_wayformer_training/remote/ssh142.py','cl131_post_seed2_tools/phase_b/ssh_log.py']
OWNER='5d814a79caf8016eb0d25ddb7909fde2f6a2c4fc99c5cef6c38f3b104d4b014b'
REQUEST='fada3b3a1552231d153454181ff7cfb802c73a838c78736ba0b5a56d0ffee7ac'
DECISION='c2389587323b6bea80bdcbec6e45da70e004cf290940a094e4ede39710e5338a'
FOLLOWUP='81e78d895f9b450c4740fc7fb236f2bb3ca1e60c88dee5ade9eec325a528e493'
PRIOR='d3e469e426a7ae328b9a6f1be47a8e40206a62f26893a4836e9cf9558a79d4e5'
SAMPLE='ab117e6eec9923b5e8cfef06b705346b4e4afa1f28a56a2044ab0fe6904176b4'
ROUTE='pc-pipes-tls13'
def need(x):
    if not x:raise ValueError('HOLD')
def wire(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def check(p,h):
    b=p.read_bytes()
    need(sha(b)==h)
    return b
def put(n,b):
    with (R/n).open('xb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(f.fileno())
    return R/n
def admin(r,step,code,wait=60):
    i=ROLES.index(r)
    host=hosts[r]
    ip=host['ssh_ip']
    wrapper=T/WRAPPERS[i]
    check(wrapper,chain['originals'][WRAPPERS[i]])
    prefix=f"""set -eu
umask 077
test "$(id -un)" = thsxw
test "$(hostname)" = {host['host']}
exec /usr/bin/env -i PATH=/usr/bin:/bin CUDA_VISIBLE_DEVICES='' /usr/bin/python3 -ISB - <<'PY'
import os,sys,time,json,base64,stat,hashlib,subprocess
from pathlib import Path
D=Path('{host['root']}')/'{host['code']}'
def need(v):
    if not v:raise ValueError('HOLD')
def sync(p):
    fd=os.open(p,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW)
    try:os.fsync(fd)
    finally:os.close(fd)
def sha(b):return hashlib.sha256(b).hexdigest()
def fetch(p):
    t=p.lstat()
    need(t.st_uid==os.geteuid() and stat.S_ISREG(t.st_mode) and stat.S_IMODE(t.st_mode)==0o600 and t.st_nlink==1)
    need(p.resolve(strict=True)==p and t.st_size<1024*1024)
    return p.read_bytes()
def store(p,b):
    with p.open('xb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(f.fileno())
    sync(p.parent)
    need(fetch(p)==b)
need(D.parent.resolve(strict=True)==D.parent and os.getuid()==os.geteuid()==1000090)
cmd=['/usr/bin/python3','-ISB',str(D/'run.py'),'inspect','{r}','{deployment}','{approval}']
"""
    src=(prefix+code+'\nPY\n').encode()
    name=r+'_'+step
    req=put(name+'.sh',src)
    result=subprocess.run([sys.executable,'-IB','-X','utf8',str(wrapper),ip,'--script',str(req),'--timeout',str(wait)],capture_output=True,check=True)
    match=re.search(rb'\[ssh_log\] #(\d+) host='+re.escape(ip.encode())+rb' rc=0\s*$',result.stdout)
    need(match)
    folder=wrapper.parent/('ssh142_log' if i==0 else 'ssh_log')/(match[1].decode().zfill(4)+'_'+ip)
    m=json.loads((folder/'meta.json').read_bytes())
    need(m['rc']==0 and m['host']==ip and m['request_sha256']==sha(src) and m['stderr_sha256']==sha(b''))
    b=check(folder/'stdout.txt',m['stdout_sha256'])
    put(name+'.json',wire(dict(meta=m,response=json.loads(b),folder=str(folder))))
    return json.loads(b)
def deploy(r):
    files={k:base64.b64encode(v).decode() for k,v in bundle.items()}
    return admin(r,'deploy',f"""
need(not os.path.lexists(D.parent/'{hosts[r]['unit']}'))
D.mkdir(0o700)
sync(D.parent)
(D/'cl1312_wf_restricted_handoff').mkdir(0o700)
sync(D)
for n,s in {files!r}.items():store(D/n,base64.b64decode(s,validate=True))
os.chdir(D)
os.execv(cmd[0],cmd)
""")
def receive(r,n,seconds):
    need(n in ('offer','shell'))
    fields=['start','connected','reserved','isolation','process','transport','receipt','shell'] if n=='shell' else [n]
    return admin(r,n,f"""
end=time.monotonic()+{seconds}
target=D/'{n}.ready'
while not os.path.lexists(target):
    if target.name!='shell.ready' and os.path.lexists(D/'shell.ready'):
        need(os.path.lexists(target))
        break
    need(time.monotonic()<end)
    time.sleep(0.2)
marker=json.loads(fetch(target))
data=fetch(D/'{n}')
need(sha(data)==marker)
result={{'{n}':json.loads(data)}}
for k in {fields!r}:
    if k!='{n}' and os.path.lexists(D/k):result[k]=json.loads(fetch(D/k))
print(json.dumps(result))
""",seconds+35)
def bind(r,pair):
    h=sha(wire(pair))
    need(admin(r,'bind',f"""
b={wire(pair)!r}
store(D/'pair',b)
def publish_marker(name,expected):
    # Same directory, exclusive temporary, atomic RENAME_NOREPLACE. No cleanup on failure.
    import ctypes
    need(name in ('offer','shell','pair'))
    final=name+'.ready'
    tmp=final+'.pending'
    d=os.open(D,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        root=os.fstat(d)
        need(root.st_uid==os.geteuid() and stat.S_IMODE(root.st_mode)==0o700 and D.resolve(strict=True)==D)
        def verify(n):
            t=os.stat(n,dir_fd=d,follow_symlinks=False)
            need(stat.S_ISREG(t.st_mode) and stat.S_IMODE(t.st_mode)==0o600)
            need(t.st_uid==os.geteuid() and t.st_nlink==1 and t.st_size==len(expected))
            need((t.st_dev,t.st_ino)==(original.st_dev,original.st_ino))
        fd=os.open(tmp,os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_WRONLY,0o600,dir_fd=d)
        with os.fdopen(fd,'wb') as f:
            need(f.write(expected)==len(expected))
            f.flush()
            os.fsync(fd)
            original=os.fstat(fd)
        verify(tmp)
        rename=ctypes.CDLL(None,use_errno=True).renameat2
        rename.argtypes=(ctypes.c_int,ctypes.c_char_p,ctypes.c_int,ctypes.c_char_p,ctypes.c_uint)
        rename.restype=ctypes.c_int
        need(rename(d,os.fsencode(tmp),d,os.fsencode(final),1)==0)
        os.fsync(d)
        verify(final)
    finally:os.close(d)
publish_marker('pair',json.dumps(sha(b)).encode())
print(json.dumps(sha(b)))
""")==h)
def reconcile(r,raw,pid,offer,channel):
    s,c,t,p,o=map(raw.get,['start','connected','transport','process','shell'])
    b=raw['receipt']
    reg=raw['reserved']
    cmd=inspections[r]['command']
    need(s['pid']==pid==o['waiter'] and s['argv']==cmd and t['argv']==cmd[:3]+['transport']+cmd[4:])
    need(t['waiter']>0 and t['waiter']!=t['pid'] and t['start']<=t['end'])
    need(o['argv']==['/bin/bash','--noprofile','--norc','-c','"$@"; result=$?; exit "$result"','WF-A']+cmd[:3]+['watch']+cmd[4:])
    need(all(x['grant']==approval for x in (s,c,t,p,o,reg,raw['isolation'],offer)))
    need(c['transport']==offer['pid']==t['pid']==p['waiter'] and o['pid']!=t['waiter'])
    need(t['parent']==o['pid'] and offer['watch']==t['waiter'] and offer['supervisor']==pid)
    need(o['start']<=t['start']<=offer['at']<=c['at']<=p['start']<=reg['at']<=b['at']<=p['end']<=t['end']<=o['end'])
    need(s['at']<=o['start'] and raw['isolation']['at']<=reg['at'])
    need(p['raw']==0 and all(x['rc']==0 for x in (t,p,o)))
    need(c['channel']==reg['channel']==channel)
    claim=b['claim'].encode()
    done=b['done'].encode()
    v=json.loads(claim)
    scope=wire(v['scope'])
    need(sha(scope)==reg['scope'] and v['ticket']['transaction']==sha(wire(reg)))
    need(v['ticket']['evidence']==reg['evidence']==dict(owner_transfer=OWNER,review=grant['review'],deployment=deployment,
         isolation=sha(wire(raw['isolation'])),parent=sha(bundle['run.py']),transport=channel))
    need(raw['isolation']['pid']==p['pid'] and v['scope']['host']==hosts[r]['host'])
    return dict(scope=scope,claim=claim,done=done,pid=p['pid'],exit_observed=True,process_rc=p['rc'],shell_rc=o['rc'],
        transport_rc=t['rc'],complete=True,owner_transfer=OWNER,channel=channel,done_sha256=sha(done))
def route(pipes):
    def proof(n):return json.loads(check(D/'sample'/n,chain['files']['sample/'+n]))
    sample=json.loads(check(D/'sample/verified.json',SAMPLE))
    request=proof('request.json')
    need(request['session']==sample['session'] and request['program']==chain['files']['public_only.py'])
    need((L/'cipher.py').read_bytes().rstrip() in (D/'public_only.py').read_bytes())
    meta=proof('binary_commands.json')
    need(meta['sample'] is True and meta['hostkeys']==list(pipes.PINS) and meta['ssh']==pipes.EXE)
    frames=[]
    for i,r in enumerate(ROLES):
        need((hosts[r]['host'],hosts[r]['ssh_ip'])==(pipes.PEERS[i],pipes.IPS[i]))
        first=proof(r+'_offer.json')
        end=proof(r+'_receipt.json')
        started=proof(r+'_ssh_start.json')
        done=proof(r+'_ssh_exit.json')
        need(started['argv']==sha(wire(meta['argv'][r])) and done==sample['exits'][r])
        need(done['pid']==started['pid'] and done['rc']==0 and done['stderr']==sha(b''))
        who=first['identity']
        need(who==dict(host=pipes.PEERS[i],role=r,uid=1000090,session=sample['session'],pid=who['pid']))
        need(first['offer']['source'] is (r=='export') and end['identity']==who)
        need(end['sample']==sample['sample'] and end['channel']==sample['channel'])
        need(end['ack'] is True and end['closed'] is True)
        frames.append(first['offer'])
    need(sha(wire(frames))==sample['channel'])
    need(sample['sample']==sha(hashlib.shake_256(b'CL1313 PUBLIC ONLY'+bytes.fromhex(sample['session'])).digest(4096)))

def paired(pipes):
    commands={}
    for r in ORDER:
        argv=inspections[r]['command']
        expected=str(hosts[r]['root'])+'/'+hosts[r]['code']+'/run.py'
        need(argv==['/usr/bin/python3','-ISB',expected,'outer',r,deployment,approval])
        # Production only. Preserve SSH diagnostics on the PC and isolate fd 2 on the remote exec.
        code=expected.rsplit('/',1)[0]
        need(code=={'export':'/tmp3/thsxw_wf/womd_v1/wft_handoff_cl1312_code_a01',
                    'receive':'/home/thsxw/WF_TRAIN_CL1312_code_a01'}[r])
        need(all(re.fullmatch('[a-f0-9]{64}',h) for h in (deployment,approval)))
        prefix='set -eu; cd -P -- '+code+'; test "$(pwd -P)" = '+code+'; '
        commands[r]=prefix+pipes.remote(r,' '.join(argv[2:]))+' 2>/dev/null'
    jobs=pipes.Pipes(commands,lambda name,obj:put(name+'.json',wire(obj)))
    offers={}
    try:
        for r in ORDER:
            jobs.start(r)
            offers[r]=receive(r,'offer',40)['offer']
        pair={r:offers[r]['public'] for r in ROLES}
        for r in ROLES:
            need(offers[r]['grant']==approval and pair[r]['source'] is (r=='export'))
            need(pair[r]['spec']==dict(hosts=list(pipes.PEERS),route=ROUTE,pair=approval,seed=0,
                  limits=[6*(16*1024*1024+8)+33,66],seconds=475))
        need(pair['export']['der']!=pair['receive']['der'])
        channel=sha(wire([pair[r] for r in ROLES]))
        bind('receive',pair)
        bind('export',pair)
    except BaseException:
        put('pair_unreconciled',wire(dict(at=time.time_ns(),grant=approval)))
        try:jobs.waits()
        except Exception:pass
        raise
    finally:
        jobs.close_handles()
    return jobs,offers,channel

def run():
    global hosts,chain,grant,bundle,deployment,approval,inspections
    package,review_rel,review_sha=sys.argv[1:]
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    chain=json.loads(check(D/'CHAIN.json',package))
    for k,v in chain['files'].items():check(D/k,v)
    for k,v in chain['originals'].items():check(T/k,v)
    review_path=(T/review_rel).resolve(strict=True)
    need(review_path.is_relative_to(T/'cl1313_keyan10') and review_path.suffix in ('.txt','.md','.json'))
    review=check(review_path,review_sha)
    need(sha(review)==review_sha and len(review)<1024*1024)
    check(T/'cl1312_keyan10/OWNER_WF_DT_CL1312.txt',OWNER)
    check(T/'cl1312_keyan10/DECISION_CL1312.md',DECISION)
    check(T/'cl1312_wf_restricted_handoff/REQUEST_WF_HANDOFF_CL1312.md',REQUEST)
    check(T/'cl_mainline_after_cl1312_20261216/FOLLOWUP_CL1312.md',FOLLOWUP)
    check(T/'cl1312_wf_a_site_r3/CHAIN.json',PRIOR)
    manifest=(L/'DEPLOY.json').read_bytes()
    deployment=sha(manifest)
    hosts=json.loads((L/'hosts.json').read_bytes())
    verdict=json.loads(review)
    need(verdict==dict(result='PASS',unit=R.name,scope='WF-A-only',chain=package,deployment=deployment,
        owner=OWNER,request=REQUEST,decision=DECISION,followup=FOLLOWUP,route=ROUTE,sample=SAMPLE,
        prior=PRIOR,blocking_findings=[]))
    need(review.strip()==wire(verdict))
    sys.path.insert(0,str(D))
    import pipes_pc
    route(pipes_pc)
    for r in ROLES:pipes_pc.cmd(r,'')
    grant=dict(route=ROUTE,sample=SAMPLE,prior=PRIOR,followup=FOLLOWUP,owner=OWNER,request=REQUEST,decision=DECISION,package=package,review=review_sha,deployment=deployment,
        issued=time.time_ns(),attempt=1,purpose='custody_only',unit=R.name)
    approval=sha(wire(grant))
    bundle={n:check(L/n,h) for n,h in json.loads(manifest).items()}
    bundle.update({'DEPLOY.json':manifest,'grant':wire(grant),'independent':review})
    from pc_pair import check_pair
    R.mkdir()
    put('authorized.json',wire(grant))
    inspections={}
    for r in ORDER:
        observed=deploy(r)
        need(observed['manifest']==deployment and observed['approval']==approval)
        need(observed['site']['host']==hosts[r]['host'])
        inspections[r]=observed
    put('launch_once.json',wire(dict(grant=approval,at=time.time_ns(),commands=inspections)))
    jobs,offers,channel=paired(pipes_pc)
    exits=None
    try:exits=jobs.waits()
    except Exception:put('binary_unreconciled',wire(dict(at=time.time_ns(),grant=approval)))
    pids={r:offers[r]['supervisor'] for r in ROLES}
    raw={}
    for r in ORDER:
        try:raw[r]=receive(r,'shell',520)
        except Exception:put(r+'_unreconciled',wire(dict(at=time.time_ns(),grant=approval)))
    need(exits is not None and set(raw)==set(ROLES))
    for r in ROLES:
        start=json.loads((R/(r+'_ssh_start.json')).read_bytes())
        need(exits[r]['pid']==start['pid'] and start['argv']==sha(wire(jobs.commands[r])))
        need(start['at']<=exits[r]['at'] and exits[r]['rc']==0 and exits[r]['stderr']==sha(b''))

    verified={r:reconcile(r,raw[r],pids[r],offers[r],channel) for r in ORDER}
    check_pair(verified)
    put('custody.json',wire(dict(grant=grant,channel=channel,at=time.time_ns(),records=raw,ssh_exits=exits,offers=offers,downstream_release=False)))
if __name__=='__main__':run()
