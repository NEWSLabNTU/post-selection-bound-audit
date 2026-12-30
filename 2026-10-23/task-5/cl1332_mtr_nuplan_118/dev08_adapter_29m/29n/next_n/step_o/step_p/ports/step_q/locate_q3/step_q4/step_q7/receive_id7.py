"""Offline reader for the narrow P06 identity delta. No CLI, path reads or issuance.
Receive only the four retained wrapper streams and the caller's own terminal record.
Historical continuity is separate from trusted build verification and live loading.
"""
from datetime import datetime, timedelta
import hashlib
import json
import re

REQUEST='3eca62f4b0db5d32159cad97ba5c29ee0c331b8f51faa9914f2e4038ee3640d9'
WRAPPER='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
REL='cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/P06_ID_29Q7.sh'
COMMAND='python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script '+REL+' --timeout 90'
HOST='newslab-server-241'
ROOT='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128'
BIN=ROOT+'/bin/python3.10'
EXE='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
HISTORY='283bc13f44f489bc92a6f7d95386898edd83726e7539f1e87f0542a2ca927bb1'
DIST='h5py-3.16.0.dist-info/'
ENTRY='h5py/__init__.py'
META=DIST+'METADATA'
WHEEL=DIST+'WHEEL'
EXT=r'h5py/(?:[A-Za-z_]\w*/)*[A-Za-z_]\w*(?:\.cpython-310-x86_64-linux-gnu|\.abi3)?\.so'


def check(ok,label):
    if not ok:
        raise ValueError(label)


def sha(b):
    check(type(b) is bytes,'bytes')
    return hashlib.sha256(b).hexdigest()


def read_json(raw):
    def unique(items):
        obj=dict(items)
        check(len(items)==len(obj),'duplicate')
        return obj
    return json.loads(raw.decode('utf-8'),object_pairs_hook=unique)


def digest(s):
    return type(s) is str and re.fullmatch('[0-9a-f]{64}',s) and bool(s.strip('0'))


def previous(report):
    """Use the already verified administrative certificate. No raw station input."""
    check(sha(report)==HISTORY,'history')
    lines=report.decode('utf-8-sig').splitlines()
    def get(n,name):
        prefix=name+' observed '
        check(lines[n-1].startswith(prefix),'history field')
        value=lines[n-1][len(prefix):].split(' expected ')[0]
        check(digest(value),'history digest')
        return value
    return dict(entry=get(71,'h5py'),meta=get(102,'h5py.METADATA'),
                record=get(106,'h5py.RECORD'))


def frame(raw):
    check(type(raw) is bytes and 0<len(raw)<=131072 and raw.count(b'\n')==1,'frame')
    x=read_json(raw)
    check((json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode('ascii')==raw,'encoding')
    check(type(x) is dict and set(x)=={'kind','host','python','exe_sha256','reported','h5py',
          'release','loaded','authorization'} and x['kind']=='P06_ID_Q7_OBSERVATION','kind')
    check(x['host']==HOST and x['python']==BIN and x['exe_sha256']==EXE,'identity')
    check(x['release'] is False and x['loaded'] is False and x['authorization'] is False,'boundary')
    check(type(x['reported']) is str and re.fullmatch(r'3\.10\.[0-9]+',x['reported']),'version')
    h=x['h5py']
    check(type(h) is dict and set(h)=={'directory','record_sha256','declared','tags','build'}
          and h['directory']==DIST and digest(h['record_sha256']),'locator')
    tags=h['tags']
    check(type(tags) is list and 0<len(tags)<=16 and all(type(s) is str and
          re.fullmatch(r'cp310-(?:cp310|abi3)-[A-Za-z0-9_.]{1,128}',s) for s in tags)
          and tags==sorted(set(tags)),'tags')
    check(h['build'] is None or type(h['build']) is str and
          re.fullmatch(r'[0-9][A-Za-z0-9_.]{0,63}',h['build']),'build')
    declared=h['declared']
    fixed={ENTRY,META,WHEEL}
    check(type(declared) is dict and fixed<set(declared) and len(declared)<=259,'coverage')
    names=set()
    for k,v in declared.items():
        check(type(v) is list and len(v)==2 and digest(v[0]) and
              type(v[1]) is int and 0<v[1]<10**12,'row')
        if k not in fixed:
            check(len(k)<=255 and re.fullmatch(EXT,k,re.ASCII),'extension')
            module=k.split('.')[0].replace('/','.')
            check(module not in names,'ambiguous')
            names.add(module)
    return x


def continuity(x,old):
    h=x['h5py']
    # Install-side values only. These must never be used as independent release pins.
    check(h['record_sha256']==old['record'],'record continuity')
    check(h['declared'][ENTRY][0]==old['entry'],'entry continuity')
    check(h['declared'][META][0]==old['meta'],'metadata continuity')


def receive(request,wrapper,files,terminal,*,number,start,until,history,log):
    """start inclusive, until exclusive, both explicit Taipei timestamps from the future order.
    The caller separately holds the authorized number, slot and original process exit.
    """
    def equal(k,observed,expected):
        log(k,'observed=',observed,'expected=',expected)
        check(type(observed) is type(expected) and observed==expected,k)
    equal('wrapper',sha(wrapper),WRAPPER)
    equal('request',sha(request),REQUEST)
    equal('files',sorted(files),['meta.json','request.txt','stderr.txt','stdout.txt'])
    meta=read_json(files['meta.json'])
    equal('fields',sorted(meta),sorted('n host start end rc request_sha256 stdout_sha256 stderr_sha256'.split()))
    equal('given number',type(number) is int and number>0,True)
    equal('number',meta['n'],number)
    equal('host',meta['host'],'10.4.42.241')
    a,b,c,d=map(datetime.fromisoformat,(start,meta['start'],meta['end'],until))
    equal('timezone',[v.utcoffset() for v in (a,b,c,d)],[timedelta(hours=8)]*4)
    equal('window',a<=b<=c<d,True)
    equal('command',terminal['cmd'],COMMAND)
    equal('wrapper exit',terminal['exit_code'],0)
    equal('real exit',meta['rc'],0)
    equal('sent',meta['request_sha256'],REQUEST)
    equal('saved copy',sha(files['request.txt']),sha(request.replace(b'\n',b'\r\n')))
    out,err=files['stdout.txt'],files['stderr.txt']
    equal('stdout',sha(out),meta['stdout_sha256'])
    equal('stderr',sha(err),meta['stderr_sha256'])
    equal('error size',len(err),0)
    suffix='\n[ssh_log] #%d host=10.4.42.241 rc=0\n'%number
    equal('terminal',sha(terminal['output'].replace('\r\n','\n').encode('utf8')),sha(out+suffix.encode()))
    observed=frame(out)
    equal('history pin',sha(history),HISTORY)
    old=previous(history)
    h=observed['h5py']
    for k,v in (('entry',h['declared'][ENTRY][0]),('meta',h['declared'][META][0]),
                ('record',h['record_sha256'])):
        equal('historical '+k,v,old[k])
    continuity(observed,old)
    log('observation',observed,'expected=software metadata only, no issuance or loading')
    return dict(observation=observed,number=number,start=meta['start'],end=meta['end'],
                raw=sha(out),history=HISTORY,authorization=False)
