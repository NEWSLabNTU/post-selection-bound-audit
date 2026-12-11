"""CL v0.83: four-gate SNAPSHOT rehearsal under v4.1 -- 快照演练 / 夹具测试 only; the live values are left to the server
preflight.  The real v4.1 run_train_batch (unchanged v4 body) is executed for batch 2 with the v4.1 C-2 config:
batch_cfg / future_obligations of v4.1, the stage-0 d_parent / shared_budget, the ledger_status wrapper of run_entry
(RPC inflight + configured external); shared_budget.require is wrapped to capture the gates and stop before
reserve (no client exists).  Inputs exactly as CL81 test_c2_local.snapshot_status: autobot_h5 stage + reservations
of the 09:07:41 snapshot (poll_020), the two other stages and free at the dev-v1 batch start (stale; fixture only).
A = the driver (future = batches 3, 4, 5, 1); B = future including next.  Compared with the CL81 readings."""
import copy
import hashlib
import importlib.util
import json
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
D41 = HERE.parent
T5 = D41.parent
V4 = T5 / 'cl75_driver_v4'
sys.path[:0] = [str(T5 / r'cl61_h5_contract\stage0\code')]
import d_parent as D  # noqa: E402
import shared_budget  # noqa: E402

spec = importlib.util.spec_from_file_location('serial_driver_v41', str(D41 / 'serial_driver.py'))
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)
CFG_PATH = D41 / 'config/SERIAL_CONFIG_C2_v4_1_DRAFT.json'
CFG = json.loads(CFG_PATH.read_bytes())
POLL20 = (V4 / r'stage_c\evidence\polls\poll_020.json')
DEV_RX = (V4 / r'stage_c\evidence\receipt_reads\dev-v1_BATCH_RECEIPT.json', '49df3b1b7524ad418624112f489a2c769bd02fa62bb2ff74f6f355339ff48eb6')
CL81 = (T5 / r'cl81_c2_resume\evidence\test_c2_local.out.json', '169f73f68ae260b7d4b44a54235b6191e3cb721f7a10111555d8598f98ca196a')


class Captured(Exception):
    pass


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def snapshot_status():
    led = json.loads(POLL20.read_bytes())['result']['ledger']
    rx = json.loads(DEV_RX[0].read_bytes())
    st0 = rx['steps'][0]['result']['stages']
    rows = copy.deepcopy(led['run_tokens']) + copy.deepcopy(led['non_terminal'])
    rows.append({'token': CFG['acceptance'][0]['token'], 'state': 'CLOSED_RESIDUAL', 'stage': 'autobot_h5',
                 'reserved_bytes': 29266132992, 'actual_written_bytes': 23024943104,
                 'task_id': 'cl63-train-s02-batch-0008-autobot-full', 'output_root': CFG['acceptance'][0]['output_root'], 'component': 'c'})
    a = led['autobot_h5']
    return {'inflight_unwritten_bytes': led['inflight_unwritten_bytes'], 'reserve_free_bytes': shared_budget.FLOOR,
            'stages': {'autobot_h5': {'cap_bytes': a['cap_bytes'], 'committed_bytes': a['committed_bytes'],
                                      'fixed_overhead_bytes': a['fixed_overhead_bytes'], 'reserved_bytes': a['reserved_bytes']},
                       'scenes': {'cap_bytes': st0['scenes']['cap'], 'committed_bytes': st0['scenes']['committed'],
                                  'fixed_overhead_bytes': st0['scenes']['fixed'], 'reserved_bytes': 0},
                       'wayformer_h5': {'cap_bytes': st0['wayformer_h5']['cap'], 'committed_bytes': st0['wayformer_h5']['committed'],
                                        'fixed_overhead_bytes': st0['wayformer_h5']['fixed'], 'reserved_bytes': 0}},
            'reservations': rows}, rx['steps'][0]['result']['free']


def gates_for(bcfg, status, free):
    captured = {}
    original = shared_budget.require

    def capture(result):
        captured['gates'] = result
        raise Captured()
    shared_budget.require = capture
    tmp = Path(tempfile.mkdtemp(prefix='cl83_gates_'))
    try:
        S.run_train_batch(dict(bcfg, output_root=str(tmp / 'not-created')), None, lambda: copy.deepcopy(status), lambda: free,
                          None, None, None, None, D)
    except Captured:
        pass
    finally:
        shared_budget.require = original
        tmp.rmdir()
    return captured['gates']


def main():
    assert sha(POLL20) and sha(DEV_RX[0]) == DEV_RX[1] and sha(CL81[0]) == CL81[1]
    seq = CFG['sequence']
    idx = S.ORDER.index(CFG['execution_list'][0])
    fut = S.future_obligations(seq, idx, D)
    bcfg = S.batch_cfg(CFG, seq[idx], fut['total'])
    status, free = snapshot_status()
    status['inflight_unwritten_bytes'] += CFG['external_inflight_bytes']  # run_entry.ledger_status (configured external)
    nxt = D.batch_reservation(bcfg['reservation_targets'])
    a = gates_for(bcfg, status, free)
    b = gates_for(dict(bcfg, future_by_stage={'autobot_h5': fut['total'] + nxt}), status, free)
    old = json.loads(CL81[0].read_bytes())['C_decide_c2_draft']['snapshot_rehearsal']

    def readings(g):
        st = g['stages']['autobot_h5']
        base = st['committed'] + st['reserved'] + st['fixed']
        return {'realtime_free_minus_inflight_minus_next': g['projected_realtime_free'],
                'completion_free_minus_inflight_minus_future': g['projected_completion_free'],
                'stage_committed_reserved_fixed_plus_future': base + st['future'],
                'stage_committed_reserved_fixed_plus_next': base + st['next'], 'floor': shared_budget.FLOOR, 'cap': st['cap']}
    ra, rb = readings(a), readings(b)
    out = {'label': '快照演练 / 夹具测试 (not the live state)', 'config_sha256': sha(CFG_PATH), 'driver_sha256': sha(D41 / 'serial_driver.py'),
           'future_items': [i['batch_id'] for i in fut['items']], 'future_total': fut['total'], 'next_R2': nxt,
           'inflight_used': status['inflight_unwritten_bytes'], 'free_fixture': free,
           'A_driver': {'passed': a['passed'], 'readings': ra}, 'B_including_next': {'passed': b['passed'], 'readings': rb},
           'equal_to_cl81_readings': {'A': ra == old['readings_A'], 'B': rb == old['readings_B']},
           'cl81_evidence': {'path': str(CL81[0]), 'sha256': CL81[1]}}
    out['ok'] = (a['passed'] and b['passed'] and out['equal_to_cl81_readings']['A'] and out['equal_to_cl81_readings']['B']
                 and out['future_items'] == CFG['execution_list'][1:])
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 0 if out['ok'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
