"""Summarise a read118_seed08 record and test the store-identity premise used by the 08 launcher (no server access).

Premise (dispatch item 8): a store whose size equals the build receipt, whose sha256 printed in formal_06_07/identity.log
equals the build receipt, and whose ctime is earlier than the moment that hashing began (first line of identity.log),
has not changed since it was hashed. ctime is set by the kernel on any write or metadata change.
Usage: python -B check_read118.py <record path>
"""
import datetime
import json
import sys
from pathlib import Path

text = Path(sys.argv[1]).read_text(encoding='utf-8')
j = json.loads(next(x for x in text.splitlines() if x.startswith('READ118 '))[len('READ118 '):])
for p, (d, size, mt, ct) in j['sha256'].items():
    print(f'SHA {d} {size:>12} mtime {mt[:19]} ctime {ct[:19]} {p}')
for k in ('R_listing', 'formal_listing', 'deps_listing', 'launcher_listing', 'formal_08_exists', 'seed08_launcher_exists',
          'tmp_cache', 'receipt_keys', 'dense07_epochs'):
    print(f'{k}: {j[k]}')
il = j['identity_log']
print('identity.log first lines:', json.dumps(il['first'])[:600])
print('identity.log last lines:', json.dumps(il['last'])[:600])
t0 = datetime.datetime.fromisoformat(il['first'][0].strip())
print('hashing began (identity.log line 1):', t0.isoformat())
n_ok, bad = 0, []
for root_id, nbytes, sha, size, mt, ct in j['stores']:
    ok = size == nbytes and il['store_sha'].get(root_id) == sha and datetime.datetime.fromisoformat(ct) < t0
    n_ok += ok
    if not ok:
        bad.append((root_id, nbytes, size, sha[:12], il['store_sha'].get(root_id, '')[:12], ct))
print(f'stores {len(j["stores"])}; premise holds for {n_ok}; total bytes {sum(s[1] for s in j["stores"]):,}')
print('latest store ctime:', max(s[5] for s in j['stores']))
for b in bad:
    print('PREMISE_FAILS', b)
print('ndp07 last memory:', j['ndp07_last_memory'][:300])
print('ndp07 last update:', j['ndp07_last_update'])
print('dense supervisor launch:', j['dense_supervisor_launch'][:400])
print('dense06 receipt:', j['dense06_receipt'][:700])
print('dense07 receipt:', j['dense07_receipt'][:300])
print('supervisor 06_07 tail:', json.dumps(j['supervisor_06_07'][-500:]))
print('dense supervisor tail:', json.dumps(j['dense_supervisor_tail'][-400:]))
