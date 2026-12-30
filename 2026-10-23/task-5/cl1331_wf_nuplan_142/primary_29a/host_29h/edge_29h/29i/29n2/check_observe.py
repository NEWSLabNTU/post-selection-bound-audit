"""Only local copies and SSH numbering. This checker cannot send a request."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timedelta, timezone
import ast
import contextlib
import json
import re
import sys
import traceback

D=Path(__file__).resolve().parent
T5=D.parents[5]
R=D/'records'
ORDER=T5/'cl_mainline_coord_resume_20261226/takeover/P09_HOST_OBSERVE_29N.md'
CLAIMS=ORDER.with_name('CLAIMS_P09_HOST_OBSERVE_29N.txt')
SSH=T5/'cl131_post_seed2_tools/phase_b/ssh_log.py'
LOG=SSH.parent/'ssh_log'
REQ=D/'parent29n2.sh'
RAW='788c8769e2281fa0174f27e02ec0e0e87c3b3d8e77d0e37978cca02d2ebaac75'
APPROVED='899c2b1434f30fc03da39f7b671d0ce19fb14fad83d038ae77e3d004892d8126'
HOST='10.4.42.241'
TIME=timezone(timedelta(hours=8))


def digest(data):
    return sha256(data).hexdigest()


def check(key,obs,exp):
    print(key,'observed',obs,'expected',exp,flush=True)
    if type(obs)!=type(exp) or obs!=exp:
        raise AssertionError(key)


def validate(msg,n,request,so,se):
    if not (msg['host']==HOST and type(msg['n']) is int and msg['n']==n
            and type(msg['rc']) is int and msg['rc']==0 and not se
            and request.replace(b'\r\n',b'\n')==REQ.read_bytes()
            and msg['request_sha256']==RAW
            and msg['stdout_sha256']==digest(so) and msg['stderr_sha256']==digest(se)):
        return False
    j=json.loads(so)
    return (list(sorted(j))==sorted(('state','root','absent','owned_wx','parent','executable','version','sha256'))
            and j['root']=='p09_host_29n_a01' and j['absent'] is True and j['owned_wx'] is True
            and j['state']=='OBSERVED_ONLY' and re.fullmatch('[0-9a-f]{64}',j['sha256']) is not None
            and all(type(j[k]) is list and len(j[k])==l and all(type(x) is int for x in j[k])
                    for k,l in [('parent',2),('executable',4),('version',3)]))


def before():
    pair=CLAIMS.read_bytes()
    check('claims',digest(pair),'9947bcd9c887b55bec2c55cd06d32c690f11a25c72d7de403fe04c69ef8d8031')
    doc=ORDER.read_bytes()
    check('order',digest(doc),APPROVED)
    lines=pair.decode('utf-8-sig').splitlines()
    check('approval',(lines[1],lines[-1]),('draft sha256 after fill: '+APPROVED,'RESULT: PASS'))
    pins=[x.split(' | ') for x in doc.decode('utf-8-sig').splitlines() if ' | sha | ' in x]
    check('claims count',len(pins),20)
    for label,_,path,pin in pins:
        check(label,digest((T5/Path(path).relative_to('T5')).read_bytes()),pin)
    body=REQ.read_bytes()
    check('request bytes',len(body),2035)
    check('request digest',digest(body),RAW)
    cmd=body.decode('ascii')
    check('first',cmd.splitlines()[0],'nvidia-smi --help >/dev/null 2>&1 || exit 70')
    check('interp',cmd.splitlines()[1],"exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS -X utf8 - <<'P09_PARENT_29N2'")
    ss=SSH.read_text(encoding='utf-8-sig')
    check('original account and transport',all(x in ss for x in
        ("'thsxw@' + a.host","'BatchMode=yes'","'StrictHostKeyChecking=yes'","input=data",
         "remote = 'bash --noprofile --norc -s'")),True)
    guards={node.targets[0].id:re.compile(ast.literal_eval(node.value.args[0]))
        for node in ast.parse(ss).body if isinstance(node,ast.Assign)
        and getattr(node.targets[0],'id',None) in ('DENY','RM')}
    for k in ('DENY','RM'):
        check(k,guards[k].findall(cmd),[])
    check('pretested',(R/'first_29n2.txt').read_text(encoding='utf-8').splitlines()[-1],
          'PASS PC only, virtual observer and 56 synthetic files; no live credentials or deployment')
    check('test exit',(R/'after_29n2.txt').read_text(encoding='utf-8-sig').splitlines()[0],'exit=0')
    so=json.dumps(dict(state='OBSERVED_ONLY',root='p09_host_29n_a01',parent=[1,2],owned_wx=True,
         absent=True,executable=[1,2,3,4],version=[3,10,22],sha256='1'*64)).encode()
    fake=dict(n=1,host=HOST,rc=0,request_sha256=RAW,stdout_sha256=digest(so),stderr_sha256=digest(b''))
    check('mock good',validate(fake,1,body,so,b''),True)
    check('mock wrong rc',validate(dict(fake,rc=1),1,body,so,b''),False)
    check('mock wrong digest',validate(dict(fake,stdout_sha256='2'*64),1,body,so,b''),False)
    check('mock short',validate(fake,1,body[:-1],so,b''),False)
    dirs=[p.name for p in LOG.iterdir() if p.is_dir()]
    n=len(dirs)+1
    check('prior numbered',('12823_'+HOST) in dirs,True)
    check('next unused',any(x.startswith(f'{n:04d}_') for x in dirs),False)
    now=datetime.now(TIME)
    print('host time',now.isoformat())
    check('within observation window',
          datetime(2026,12,29,13,13,tzinfo=TIME)<=now<datetime(2026,12,29,14,0,tzinfo=TIME),True)
    print('NEXT_UNRESERVED',n)


def after():
    n=int(sys.argv[2])
    check('number',(R/'observe_before.txt').read_text(encoding='utf-8').splitlines()[-1],
          'NEXT_UNRESERVED '+str(n))
    d=LOG/(f'{n:04d}_'+HOST)
    meta,request,so,se=[(d/k).read_bytes() for k in ('meta.json','request.txt','stdout.txt','stderr.txt')]
    msg=json.loads(meta)
    print('time',msg['start'],msg['end'],'ssh rc',msg['rc'])
    print('meta',digest(meta),'request.txt',digest(request),'raw',msg['request_sha256'])
    print('stdout',digest(so),'stderr',digest(se))
    check('receipt',validate(msg,n,request,so,se),True)
    print('OBSERVED_ONLY')


if __name__=='__main__':
    target={'before':before,'after':after}[sys.argv[1]]
    with (R/('observe_'+sys.argv[1]+'.txt')).open('x',encoding='utf-8') as log:
        with contextlib.redirect_stdout(log),contextlib.redirect_stderr(log):
            try:
                target()
            except BaseException:
                traceback.print_exc()
                raise
