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
    mark=json.loads(get(top/'P12_ND_29Q07.consumed'))
    assert mark==['NDPNet','control-supervise','P12_ND_29Q07','P12_ND_29Q_AUDIT07',1,'ND_RUN_30H.md',
           'fcaa3fc340d36114ae967cecf4217eccd2f36def397b3a7fda63a6ecb9cc5df1',
           '0573a43b804192e118d5a7c6364a123f7526db88382ba3ed42a4a136f7c120a3',h(raw)]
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
    assert m['rc']==1 and so==b'ND07_FAIL supervise ValueError\n' and se==b''
    assert get(call/'request.txt')==raw.replace(b'\n',b'\r\n')
    print('authenticated error: supervise ValueError. Terminal acceptance NOT established.')
try:review()
except BaseException as e:
    print('STOP',type(e).__name__,[(x.name,x.lineno) for x in traceback.extract_tb(e.__traceback__)])
    sys.exit(1)
