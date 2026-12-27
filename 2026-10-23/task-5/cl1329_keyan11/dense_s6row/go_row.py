"""Entry for the S6 whole-row extraction s6row-r1 (research 11, 2026-12-23), for receive_row.py; as go_join_r2.py.
Run from T5 with python -I -B.
  offline            render the real request in RAM; print administrative digests only; write nothing
  live <request>     one call of receive_row.receive_once with the request digest printed by 'offline';
                     prints the administrative result only (numbers, times, digests or the hold field)
The preconditions below are facts checked by research 11 before the live call; their evidence:
  owner_order      SUPP02_NDP_T1_MEMORY_AND_EARLY_SEAL_20261223.md (ed9732bc...) section 3, forwarded by the owner;
                   record ORDER_S6ROW_20261223.md (pinned in receive_row.py)
  synthetic_walk   synthetic_row_run02.txt (2 accept, 6 reject, 1 unread-file case: RESULT: PASS) and
                   chain_row_run01.txt (real receiving chain, transport stand-in: RESULT: PASS)
  source_accepted  dense_t1_sum/join_supp/admin_join_10587.txt: joinx-r2 accepted, result e5cd5ae9..., record 3c3ab0a9...
  unused           no folder dense_s6row/DenseTNT-CL1330-T1-a01-s6row-r1 (checked again inside receive_once);
                   no s6row folder on 241 (precheck)
  no_inflight      research 11 has no other request for this experiment in flight
  no_gpu           CUDA_VISIBLE_DEVICES empty, one thread, nice 19, one process
  precheck         ssh_log #11236 (read-only, precheck_row_r1_call01.txt): host, interpreter, both source files at
                   their digests with modes 700/600, the three core files at their pins, menu28.so present"""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import receive_row as pc  # noqa: E402

if sys.argv[1:] == ['offline']:
    print(json.dumps(pc.offline()))
elif len(sys.argv) == 3 and sys.argv[1] == 'live':
    facts = dict.fromkeys(('owner_order', 'synthetic_walk', 'source_accepted', 'unused', 'no_inflight', 'no_gpu',
                           'precheck'), True)
    r = pc.receive_once(request_sha256=sys.argv[2], preconditions=facts)
    print(json.dumps({k: r.get(k) for k in ('n', 'host', 'start', 'end', 'rc', 'request_sha256', 'stdout_sha256',
                                            'stderr_sha256', 'accepted', 'bytes', 'binding', 'hold')}))
else:
    raise SystemExit('usage: go_row.py offline | live <request sha256>')
