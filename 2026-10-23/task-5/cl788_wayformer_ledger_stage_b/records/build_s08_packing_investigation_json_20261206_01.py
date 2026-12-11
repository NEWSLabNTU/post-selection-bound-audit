"""Format the saved 142 output of the seed 20261008 Part A reader into the machine investigation (schema
cl788-packing-investigation-v1, the 07 layout) and a crossings JSONL. Recomputes nothing from 142 data except
an independent pure-Python e(a)/e6(a) check of the four flipped actions from the saved trajectories (as 07 did).

Refuses unless the raw output has exactly one event of each required kind, the reader finished with exit 0,
A6 holds, there is no integrity failure or metric mismatch, and the counts agree with the listed rows.
Writes (mode "x"): records/S08_PACKING_INVESTIGATION_20261206_01.json, records/S08_PACKING_CROSSINGS_20261206_01.jsonl.
"""
from pathlib import Path
import hashlib
import json
import math

HERE = Path(__file__).resolve().parent
RAW = HERE / 'S08_PACKING_INVESTIGATION_20261206_01_RAW.txt'
OUT = HERE / 'S08_PACKING_INVESTIGATION_20261206_01.json'
CROSSINGS = HERE / 'S08_PACKING_CROSSINGS_20261206_01.jsonl'
PREFIX = 'CL788_S08_INVESTIGATION '
SINGLE = ('started', 'A1_identities_verified_before_rows', 'A3_stream_started', 'A3_counts',
          'A2_scope_headers_window_lists', 'A4_maximum_rows', 'A5_summary', 'A6_nothing_changed', 'finished')
REL = 'cl788_wayformer_ledger_stage_b/'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def scalar_check(formal, certificate, fi, ci):
    """Pure-Python e(a) and e6(a) over the first 30 frames, xy, in mm."""
    def mean_distance(a, b):
        return sum(1000 * math.hypot(p[0] - q[0], p[1] - q[1]) for p, q in zip(a, b)) / len(a)
    e = mean_distance(formal[fi], certificate[ci])
    e6 = max(mean_distance(formal[m], certificate[m]) for m in range(len(formal)))
    return dict(e_mm=e, e6_mm=e6)


def main():
    raw_bytes = RAW.read_bytes()
    events = [json.loads(line[len(PREFIX):]) for line in raw_bytes.decode('utf-8').splitlines() if line.startswith(PREFIX)]
    by = {}
    for e in events:
        by.setdefault(e['kind'], []).append(e['value'])
    for kind in SINGLE:
        if len(by.get(kind, [])) != 1:
            raise SystemExit('missing or repeated event: ' + kind)
    one = {k: by[k][0] for k in SINGLE}
    fin, a6, a5s, counts = one['finished'], one['A6_nothing_changed'], one['A5_summary'], one['A3_counts']
    if fin['exit_code'] != 0 or fin['stopped'] is not None or a6['holds'] is not True:
        raise SystemExit('reader did not finish with every property holding')
    if a5s['integrity_failures'] or a5s['metric_mismatches']:
        raise SystemExit('integrity failure or metric mismatch present')
    above = by.get('A4_above_line_action', [])
    flips = by.get('A5_flipped_action', [])
    if len(above) != counts['coordinate_over_0_1_mm_actions'] or len(flips) != counts['top1_flip_actions']:
        raise SystemExit('listed rows disagree with the counts')
    a1 = one['A1_identities_verified_before_rows']
    identities = a1['identities']
    receipt = a1['receipt']
    if '[ssh_log] #2195 host=10.2.15.142 rc=0' not in raw_bytes.decode('utf-8'):
        raise SystemExit('ssh log line #2195 rc=0 not found in the raw output')

    over_line = [r['difference'] for r in above]
    top1 = []
    for f in flips:
        d = f['difference']
        traj = f['trajectories_first_30_m']
        check = scalar_check(traj['formal'], traj['certificate'], d['formal_top1'], d['certificate_top1'])
        top1.append(dict(difference=d, recomputed=f['recomputed'], metric_mismatches=f['metric_mismatches'],
                         stored_checks=f['stored_checks'], registered_reachability=f['registered_reachability'],
                         independent_scalar_check=check, mode_separation=f['mode_separation'],
                         over_coordinate_investigation_line=f['over_coordinate_investigation_line'],
                         window_has_over_line_action=f['window_has_over_line_action'],
                         probabilities=f['probabilities'], same_index_mode_mean_mm=f['same_index_mode_mean_mm'],
                         shard_refs=f['shard_refs'], trajectories_first_30_m=traj))
    doc = dict(
        schema='cl788-packing-investigation-v1',
        status='complete',
        seed=20261008,
        packing_sha256=identities['packing']['sha256'],
        formal_sha256=identities['formal']['sha256'],
        certificate_sha256=identities['certificate']['sha256'],
        differences_sha256=identities['differences']['sha256'],
        receipt=receipt,
        completed_at=fin['at'],
        input_identities=identities,
        scope_and_headers=one['A2_scope_headers_window_lists'],
        counts={k: v for k, v in counts.items() if k != 'crossing_windows'},
        crossing_windows=counts['crossing_windows'],
        coordinate_over_line_actions=over_line,
        top1_flips=top1,
        property_results=dict(
            A1='holds: four digests and the receipt fields bound before any row; bundle packing.py/packing_gate.py equal the PC copies',
            A2='holds: COMPLETE and INDEX scope 2915/2563170 in both; window lists equal on the compare_ledgers identity fields; HEADER identity fields equal; roles formal/certificate',
            A3='holds: every row read once; rows, flips and maximum equal the receipt',
            A4='holds: each above-line, maximum and flipped action has the same zero-based position and input digest in both INDEX files',
            A5='holds: four flips reachable; stored Top-1 is the first maximum in both ledgers; recomputed metrics exactly equal DIFFERENCES',
            A6='holds: CUDA_VISIBLE_DEVICES empty; no entry of the read folders changed; RECEIPT and DIFFERENCES digests unchanged'),
        read_folders_unchanged=a6,
        cause_resolved=False,
        supported_explanation=(
            'All four stored Top-1 changes follow tiny top-mode probability margins (formal margins 7.45e-08 to 2.68e-07, '
            'each at most twice the largest six-probability change), including one exact certificate-side tie resolved by '
            'the registered first maximum. Same-index six-mode movement stays below 0.002 mm, while switching between two '
            'distinct modes accounts for the selected-trajectory e(a) of 118.6 to 377.8 mm; the within-ledger separation of '
            'the two competing modes matches e(a). The seven coordinate-line actions keep the same Top-1 in both ledgers, '
            'with e(a) below 0.0012 mm and e6(a) below 0.039 mm.'),
        unresolved_cause=('The existing outputs do not identify the floating-point operation or kernel responsible for '
                          'the probability or coordinate changes. The seven coordinate-line actions were not rerun or '
                          'traced internally.'),
        recommendation='include',
        recommendation_reason=(
            'The coordinate maximum 0.14423 mm is above the 0.1 mm investigation line and below the 1 mm hold line; the '
            'identity, scope, first-maximum and reachability checks hold; the stream equals its receipt; the four flips are '
            'explained by near-tied probabilities selecting distinct existing modes. Retain every action and its original '
            'e(a) and e6(a) in all registered bounds and paired readings.'),
        alternative=('Owner exclusion of this paired comparison. All evidence is kept, and the excluded status must be '
                     'carried forward explicitly rather than treated as settled/include.'),
        interpretation_limit=('Retain every action and its existing e(a), e6(a). Inclusion is not a finding that downstream '
                              'scientific readings are invariant. Registered error bounds and paired reading comparison '
                              'remain applicable.'),
        owner_status='pending_owner_disposition',
        reviewer_status='pending_coordinator_review',
        pending_execution=('Do not generate access_check or DELIVERY for 08 before the reviewer record and the owner '
                           'disposition; keep the stopped 08 records and the 08 formal ledger unchanged.'),
        labels_read=False,
        original_files_changed=False,
        full_comparison_rerun=False,
        predictions_regenerated=False,
        loaded_prediction_rows=a5s['loaded_prediction_rows'],
        original_reader_error=None,
        reader=dict(started=one['started'], finished=fin),
        evidence=[dict(path=REL + 'records/S08_PACKING_INVESTIGATION_20261206_01_RAW.txt', sha256=hashlib.sha256(raw_bytes).hexdigest()),
                  dict(path=REL + 'records/investigate_s08_packing_20261206_01_142.sh', sha256=sha(HERE / 'investigate_s08_packing_20261206_01_142.sh')),
                  dict(path=REL + 'records/s08_packing_reader_20261206_01.py', sha256=sha(HERE / 's08_packing_reader_20261206_01.py')),
                  dict(path=REL + 'ACCEPTANCE_PLAN_S08_PACKING_INVESTIGATION_PART_A_r1.md', sha256=sha(HERE.parent / 'ACCEPTANCE_PLAN_S08_PACKING_INVESTIGATION_PART_A_r1.md')),
                  dict(path=REL + 'records/S08_READER_STANDIN_R4_LOCAL_OUTPUT.txt', sha256=sha(HERE / 'S08_READER_STANDIN_R4_LOCAL_OUTPUT.txt'))],
    )
    data = (json.dumps(doc, indent=2, sort_keys=True, allow_nan=False) + '\n').encode('utf-8')
    with OUT.open('xb') as handle:
        handle.write(data)
    lines = b''.join((json.dumps(r, sort_keys=True, allow_nan=False) + '\n').encode('utf-8') for r in over_line)
    with CROSSINGS.open('xb') as handle:
        handle.write(lines)
    print('WROTE', OUT.name, hashlib.sha256(data).hexdigest(), len(data))
    print('WROTE', CROSSINGS.name, hashlib.sha256(lines).hexdigest(), len(lines))
    for t in top1:
        d, c = t['difference'], t['independent_scalar_check']
        print('SCALAR_CHECK line', d['differences_line'], 'e', d['e_mm'], c['e_mm'], 'e6', d['e6_mm'], c['e6_mm'],
              'rel_e', abs(c['e_mm'] - d['e_mm']) / d['e_mm'], 'abs_e6', abs(c['e6_mm'] - d['e6_mm']))


if __name__ == '__main__':
    main()
