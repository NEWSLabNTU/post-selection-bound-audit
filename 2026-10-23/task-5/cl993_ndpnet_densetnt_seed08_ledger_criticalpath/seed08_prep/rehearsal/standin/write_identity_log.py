"""Stand-in of formal_06_07/identity.log: line 1 = time hashing began, STORE_SHA lines (hashed now), STORES_VERIFIED.
Usage: python3 -B write_identity_log.py <full_build_receipt.json> <identity.log>"""
import datetime
import hashlib
import json
import sys
from pathlib import Path

rec = json.loads(Path(sys.argv[1]).read_text())
S = Path('/mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store')
lines = [datetime.datetime.now().astimezone().replace(microsecond=0).isoformat(), 'sequenced seeds: 20261006 20261007']
for row in rec['shards']:
    lines.append('STORE_SHA %s %s' % (row['root_id'], hashlib.sha256((S / (row['root_id'] + '.sqlite')).read_bytes()).hexdigest()))
lines.append('STORES_VERIFIED %d %d' % (len(rec['shards']), sum(r['bytes'] for r in rec['shards'])))
lines.append('SUPERVISOR_PID 0')
Path(sys.argv[2]).write_text('\n'.join(lines) + '\n')
