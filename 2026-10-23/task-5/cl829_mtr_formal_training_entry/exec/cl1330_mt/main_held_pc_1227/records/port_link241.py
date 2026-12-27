from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'_'+sys.argv[2]+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

import os,datetime
mode=sys.argv[2]
ck('thread',os.environ.get('CODEX_THREAD_ID'),'01a2747b-2e5c-7e52-aacc-9b289c34a491')
port=root/r'cl131_post_seed2_tools\phase_b\ssh_log.py'
directory=port.parent/'ssh_log'
payload=b'nvidia-smi --help >/dev/null 2>&1'
wp='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
code=port.read_bytes()
ck('original wrapper',sha(code),wp)
ck('strict pairing',all(x in code for x in [b"StrictHostKeyChecking=yes",b"BatchMode=yes",b"'thsxw@' + a.host",b"DENY.search(checked)"]),True)
for p,d in [(rec/'check_handoff02.txt','8ed2ec2e3adbc681d71fea34676bea089dc30dd2009c151a5366268fe45436e1'),(home/'receive_after_timeout.py','e9216a77a8872ebbbc7f246c76c9cccf9215c3d7eb8402ff37460201531b4e89'),(home/'request_held.sh','72db2c0a1841568656e1d54bc586426f6b8d0b075d47789311ed919d04d56bb3')]:
    ck(p.name,sha(p.read_bytes()),d)
ck('handoff02 unused',os.path.lexists(root/'cl_mainline_private_20261226/mtr_womd_main_held_1227/handoff02'),False)
say('payload digest',sha(payload))
if mode=='before':
    count=sum(p.is_dir() for p in directory.iterdir())
    say('registry count only',count)
    ck('candidate slot unclaimed',os.path.lexists(directory/('%04d_10.4.42.241'%(count+1))),False)
    say('local',datetime.datetime.now().astimezone().isoformat())
elif mode=='after':
    raw=(rec/'link241_outer.json').read_bytes()
    ck('captured output',sha(raw),sys.argv[3])
    result=json.loads(raw)
    found=re.findall(r'\[ssh_log\] #(\d+) host=10\.4\.42\.241 rc=(\S+)',result['output'])
    ck('original wrapper identity',len(found),1)
    num,exit_text=found[0]
    d=directory/(num+'_10.4.42.241')
    say('only receipt',d)
    request=(d/'request.txt').read_bytes()
    ck('request saved SHA',sha(request),sha(payload))
    data=(d/'meta.json').read_bytes()
    meta=json.loads(data)
    ck('identity',(meta['host'],meta['n'],meta['request_sha256']),('10.4.42.241',int(num),sha(payload)))
    say('meta SHA',sha(data))
    say('timestamp start/end',meta['start'],meta['end'])
    ck('wrapper reports true rc',exit_text,str(meta['rc']))
    say('wrapper rc observed',result['exit_code'],'expected 0')
    say('remote rc observed',meta['rc'],'success expected 0')
    ok=(meta['rc']==0 and result['exit_code']==0)
    for stream in ('stdout','stderr'):
        b=(d/(stream+'.txt')).read_bytes()
        ck(stream+' hash',sha(b),meta[stream+'_sha256'])
        say(stream+' bytes observed',len(b),'success expected 0')
        ok=ok and b==b''
        if stream=='stderr' and b:
            say('exact connection timeout',b.strip()==b'ssh: connect to host 10.4.42.241 port 22: Connection timed out')
    say('OUTCOME','LINK PASS' if ok else 'STOP; no retry')
ck('wrapper unchanged',sha(port.read_bytes()),wp)
ck('after',sha(src.read_bytes()),sys.argv[1])
