"""Entry for the pooled candidate-range bands bandx-r1 (research 11, 2026-12-23), for receive_band.py; as go_row.py.
Run from T5 with python -I -B.
  offline <model>               render the real request of one model in RAM; print administrative digests only
  live <model> <request sha>    one call of receive_band.receive_once with the request digest printed by 'offline';
                                prints the administrative result only (numbers, times, digests or the hold field)
models: dt (DenseTNT), ab (AutoBot), wf (Wayformer).  One call per model, never a second (the event folder is the lock).
The preconditions below are facts checked by research 11 before the live calls; their evidence:
  owner_order       DISPATCH_POOLED_BANDS_WOMD_20261223.md (aed372f9...), forwarded by the owner with the words saved in
                    ORDER_OWNER_SUPP02_POOLED_20261223.md (6635fed6...); both pinned in receive_band.py
  synthetic_trials  syn_r1/synthetic_bands_run01.txt (22 cases on invented data, accept and reject for every
                    property of the dispatch: RESULT: PASS) and chain_band_run01.txt (real receiving chain, transport
                    stand-in, all three models: RESULT: PASS)
  unused            no folder dense_bands/<model>-bandx-r1 (checked again inside receive_once); no band folder on 241
                    (precheck)
  no_inflight       research 11 has no other request for this extraction in flight
  no_gpu            CUDA_VISIBLE_DEVICES empty, one thread, nice 19, one process
  precheck          ssh_log #11261 (read-only, precheck_bands_r1_call01.txt): host, interpreter, the pinned code files
                    of the AutoBot deploy and of the DenseTNT code copy at their digests, modes 700/600 of every folder
                    and file the programs read, free memory"""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import receive_band as pc  # noqa: E402

if len(sys.argv) == 3 and sys.argv[1] == 'offline':
    print(json.dumps(pc.offline(sys.argv[2])))
elif len(sys.argv) == 4 and sys.argv[1] == 'live':
    facts = dict.fromkeys(('owner_order', 'synthetic_trials', 'unused', 'no_inflight', 'no_gpu', 'precheck'), True)
    r = pc.receive_once(model=sys.argv[2], request_sha256=sys.argv[3], preconditions=facts)
    print(json.dumps({k: r.get(k) for k in ('n', 'host', 'start', 'end', 'rc', 'request_sha256', 'stdout_sha256',
                                            'stderr_sha256', 'accepted', 'bytes', 'binding', 'hold')}))
else:
    raise SystemExit('usage: go_band.py offline <dt|ab|wf> | live <dt|ab|wf> <request sha256>')
