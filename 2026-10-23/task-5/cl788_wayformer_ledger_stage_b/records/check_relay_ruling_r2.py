"""Verify the current ruling and the local relay status at resumption."""
from hashlib import sha256
from pathlib import Path


task = Path(__file__).resolve().parents[1]
records = task/'records'
name = 'RULING_CL788_RELAY_LOCAL_SCP_r2'
want = '249b9387b200ad23aa02fdf81af74d3ec7e124c1b85736a01379b4198e68b28c'


def check(label, observed, expected):
    print(f'{label} observed={observed!r} expected={expected!r}', flush=True)
    if observed != expected:
        raise ValueError(label)


data = (task/(name+'.md')).read_bytes()
check('ruling SHA-256', sha256(data).hexdigest(), want)
receipt = (task/('CLAIMS_'+name+'.txt')).read_text(encoding='utf-8').splitlines()
check('CLAIMS bound digest', receipt.count('draft sha256 after fill: '+want),1)
check('CLAIMS terminal status',receipt[-1].strip(),'RESULT: PASS')
claims = data.decode().split('```claims',1)[1].split('```',1)[0].strip().splitlines()
check('ruling claims',len(claims),3)
for row in claims:
    key, kind, name, expected = [part.strip() for part in row.split('|')]
    if kind not in {'sha','exec'}:
        raise ValueError(kind)
    check(key+' '+name,sha256((task.parent/name).read_bytes()).hexdigest(),expected)

log = (records/'S05_FULL_RELAY_RAW.txt').read_text(encoding='utf-8-sig')
check('previous first-leg connection ended', 'scp.exe: Connection closed' in log and 'non-zero exit status 255' in log, True)
check('previous automatic second leg output', 'CL788_RELAY_COMPLETE' in log or ' -> thsxw@10.2.15.142:' in log, False)
partial = records/'s05_full_01/history_cache.tar'
print(f'previous partial archive logical bytes={partial.stat().st_size} reference complete bytes=4564572160')
check('verified-offset coverage',3494150144 <= partial.stat().st_size < 4564572160,True)
print('RULING_STEP0_PASS')
