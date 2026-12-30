"""New byte-decoder acceptance through the public fixed-size 29L request."""

import csv
import hashlib
import io
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[4]
for path in (
    'cl1329_keyan11/aux_29l',
    'cl1329_keyan11/aux_28i', 'cl1329_keyan11/aux_28i_key',
    'cl1329_keyan11/aux_nd_28j', 'cl1329_keyan11/aux_nd_28k',
    'cl1329_keyan11/aux_nd_28k_pass',
    'cl_mainline_coord_resume_20261226/takeover/aux_ratio_29b',
    'cl_mainline_coord_resume_20261226/takeover/aux_29l_ratio',
):
    sys.path.insert(0, str(T5 / path))
sys.path.extend((str(HERE.parent), str(HERE.parent / 'remaining')))

import numpy as np
import ab_bytes_29l as ab


N = 5858
KEYS = tuple(f'fabricated-byte-check-{i}' for i in range(N))
SEEDS = ab.entry29l.SEEDS
PASSED = (True, False, True)
ARM_MEMBERS = [seed + 'ab-arm' for seed in SEEDS]
Q_MEMBERS = [seed + 'ab-q' for seed in SEEDS]
META_MEMBERS = [seed + 'ab-meta' for seed in SEEDS]


def check(label, actual, expected):
    print(f'{label}: observed={actual!r} expected={expected!r}', flush=True)
    if actual != expected:
        raise AssertionError(label)


def digest(buf):
    return hashlib.sha256(buf).hexdigest()


def csv_bytes(fields, rows):
    buf = io.StringIO(newline='')
    writer = csv.DictWriter(buf, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue().encode('utf-8-sig')


def headers():
    draws = np.array((np.arange(N), np.arange(N)[::-1]), dtype=np.int64)
    draws.setflags(write=False)
    return ab.entry29l.Header('new-bytes-synthetic', 'AutoBot', 'new-bytes-version',
                              'outside-order', 'outside-draws', SEEDS, PASSED,
                              ('outside-1', 'outside-2'), draws, KEYS)


def fixture(native, own_roster):
    arm = []
    q = []
    for i in range(N - 1, -1, -1):
        key = KEYS[i]
        outside = i % 4
        arm.append(dict(
            scenario_id=key, fold=ab.one.K.fold_of(key), replaceable=int(outside != 0),
            C_eval_minus_S0_mm=1, S_F0_increment_mm=int(outside != 0), N6_F0_increment_mm=0,
            S_F0_total_mm=1 + int(outside != 0), N6_F0_total_mm=1, CG_F0_total_mm=1,
            S_F0_action_row=15 if outside else -1, S0_ADE_mm='unused',
        ))
        r = dict(window_id=key, L_w=outside, S0_top1='unused', S0_pw='unused', S0_min='unused')
        if own_roster:
            r['n_occ'] = 14 if outside else 8
        if native:
            r['H_top1'] = 2 if outside else 0
        q.append(r)
    arm_bytes, q_bytes = csv_bytes(tuple(arm[0]), arm), csv_bytes(tuple(q[0]), q)
    raw = {}
    for seed, passed in zip(SEEDS, PASSED):
        raw[seed + 'ab-meta'] = json.dumps(dict(
            seed=int(seed), n=N, gate={'pass': passed, 'unused': 'other field'},
            unused='other field',
        )).encode('utf-8')
        raw[seed + 'ab-arm'] = arm_bytes
        raw[seed + 'ab-q'] = q_bytes
    return raw


def run(label, *, native=False, have_roster=True, fail=None):
    raw = fixture(native, have_roster)
    declared = (ab.ROSTER if have_roster else ab.ROSTER - {'n_occ'}) | (
        {'H_top1'} if native else set())
    if fail == 'ab-meta-gate':
        raw[META_MEMBERS[0]] = json.dumps(
            dict(seed=int(SEEDS[0]), n=N, gate={'pass': False})).encode('utf-8')
    pins = {name: digest(buf) for name, buf in raw.items()}
    if fail == 'ab-member-digest':
        raw[ARM_MEMBERS[0]] += b'wrong frozen bytes'
    code = {name: (T5 / path).read_bytes()
            for name, (path, _) in ab.request_ab29l.required(native=native).items()}
    events, results = [], []

    def take(name):
        events.append(name)
        return raw[name]

    def confirm(*args):
        events.append('confirm')
        return True

    def keep(result):
        events.append('keep')
        results.append(result)

    try:
        ab.dispatch(headers(), headers(), ab.request_ab29l.FIELDS, take, confirm, keep,
                    arm_columns=ab.ARM_COLUMNS, window_columns=declared, data_pins=pins,
                    code_members=code)
    except ValueError as exc:
        if fail is None:
            raise
        check(label + '_refusal', str(exc), fail)
        want = META_MEMBERS[:1] if fail == 'ab-meta-gate' else META_MEMBERS + ARM_MEMBERS[:1]
        check(label + '_no_result_and_stop', (events, len(results)), (['confirm', *want], 0))
        return
    check(label + '_return', (fail, len(results)), (None, 1))
    expected = META_MEMBERS + [
        seed + role for seed in SEEDS for role in ('ab-arm', 'ab-q')
    ] if have_roster else META_MEMBERS
    check(label + '_exactly_once_roles', events, ['confirm', *expected, 'keep'])
    result = results[0]
    check(label + '_A26_original_evidence_required', result['A26'],
          {'missing': 'original-H-or-bound-same-set'})
    check(label + '_other_availability',
          tuple('missing' not in result[k] for k in ('A25', 'A27', ab.entry29l.TAG)),
          (have_roster, have_roster, native))


if __name__ == '__main__':
    run('native_existing', native=True)
    run('H_unavailable')
    run('physical_roster_unavailable', have_roster=False)
    run('wrong_same_role_bytes', fail='ab-member-digest')
    run('wrong_original_gate', fail='ab-meta-gate')
