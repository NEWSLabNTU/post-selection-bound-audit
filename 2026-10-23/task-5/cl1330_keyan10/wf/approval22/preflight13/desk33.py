"""PC desk for one named own_base check only. No networking. No signer.
Use prepare only after independent verification of a specific stage authorization.
Confirm validity, no other signed/outstanding issuance, authorized origin and role
outside this script. A digest by itself is never evidence of authority.
"""
from pathlib import Path
import hashlib,json,re,sys,os,types
from datetime import datetime
D=Path(__file__).resolve().parent
T=D.parents[3]
O=T/'cl_mainline_operations_20261222'
K=T/'cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc/own33_pc'
B=T/'cl131_post_seed2_tools/phase_b'
ISSUE='WF7B241_OWN33_A01'
I=D/('issue_'+ISSUE)
HOST='10.4.42.241'
PROOF='b289aa85936bd292e6926e789f284a1ce7aab60147f57d263877510050b6fe15'
BODY='24cb8796ca3d90a68d43ece8be0b1cde8fdf00322119a41d14982af23900db15'
PROGRAM='8b68131d6bb598c4a7668591f41ec5ee6e246eccc7d0bd86add6c1aa0b4bd98b'
CHECK='4ac50009003cda37d647789997b8663583fd9de3176a4438497a6841d73a56fa'
SSH='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
ROOT='/home/thsxw/wf_nuplan_7b_241_a01'
def need(x):
    if not x:raise ValueError('STOP')
def H(b):return hashlib.sha256(b).hexdigest()
def pin(x):
    need(type(x) is str and re.fullmatch('[0-9a-f]{64}',x) and int(x,16)>0)
    return x
def pack(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
def obj(b):
    def unique(p):
        need(len(dict(p))==len(p))
        return dict(p)
    return json.loads(b,object_pairs_hook=unique)
def exact(p,h):
    b=p.read_bytes()
    need(H(b)==pin(h))
    return b
def put(p,b):
    with p.open('xb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(f.fileno())
    need(p.read_bytes()==b)
def admin(n,request_sha,response_sha):
    need(type(n) is int and n>=10443)
    d=B/'ssh_log'/('%d_%s'%(n,HOST))
    raw=(d/'meta.json').read_bytes()
    m=obj(raw)
    need(m['host']==HOST and m['n']==n and type(m['rc']) is int and m['rc']==0)
    need(m['request_sha256']==request_sha==H((d/'request.txt').read_text('utf8').encode()))
    need(m['stdout_sha256']==response_sha and m['stderr_sha256']==H(b'') and not (d/'stderr.txt').read_bytes())
    need(datetime.fromisoformat(m['end'])>=datetime.fromisoformat(m['start']))
    return exact(d/'stdout.txt',response_sha),H(raw),m
def verify():
    w=types.ModuleType('witness13')
    p=D/'witness13.py'
    w.__file__=str(p)
    exec(compile(exact(p,CHECK),str(p),'exec'),vars(w))
    w.verify()
    exact(B/'ssh_log.py',SSH)
    exact(D/'host33.py',BODY)
    exact(K/'own33.py',PROGRAM)
    data,meta,_=admin(10443,'6005e5f3b1772183ac20e2df3d1607aa2539d7d6d5781ed9b55714d955e9c088',PROOF)
    need(meta=='06c0b53b716ff85aac8f80c9d9972e6bd9d51218809a0af74620d1e80456b31c')
    need(obj(data.splitlines()[0])==dict(absent=True,host='newslab-server-241',root=ROOT,
         observed_ns=1797912347516597401,uid=1000090,unused=None))
    print('PC',ISSUE,'desk',H(Path(__file__).read_bytes()),'issue path absent',not os.path.lexists(I))
    return w
def ticket(w,grant,grant_sha):
    path=Path(grant).resolve(strict=True)
    need(path.parent==O and path.suffix=='.md')
    raw=exact(path,grant_sha).decode('utf8')
    claims=path.with_name('CLAIMS_'+path.stem+'.txt').read_text('utf8').splitlines()
    need('draft sha256 after fill: '+grant_sha in claims and claims[-1]=='RESULT: PASS')
    need(all(x in raw for x in (ISSUE,w.OWNER,H(Path(__file__).read_bytes()),BODY,PROGRAM,PROOF,w.ANALYSIS)))
    return dict(issue=ISSUE,item13=w.OWNER,program=PROGRAM,outer=BODY,grant=grant_sha,root_proof=PROOF,
                analysis=w.ANALYSIS,truth_join=False)
def render(t):
    # Only the two reviewed, public Python files and administrative hashes travel out.
    parts=[b'set -euo pipefail',b'umask 077',
           b"exec env -i PATH=/usr/bin:/bin LANG=C.UTF-8 LC_ALL=C CUDA_VISIBLE_DEVICES= /usr/bin/nice -n 19 /usr/bin/ionice -c 3 /usr/bin/python3 -IBS - <<'WF33_END'",
           b'import hashlib,json,types,sys',b't='+pack(t).replace(b':false',b':False'),
           b'def load(b,h,name):',b'    if hashlib.sha256(b).hexdigest()!=h:raise ValueError()',
           b'    m=types.ModuleType(name)',b'    exec(compile(b,name,"exec"),vars(m))',b'    return m',
           b'try:',b'    host=load('+repr(exact(D/'host33.py',BODY)).encode()+b',t["outer"],"host33")',
           b'    own=load('+repr(exact(K/'own33.py',PROGRAM)).encode()+b',t["program"],"own33")',
           b'    host.run(own,t)',b'except BaseException:',b'    print("STOP",flush=True)',b'    sys.exit(1)',b'WF33_END']
    data=b'\n'.join(parts)+b'\n'
    compile(b'\n'.join(parts[3:-1]),'<transport>','exec')
    return data
def prepare(t):
    need(not os.path.lexists(I))
    script=render(t)
    I.mkdir()
    put(I/'ticket.json',pack(t))
    put(I/'request.sh',script)
    print('prepared once',ISSUE,H(script))
def checked(raw,t):
    y=obj(raw)
    need(pack(y)+b'\n'==raw and set(y)=={'ticket','host','root','root_id','custody_id','lock_sha',
          'receipt_sha','status','completed_ns','done_sha'})
    need(pack(t)==pack(y['ticket']) and y['host']=='newslab-server-241' and y['root']==ROOT and y['status']=='MATCHED')
    for k in ['root_id','custody_id']:
        a=y[k]
        need(len(a)==4 and all(type(x) is int for x in a) and a[0]==2065 and a[1]>0 and a[2:]==[1000090,0o700])
    need(y['root_id']!=y['custody_id'] and type(y['completed_ns']) is int and y['completed_ns']>1797912347516597401)
    need(len({pin(y[k]) for k in ('lock_sha','receipt_sha','done_sha')})==3)
    done=y.pop('done_sha')
    need(H(pack(y))==done)
    return dict(y,done_sha=done)
def accept(t,n,response):
    need(n>10443 and I.resolve(strict=True)==I and (I/'ticket.json').read_bytes()==pack(t))
    script=render(t)
    need((I/'request.sh').read_bytes()==script)
    put(I/'accept.reserved',pack(dict(n=n,stdout_sha256=pin(response),ticket_sha256=H(pack(t)))))
    raw,meta,m=admin(n,H(script),response)
    y=checked(raw,t)
    out=pack(dict(result=y,ssh_meta=meta,n=n,stdout_sha256=response,request_sha256=H(script),
                  end=m['end'],exit_code=m['rc']))
    put(I/'accepted.json',out)
    print('accepted',n,H(out))
def main(a):
    need(sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode and not sys.flags.optimize)
    w=verify()
    if a==['verify']:return
    need((len(a)==3 and a[0]=='prepare') or (len(a)==5 and a[0]=='accept'))
    t=ticket(w,a[1],a[2])
    if a[0]=='prepare':prepare(t)
    else:accept(t,int(a[3]),a[4])
if __name__=='__main__':main(sys.argv[1:])
