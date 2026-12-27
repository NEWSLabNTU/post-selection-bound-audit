"""Entry for the owner's status export of 2026-12-22 (research 11). As go_sum2.py, for receive_stat.py.
Run from T5 with python -I -B.
  offline            render the real request in RAM; print administrative digests only; write nothing
  live <request>     one call of receive_stat.receive_once with the request digest printed by 'offline';
                     prints the administrative result only (numbers, times, digests or the hold field)
The preconditions below are facts checked by research 11 before the live call; their evidence:
  owner_order           ORDER_OWNER_DENSE_T1_STAT_20261222.md (owner's words, pinned in receive_stat.py)
  synthetic_walk        synthetic_stat_run01.txt and chain_stat_run01.txt, both RESULT: PASS
  exits_zero            DENSE_T1_ADMIN_RECEIPT_20261222_r2.md (both ends exited 0, custody receipt)
  all_closed            the same record: three seeds closed and passed
  points_authenticated  DENSE_FOUR_POINTS24_01.json 2b6e2977, the digest the four-group order bound as [C10]
  unused                no folder DenseTNT-CL1330-T1-a01-statx-r1 (checked again inside receive_once)
  no_inflight           research 11 has no other request for this experiment in flight
  no_gpu                the request runs /usr/bin/python3 with the standard library only (no CUDA, one process)"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import receive_stat as pc

if sys.argv[1:] == ['offline']:
    print(json.dumps(pc.offline()))
elif len(sys.argv) == 3 and sys.argv[1] == 'live':
    facts = dict.fromkeys(('owner_order', 'synthetic_walk', 'exits_zero', 'all_closed', 'points_authenticated',
                           'unused', 'no_inflight', 'no_gpu'), True)
    r = pc.receive_once(request_sha256=sys.argv[2], preconditions=facts)
    print(json.dumps({k: r.get(k) for k in ('n', 'host', 'start', 'end', 'rc', 'request_sha256', 'stdout_sha256',
                                            'stderr_sha256', 'accepted', 'bytes', 'binding', 'hold')}))
else:
    raise SystemExit('usage: go_stat.py offline | live <request sha256>')
