"""Read-only: which ledger variants of the queue does the rule of chain118.py itself accept as released.  Runs on 118, takes no lock, writes nothing.
usage: python3 -B check_release.py CHAIN_FOLDER"""
import json
import sys
from pathlib import Path

Q = Path(sys.argv[1])
sys.path.insert(0, str(Q / 'tools'))
import chain118  # noqa: E402

q = json.loads((Q / 'QUEUE_S06.json').read_bytes())
good = total = 0
for t in q['tasks']:
    for lane, v in sorted(t['on'].items()):
        if t['kind'] != 'ledger':
            continue
        ok, why = chain118.Lane.released(None, v)
        job = chain118.sha_file(v['job']) == v['job_sha256']
        total += 1
        good += ok and job
        print('RELEASED' if ok and job else 'NOT', t['name'], lane, v['job_sha256'], why or '', 'needs', ' '.join(v['needs']))
print('RELEASE_CHECK %s %d/%d' % ('PASS' if good == total == 12 else 'FAIL', good, total))
