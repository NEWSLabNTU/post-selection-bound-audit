"""On 241: the folder and the release of the label-free pass on the twelve real ledgers. It opens the lists of the inputs only to hash them, no ledger, no
label. For each correction table it writes the 'files' field of the candidate as canonical JSON, whose digest must be the closing's 'artifact'.
Everything is made new and once. Usage: make_free41.py <FACTS.json> <its sha256> <new folder> <new spare folder on another disk> <code folder> <hours of validity>"""
import json
import os
import sys
import time
from pathlib import Path

FACTS, PIN, HOME, SPARE, CODE, HOURS = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4]), Path(sys.argv[5]).resolve(), float(sys.argv[6])
sys.path.insert(0, str(CODE))
import release41
from store41 import need, put, sha, wire

b = FACTS.read_bytes()
need(sha(b) == PIN, 'facts_changed')
facts = json.loads(b)
for x in (HOME, SPARE):
    x.mkdir(mode=0o700)
origins = dict(path=str(HOME / 'origins.json'), sha256=put(HOME / 'origins.json', facts['origins'].encode()))
need(origins['sha256'] == facts['origins_sha256'], 'origins')
tables = {}
for s, pair in facts['pairs'].items():
    closed = json.loads(Path(pair, 'CLOSED.json').read_bytes())
    files = json.loads(Path(pair, 'out', 'candidate.json').read_bytes())['files']
    path = HOME / ('files_%s.json' % s)
    pin = put(path, wire(files))
    print('table', s, 'files observed', pin, 'closing says', closed['artifact'])
    need(pin == closed['artifact'], 'table_files')
    tables[s] = dict(origins=origins, closed=dict(path=pair + '/CLOSED.json'), files=dict(path=str(path)), fit=dict(path=pair + '/out/fit.private'))
now = time.time_ns()
doc = release41.TEMPLATE(True)
doc.update(run=HOME.name, interpreter=facts['interpreter'], valid_from_ns=now, expires_ns=now + int(HOURS * 3600e9), root=str(HOME / 'root'), spare_root=str(SPARE), code_root=str(CODE),
           code=release41.manifest(CODE), inputs=facts['inputs'], ledgers=facts['ledgers'], tables=tables, poll_seconds=5)
doc['science']['tolerance'] = [1e-7, 1e-10]
pin = put(HOME / 'RELEASE.json', wire(doc))
print('files of code', len(doc['code']), 'digest of their list', sha(wire(doc['code'])))
print('host', os.uname().nodename, 'uid', os.getuid(), 'closed places', doc['labels']['closed'])
print('RELEASE', HOME / 'RELEASE.json', pin)
