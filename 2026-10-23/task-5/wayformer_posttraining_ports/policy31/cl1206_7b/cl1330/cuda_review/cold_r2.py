"""CL1330. Audit locally first. --place only after original independent cold-install approval."""
import os,sys,shlex,subprocess,hashlib,json,importlib.util
from pathlib import Path as P
Z=P(__file__).resolve().parent
T=Z.parents[4]
L=T/'cl131_post_seed2_tools/phase_b/ssh_log.py'
SSH=P('C:/Windows/System32/OpenSSH/ssh.exe')
HOST='10.4.42.241'
EXE='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
def need(ok):
    if not ok:raise ValueError('HOLD')
def sha(b):return hashlib.sha256(b).hexdigest()
def check(p,h):
    need(p.resolve(strict=True)==p and p.is_file())
    b=p.read_bytes()
    need(sha(b)==h)
    return b
def exact(p,b):
    with p.open('xb') as f:
        need(f.write(b)==len(b))
        f.flush()
        os.fsync(f.fileno())
    need(p.read_bytes()==b)
def main():
    need(sys.argv[1:] in (['--audit'],['--place']) and sys.flags.isolated and sys.flags.dont_write_bytecode)
    check(SSH,'66d3f42e4e82343157effb8c5116c1591f6fb3fa73aa3b2aa1090703fbb9e7b5')
    check(L,'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
    spec=importlib.util.spec_from_file_location('ssh_log',L)
    policy=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(policy)
    stage=check(Z/'stage.py','948fed276dfb3f6b5d54b59a87eb5432b20fff9b046559a24993fe84df85d13e')
    local=check(Z/'place.sh','f519d39c5a1a39ea09619202a81aa6af0200213fa7353998ee5e926b1b5b35cf')
    data=local.split(b"<<'WF_PLAIN_DEPLOY'\n",1)[1].removesuffix(b'WF_PLAIN_DEPLOY\n')
    need(sha(data)=='d725ae9efa9b32d841237ed034376fbb4fce1d8dba26d232e39b2dba7846b167')
    header,tail=data.split(b'\n',1)
    need(header+b'\n'==check(Z/'INSTALL.json','1be66b615d15d75301546977afed8650eb387f0cd80955e95e77ed96e5b00b4d'))
    cfg=json.loads(header)
    fixed={'review/outer.py':'008644c6e44d64240e0ab0c9ce092ba955a3b448bcc70d124474f3d5f819fdcb',
           'review/outer.template.py':'c3876e570d9750710a8f93f45985597f8e93b241f7ec8b95bb0de0f8a492446f'}
    hits=0
    i=len(header)+1+sum(n for a,b,n in cfg['patch'])
    for name,n in cfg['plain']:
        raw=data[i:i+n]
        i+=n
        need(sha(raw)==cfg['final'][name])
        if name in fixed:
            need(sha(raw)==fixed[name])
            lines=raw.decode().splitlines()
            need([x.strip() for x in lines if policy.DENY.search(x)]==
                 ['receiver.shutdown(socket.SHUT_WR)','sender.shutdown(socket.SHUT_RD)'])
            hits+=2
    tokens=[m.group(0) for m in policy.DENY.finditer(data.decode())]
    print('stdin token audit observed',tokens,'expected',['shutdown']*4,flush=True)
    need(i==len(data) and hits==4 and tokens==['shutdown']*4)
    need(not policy.RM.search(data.decode()))
    cmd=EXE+' -IBS -c '+shlex.quote(stage.decode())+' '+sha(data)
    need(HOST in policy.HOSTS and not policy.DENY.search(cmd) and not policy.RM.search(cmd))
    need(shlex.split(cmd)==[EXE,'-IBS','-c',stage.decode(),sha(data)])
    print('expected 4 socket calls, observed',hits,'expected no denied command, observed clear',flush=True)
    print('command',sha(cmd.encode()),'data',sha(data),'members',len(cfg['final']),flush=True)
    if sys.argv[1]=='--audit':return
    exact(Z/'records/cold.intent',sha(data).encode())
    n=sum(p.is_dir() for p in policy.LOG.iterdir())+1
    d=policy.LOG/('%04d_%s'%(n,HOST))
    d.mkdir()
    exact(d/'request.txt',cmd.encode())
    exact(d/'stdin.txt',data)
    meta=dict(n=n,host=HOST,start=policy.now(),request_sha256=sha(cmd.encode()),stdin_sha256=sha(data))
    args=[str(SSH),'-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15',
          '-o','ServerAliveInterval=15','-o','ServerAliveCountMax=4','thsxw@'+HOST,cmd]
    rc='no client'
    so=se=b''
    try:
        proc=subprocess.run(args,input=data,capture_output=True,timeout=180)
        rc,so,se=proc.returncode,proc.stdout,proc.stderr
    except subprocess.TimeoutExpired as e:
        rc,so,se='timeout',e.stdout or b'',e.stderr or b''
    finally:
        exact(d/'stdout.txt',so)
        exact(d/'stderr.txt',se)
        meta.update(end=policy.now(),rc=rc,stdout_sha256=sha(so),stderr_sha256=sha(se))
        exact(d/'meta.json',json.dumps(meta,indent=1).encode())
        with (policy.LOG/'index.jsonl').open('a',encoding='utf8') as f:
            f.write(json.dumps(meta)+'\n')
            f.flush()
            os.fsync(f.fileno())
        print('SSH journal',n,rc,sha(so),flush=True)
    need(rc==0 and not se)
    suffix='%d %s'%(len(cfg['final']),sha(header))
    expected=['SOURCE_RUNTIME 166 '+suffix]+['READBACK %s %s %s'%(n,h,h) for n,h in sorted(cfg['final'].items())]+['PLACED '+suffix+' NO_TICKET_NO_RUN']
    need(so==('\n'.join(expected)+'\n').encode())
    print('READBACK PASS',suffix)
if __name__=='__main__':main()
