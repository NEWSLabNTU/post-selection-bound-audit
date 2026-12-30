from pathlib import Path
import json,sys,re,traceback
from hashlib import sha256
def h(b):return sha256(b).hexdigest()
def get(p):
    assert p.resolve(strict=True)==p and p.is_file() and p.stat().st_nlink==1
    return p.read_bytes()
def review():
    top=Path(json.load(sys.stdin))
    root=top/'ssh_log'
    host='10.4.42.241'
    call=root/('0001_'+host)
    raw=get(top/'request.sh')
    mark=json.loads(get(top/'P12_ND_29Q06.consumed'))
    assert mark==['NDPNet','control-supervise','P12_ND_29Q06','P12_ND_29Q_AUDIT06',1,'ND_RUN_30F_r3.md',
           '247ef05414fefbb0f25561c23b3d67b287a7712feb6c2a79d18de5471dce039f',
           '9c701f0ac66c5112734046af20e5e1f5ba49078a4a4f1e4e4e1aecac68015c77',h(raw)]
    assert get(top/'command.guard')==raw
    print('consumed match observed True expected True')
    print('dedicated log count observed',len(list(root.iterdir())),'expected 2')
    if not call.exists():print('no wrapper invocation directory. no confirmed send');return
    assert call.resolve(strict=True)==call
    print('request matches CRLF observed',get(call/'request.txt')==raw.replace(b'\n',b'\r\n'),'expected True')
    if not (call/'meta.json').exists():print('no final metadata');return
    m=json.loads(get(call/'meta.json'))
    assert m['n']==1 and m['host']==host and m['request_sha256']==h(raw)
    assert [json.loads(x) for x in get(root/'index.jsonl').splitlines()]==[m]
    for k in ('start','end'):
        assert re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d[+-]\d\d:\d\d',m[k])
    assert type(m['rc']) is int or m['rc']=='timeout'
    print('dedicated #1 index and metadata match, start',m['start'],'end',m['end'],'rc observed',m['rc'],'expected 0')
    so=get(call/'stdout.txt')
    se=get(call/'stderr.txt')
    assert h(so)==m['stdout_sha256'] and h(se)==m['stderr_sha256']
    print('streams match, stdout present',bool(so),'expected True, stderr empty',not se,'expected True')
    if se:
        categories=['Permission denied','No such file or directory','SyntaxError','ModuleNotFoundError','NameError','FileNotFoundError','Traceback','MemoryError','Connection refused','Connection timed out','Host key verification failed','Connection closed','Killed','Argument list too long','IndentationError','UnicodeDecodeError','ValueError','TypeError','OSError','BrokenPipeError','No space left on device']
        print('standard error categories',[x for x in categories if x.encode() in se])
    if not so:return
    try:d=json.loads(so)
    except ValueError:print('non-JSON reply');return
    idx=dict(cell='NDPNet',purpose='control-supervise',attempt='P12_ND_29Q06',domain='P12_ND_29Q_AUDIT06',sequence=1)
    if not isinstance(d,dict) or d.get('index')!=idx or type(d.get('report')) is not dict:
        print('report or administrative index absent or invalid');return
    r=d['report']
    print('terminal ok',r.get('terminal')=='ok','worker exit zero',r.get('worker_exit')==0,'19 stages',len(r.get('stages',[]))==19,'no sample misses',r.get('sample_misses')==0,'no failures',r.get('failed_stages')==[],'no gaps',r.get('unmeasured')==[])
try:review()
except BaseException as e:
    print('STOP',type(e).__name__,[(x.name,x.lineno) for x in traceback.extract_tb(e.__traceback__)])
    sys.exit(1)
