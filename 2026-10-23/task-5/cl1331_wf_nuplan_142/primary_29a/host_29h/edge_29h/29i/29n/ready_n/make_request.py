"""PC renderer for a review copy. No credentials, execution, SSH or allocation."""
from pathlib import Path
import ast
import hashlib
import json
import os
import re
import shlex
import stat

D = Path(__file__).resolve().parent
T5 = D.parents[6]
BASE = D.parent.parent/'29n2'
DESK = T5/'cl_mainline_coord_resume_20261226/takeover'
WRAPPER = T5/'cl131_post_seed2_tools/phase_b/ssh_log.py'
LOG = WRAPPER.parent/'ssh_log'
SITE = '10.4.42.241'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
NAME = 'p09_host_29n_a01'
ENTRY = '7d370ccabe4f1929f351608848cecc53a0c6d559b17b5f02d4498a756b0aa1f4'
INIT = 'acd67501ada8e1a1989ae92b2a36033256935a8862ae44c568178ec7cbc6c926'
PLAN = 'c66878293d1ef7678c6c39214decedcd4d8e33311f48401cab492d22113102c2'
OBS = '5c0b5059eebc3cde9448552bd5b493702048acfcf12f25f79123e98270f2aeaf'
SSH = 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
PRE = '30b139d4419c2861a5fd13bf643df97b6cfa9d068f26e6f551ea1aa8abd222be'
PREC = 'f0aa76257eb8bf753407d312086dabe4c581456c5014986f7032cf4d635e91df'
REQUEST = D/'request_software.sh'
HEADER = "nvidia-smi --help >/dev/null 2>&1 || exit 70\nset -euo pipefail\numask 077\nulimit -c 0\n"


def need(ok, why):
    if not ok:
        raise ValueError(why)


def h(data):
    return hashlib.sha256(data).hexdigest()


def enc(obj):
    return (json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode('ascii')


def signature(st):
    need(stat.S_ISREG(st.st_mode) and st.st_ino,'regular file')
    return st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns


def exact(path,pin=None):
    need(path.is_absolute() and path.resolve(strict=True)==path and path.is_relative_to(T5),'local path')
    before=signature(path.lstat())
    with path.open('rb') as src:
        need(signature(os.fstat(src.fileno()))==before,'open identity')
        body=src.read()
        need(signature(os.fstat(src.fileno()))==before and len(body)==before[2],'read identity')
    need(signature(path.lstat())==before and (pin is None or h(body)==pin),'content identity')
    return body


def authority(doc,claims,pin,cpin):
    need(doc.parent==DESK and doc.suffix=='.md' and
         claims==doc.with_name('CLAIMS_'+doc.stem+'.txt'),'approval origin')
    lines=exact(claims,cpin).decode('utf-8-sig').splitlines()
    need(lines[1]=='draft sha256 after fill: '+pin and lines[-1]=='RESULT: PASS','approval receipt')
    return exact(doc,pin).decode('utf-8-sig')


def guard(script,wrapper):
    code=script.decode('utf-8')
    guards={item.targets[0].id:re.compile(ast.literal_eval(item.value.args[0]))
            for item in ast.parse(wrapper).body if isinstance(item,ast.Assign)
            and getattr(item.targets[0],'id',None) in ('DENY','RM')}
    need(set(guards)=={'DENY','RM'} and not any(p.search(code) for p in guards.values()),
         'original command policy')


def prepare():
    authority(DESK/'PRIMARY_ORIGIN_AND_SETUP_29N.md',DESK/'CLAIMS_PRIMARY_ORIGIN_AND_SETUP_29N.txt',PRE,PREC)
    authority(DESK/'P09_HOST_OBSERVE_29N.md',DESK/'CLAIMS_P09_HOST_OBSERVE_29N.txt',
              '899c2b1434f30fc03da39f7b671d0ce19fb14fad83d038ae77e3d004892d8126',
              '9947bcd9c887b55bec2c55cd06d32c690f11a25c72d7de403fe04c69ef8d8031')
    wrapper=exact(WRAPPER,SSH)
    logged=LOG/('12824_'+SITE)
    prior=exact(logged/'stdout.txt',OBS)
    meta=json.loads(exact(logged/'meta.json','39aee6954d10b55527c738c0d959652c8fcc73f0508339d85a6211688774ea57'))
    probe=exact(BASE/'parent29n2.sh','788c8769e2281fa0174f27e02ec0e0e87c3b3d8e77d0e37978cca02d2ebaac75')
    need((meta['host'],meta['n'],meta['rc'],meta['request_sha256'],meta['stdout_sha256'],meta['stderr_sha256'])
         ==(SITE,12824,0,h(probe),h(prior),h(b'')) and prior==enc(json.loads(prior)),'observation')
    init=exact(BASE/'init29n2.py',INIT)
    plan=exact(BASE/'SOFTWARE56.json',PLAN)
    body=exact(D/'put_software.py',ENTRY)
    ns={'__name__':'p09_exact_initializer'}
    exec(compile(init,'init29n2.py','exec',dont_inherit=True),ns)
    need((ns['NAME'],ns['PY'],ns['STATION'],ns['PLAN'])==(NAME,PY,SITE,PLAN),'fixed host')
    def approved(rel):
        buf=exact(T5/rel)
        guard(buf,wrapper)
        return buf
    files=ns['collect_software'](plan,approved)
    return wrapper,body,plan,init,prior,files


def render():
    wrapper,body,plan,init,prior,files=prepare()
    data=enc(dict(init=init.decode('utf-8'),plan=plan.decode('utf-8'),
                  observation=prior.decode('utf-8'),files={k:v.decode('utf-8') for k,v in files.items()}))
    # Data is a literal JSON argument to the Bash builtin, never an external argv,
    # a shell command, eval, archive, or a file extracted by the receiving host.
    quoted=shlex.quote(data[:-1].decode('ascii'))
    launcher=shlex.quote(body.decode('ascii'))
    cmd=("builtin printf '%s\\n' "+quoted+" | "+PY+" -IBS -X utf8 -c "+
         launcher+" "+str(len(data))+" "+h(data)+"\n")
    request=(HEADER+cmd).encode('ascii')
    need(b'\r' not in request and b'\x00' not in request,'wire format')
    for item in (init,plan,body,prior,request):
        guard(item,wrapper)
    return request,h(data)
