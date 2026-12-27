"""The plan of the transfer from what is on record here: pins and closings of the release draft, the pins of 07 C read on 139 tonight (t01_139.out),
the folders seen there. Usage: make_plan.py <plan.json>"""
import json
import sys
from hashlib import sha256
from pathlib import Path
X = Path(__file__).resolve().parent
Q = X.parents[1] / 'first_read_parent'
d = json.loads((Q / 'RELEASE_DRAFT_MTR_WOMD_20261223.json').read_bytes())['ledgers']
seen = {}
for f in ('t01_139.out', ):
    for x in (X / 'records' / f).read_text('utf-8').splitlines():
        if x.startswith('PINS '):
            _, s, arm, z = x.split(' ', 3)
            seen[s, arm] = json.loads(z)
assert seen['07', 'F'] == d['20261007']['F']['pins']     # the same receipt gave what was already known
d['20261007']['C']['pins'] = seen['07', 'C']
SOURCE = {'07_F': '/var/tmp/MT139-CL1311-07-a01/formal', '07_C': '/home/thsxw/MT139-CL1311-07-a01/cold/certificate',
          '07_O': '/home/thsxw/MT_CL1330_ORDER_HIGH_S07_07/formal', '07_O_CERT': '/home/thsxw/MT_CL1330_ORDER_CERT_07/certificate',
          '08_F': '/mnt/wd/thsxw/MT139-CL1311-08-a01/hot/formal', '08_C': '/mnt/wd/thsxw/MT139-CL1311-08-a01/cold/certificate',
          '08_O': '/home/thsxw/MT_CL1330_ORDER_HIGH_S08_08/formal', '08_O_CERT': '/home/thsxw/MT_CL1330_ORDER_CERT_08/certificate'}
ledgers = []
for name in ('07_O_CERT', '07_O', '08_O_CERT', '08_O', '07_F', '07_C', '08_F', '08_C'):            # the small ones first: they show the whole way
    s, arm = name.split('_', 1)
    z = d['202610' + s][arm]
    order = arm in ('O', 'O_CERT')
    assert all(len(h) == 64 and h != 'TO_BE_FILLED' for h in z['pins'].values())
    item = dict(name=name, source=SOURCE[name], inner='ledger' if order else '', pins=z['pins'], windows=5858, files=0)
    if order:
        item['closed'] = {'CLOSED': z['closed']}
    ledgers.append(item)
KEY = '/home/thsxw/.ssh/id_pull139'
SHARED = '/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/cl1341_ledgers_139_to_241_20261223'
plan = dict(mount='/home/thsxw/labdrive_home', shared=SHARED, home='/home/thsxw/cl1341_mtr_ledgers_from139_20261223',
            remote=['ssh', '-i', KEY, '-o', 'IdentitiesOnly=yes', '-o', 'BatchMode=yes', '-o', 'ConnectTimeout=20', '-o', 'StrictHostKeyChecking=yes',
                    '-o', 'UserKnownHostsFile=/var/tmp/thsxw_mtr_womd07_133_noisepull_20261212/known_hosts_139', '-o', 'ServerAliveInterval=15',
                    '-o', 'ServerAliveCountMax=8', '-c', 'aes128-gcm@openssh.com', 'thsxw@10.4.42.139'],
            ionice='ionice -c 3', piece_bytes=2 << 30, tries=20, pause_s=60, poll_s=15, wait_s=6 * 3600, keep_free_bytes=300 << 30, ledgers=ledgers)
b = (json.dumps(plan, sort_keys=True, indent=1) + '\n').encode()
with open(sys.argv[1], 'xb') as f:
    f.write(b)
print(sha256(b).hexdigest(), len(ledgers))
for z in ledgers:
    print(z['name'], z['source'], len(z['pins']))
