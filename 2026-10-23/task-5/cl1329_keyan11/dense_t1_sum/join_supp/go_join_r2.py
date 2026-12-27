"""Entry for the owner's supplementary joint reading of 2026-12-22, r2 (owner's r2 approval, research 11). As go_join.py,
for receive_join_r2.py.
Run from T5 with python -I -B.
  offline            render the real request in RAM; print administrative digests only; write nothing
  live <request>     one call of receive_join.receive_once with the request digest printed by 'offline';
                     prints the administrative result only (numbers, times, digests or the hold field)
The preconditions below are facts checked by research 11 before the live call; their evidence:
  owner_order           ORDER_OWNER_DENSE_T1_JOIN_20261222.md (owner's words, pinned in receive_join.py)
  synthetic_walk        synthetic_join_r5_run01.txt and chain_join_r2_run01.txt, both RESULT: PASS (seed.json written by
                        the registered private(); the r1 program holds at schema on it, r2 reaches complete)
  exits_zero            DENSE_T1_ADMIN_RECEIPT_20261222_r2.md (both ends exited 0, custody receipt)
  all_closed            the same record: three seeds closed and passed
  points_authenticated  DENSE_FOUR_POINTS24_01.json 2b6e2977, the digest the four-group order bound as [C10]
  unused                no folder DenseTNT-CL1330-T1-a01-joinx-r2 (checked again inside receive_once)
  no_inflight           research 11 has no other request for this experiment in flight
  no_gpu                CUDA_VISIBLE_DEVICES empty, one thread, nice 19, one process
  code_precheck         ssh_log #10586 (read-only): host, interpreter and numpy pins, 101 deployed members exact,
                        restricted folders and the four files of the right kind, 917 GiB free, the new folder and
                        the addendum both absent; the r1 folder holds the code copy and NOTE.json only"""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import receive_join_r2 as pc  # noqa: E402

if sys.argv[1:] == ['offline']:
    print(json.dumps(pc.offline()))
elif len(sys.argv) == 3 and sys.argv[1] == 'live':
    facts = dict.fromkeys(('owner_order', 'synthetic_walk', 'exits_zero', 'all_closed', 'points_authenticated',
                           'unused', 'no_inflight', 'no_gpu', 'code_precheck'), True)
    r = pc.receive_once(request_sha256=sys.argv[2], preconditions=facts)
    print(json.dumps({k: r.get(k) for k in ('n', 'host', 'start', 'end', 'rc', 'request_sha256', 'stdout_sha256',
                                            'stderr_sha256', 'accepted', 'bytes', 'binding', 'hold')}))
else:
    raise SystemExit('usage: go_join.py offline | live <request sha256>')
