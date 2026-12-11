"""Bind both current wrapper receipts, preserve new rows only and verify the original local log."""
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

task=Path(__file__).resolve().parents[1]
records=task/'records'
root=task.parent

def digest(b):return sha256(b).hexdigest()
def check(label,observed,expected):
    print(label,'expected',expected,'observed',observed)
    assert observed==expected,label

def collect(n,source):
    folder=root/'cl131_post_seed2_tools/phase_b/ssh_log'/f'{int(n):04d}_10.4.42.241'
    m=json.loads((folder/'meta.json').read_bytes())
    print('SSH',folder.relative_to(root),m['start'],m['end'])
    check('remote rc',m['rc'],0)
    check('request origin',digest((task/source).read_bytes()),m['request_sha256'])
    for key in ['request','stdout','stderr']:
        data=(folder/(key+'.txt')).read_bytes()
        if key=='request':data=data.replace(b'\r\n',b'\n')
        check(key+' SHA',digest(data),m[key+'_sha256'])
        print(key,'lines',len(data.splitlines()))
    return (folder/'stdout.txt').read_bytes().splitlines()

out=collect(sys.argv[1],'records/S08_PREPARATION_241.sh')
files=collect(sys.argv[2],'exec/s08_readback_241.sh')
for i,line in enumerate(out,1):
    if line.startswith((b'CHECK ',b'LAUNCH ',b'DEPLOY ',b'RECEIPT ')):
        print('stdout',i,line.decode())
result=json.loads(next(row[12:] for row in out if row.startswith(b'RESULT_JSON ')))
raw=json.dumps(result,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':')).encode()+b'\n'
want=next(row.split()[1].decode() for row in out if row.startswith(b'RECEIPT '))
check('prep receipt',digest(raw),want)
with (records/'S08_PRODUCTION_PREPARATION.json').open('xb') as f:f.write(raw)
a1=bytes.fromhex(next(row.split()[1].decode() for row in files if row.startswith(b'A1_BYTES ')))
check('production A1 local copy',digest(a1),result['a1']['receipt']['sha256'])
with (records/'S08_PRODUCTION_A1.json').open('xb') as f:f.write(a1)
shared=root/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
check('shared log after',digest(shared.read_bytes()),result['log']['snapshot_sha256'])
for role in ('base','variant'):
    print('ADDED',role,result['log'][role]['added'])
for src in ('exec/s08_prepare_241.py','exec/s08_packet.py','exec/s08_readback_241.sh','exec/s08_close.py'):
    data=(task/src).read_bytes()
    print('SOURCE',src,digest(data))
    for i,line in enumerate(data.decode('utf-8').splitlines(),1):
        hits=re.findall(r'\b(?:sudo|rm|mv|kill|unlink|rename|mkdir|open|write|copyfile|invoke)\b',line)
        if hits:print('operation',i,hits,line[:150])
