"""Local readback of our single administrative request. No remote invocation."""
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent
T=D.parents[3]
L=T/'cl131_post_seed2_tools/phase_b/ssh_log/12767_10.4.42.241'
def same(name,want,got):
    print(name,'expected',want,'observed',got,'MATCH' if want==got else 'HOLD',file=o,flush=True)
    if want!=got:raise SystemExit(2)
def h(b):
    return sha256(b).hexdigest()
def run():
    m=json.loads((L/'meta.json').read_bytes())
    req=(D/'preflight_241.sh').read_bytes()
    pin='5ecd02e156d8ea3c55da5e15c7ea1365c550c3c97e5ab4dc35bb79178cf65a09'
    same('C4250',pin,h(req))
    same('wire digest',pin,m['request_sha256'])
    # C3895 L33,43,48 sends bytes and separately records Windows text.
    same('Windows log exact CRLF rendering',h(req.replace(b'\n',b'\r\n')),h((L/'request.txt').read_bytes()))
    same('n,host,ssh rc',(12767,'10.4.42.241',0),(m['n'],m['host'],m['rc']))
    outer=(D/'records/outer_241.txt').read_text(encoding='utf8').splitlines()
    same('actual wrapper exit',1,outer.count('wrapper_rc=0'))
    same('before and after',2,outer.count('cl1328_wf_origin/p12_29h/fit_h/29i/preflight_241.sh '+pin))
    print('time as recorded',m['start'],m['end'],file=o)
    out=(L/'stdout.txt').read_bytes()
    err=(L/'stderr.txt').read_bytes()
    same('stdout',m['stdout_sha256'],h(out))
    same('stderr',m['stderr_sha256'],h(err))
    same('stderr size',0,len(err))
    same('one line',1,len(out.splitlines()))
    label,body=out.decode().split(' ',1)
    same('signal','WF_P12_PREREQ',label)
    same('signal in outer',1,outer.count(out.decode().strip()))
    result=json.loads(body)
    same('keys',sorted('facts code data_opened input_digests_checked read_authorized'.split()),sorted(result))
    same('exit',0,result['code'])
    for k in ('data_opened','input_digests_checked','read_authorized'):
        same(k,True,result[k] is False)
    same('number of facts',15,len(result['facts']))
    for k in 'stage excluded F cache 06_HEADER 06_INDEX 07_HEADER 07_INDEX 08_HEADER 08_INDEX'.split():
        same(k,'REGULAR',result['facts'][k])
    for k in 'source_manifest adapter history ledger storage'.split():
        same(k,'MATCH',result['facts'][k])
    print('RESULT: PASS',file=o)
with (D/'records/pair241.txt').open('x',encoding='utf8',newline='\n') as o:run()
