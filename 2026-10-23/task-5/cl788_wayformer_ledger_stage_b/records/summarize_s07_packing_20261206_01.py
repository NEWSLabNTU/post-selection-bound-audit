"""Summarize existing DIFFERENCES and four stored-action readbacks, label-free.

Acceptance plan: identity hashes precede row counting; independent set counts
must agree with the saved stream counts; four narrow readbacks must match their
original rows; first-maximum/probability reachability must hold. Bad identities,
changed action keys or a conflicting stored metric must refuse the summary.
No model, GPU, label or full-comparison execution is present.
"""
from pathlib import Path
from collections import Counter
import hashlib
import json
import math

HERE = Path(__file__).resolve().parent
def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
base = json.loads((HERE/'S07_PACKING_INVESTIGATION_20261206_01_EXTRACT.json').read_text(encoding='utf-8'))
raw = HERE/'S07_FOUR_FLIPS_READBACK_20261206_02_RAW.txt'
prefix = 'CL788_S07_INVESTIGATION '
records = [json.loads(s[len(prefix):]) for s in raw.read_text(encoding='utf-8-sig').splitlines() if s.startswith(prefix)]
kind = {}
for record in records: kind.setdefault(record['kind'],[]).append(record['value'])
if len(kind.get('finished',[])) != 1 or len(kind.get('flipped_action_existing_outputs',[])) != 4:
    raise ValueError('narrow readback incomplete')
identities, = kind['identities_verified_before_rows']
if identities != base['identities_verified_before_rows'][0]:
    raise ValueError('observation input identities differ')
counts, = base['counts']
crossings = base['coordinate_over_0_1_mm_action']
flips = kind['flipped_action_existing_outputs']
def key(r): return (r['window_id'],json.dumps(r['action'],sort_keys=True))
cross_keys = {key(r) for r in crossings}
flip_keys = {key(r['difference']) for r in flips}
assert len(cross_keys) == counts['coordinate_over_0_1_mm_actions'] == len(crossings)
assert len({r['window_id'] for r in crossings}) == counts['coordinate_over_0_1_mm_windows']
assert len(cross_keys & flip_keys) == counts['flip_and_coordinate_over_actions']
assert len({r['window_id'] for r in crossings} & {r['difference']['window_id'] for r in flips}) == counts['common_windows_even_if_different_action']
original_flips = {key(r):r for r in base['top1_flip_action']}
for item in flips:
    r = item['difference']
    for field,value in original_flips[key(r)].items():
        assert r[field] == value, field
    fp,cp = (item['probabilities'][role] for role in ('formal','certificate'))
    fi,ci = r['formal_top1'],r['certificate_top1']
    assert fp.index(max(fp)) == fi and cp.index(max(cp)) == ci
    assert r['formal_margin'] <= 2*r['max_probability_difference']
    ft,ct = (item['trajectories_first_30_m'][role] for role in ('formal','certificate'))
    e_math = 1000*math.fsum(math.hypot(x[0]-y[0],x[1]-y[1]) for x,y in zip(ft[fi],ct[ci]))/30
    per_mode = [math.fsum(1000*math.hypot(x[0]-y[0],x[1]-y[1]) for x,y in zip(f,c))/30 for f,c in zip(ft,ct)]
    assert math.isclose(e_math,r['e_mm'],rel_tol=1e-12,abs_tol=1e-9)
    assert math.isclose(max(per_mode),r['e6_mm'],rel_tol=1e-12,abs_tol=1e-9)
    item['independent_scalar_check'] = dict(e_mm=e_math,e6_mm=max(per_mode))
    item['over_coordinate_investigation_line'] = key(r) in cross_keys

counts['over_line_share_of_actions'] = len(crossings)/counts['actions']
by_window = Counter(r['window_id'] for r in crossings)
summary = dict(schema='cl788-packing-investigation-v1', status='complete', seed=20261007,
    completed_at=kind['finished'][0]['at'],
    packing_sha256=identities['packing']['sha256'], formal_sha256=identities['formal']['sha256'],
    certificate_sha256=identities['certificate']['sha256'], differences_sha256=identities['differences']['sha256'],
    input_identities=identities, counts=counts, crossing_windows=dict(sorted(by_window.items())),
    coordinate_over_line_actions=crossings, top1_flips=flips,
    recommendation='include', reviewer_status='pending_coordinator_review', owner_status='pending_owner_disposition',
    cause_resolved=False,
    supported_explanation='All four stored Top-1 changes follow tiny top-mode probability margins, including one exact comparison-side tie resolved by the registered first maximum. Same-index six-mode movement is small, while switching between the distinct modes accounts for the larger selected-trajectory e(a).',
    unresolved_cause='The existing outputs do not identify the floating-point operation/kernel responsible for the probability or coordinate changes. The 18 coordinate-line actions were not rerun or traced internally.',
    interpretation_limit='Retain every action and its existing e(a), e6(a). Inclusion is not a finding that downstream scientific readings are invariant. Registered error bounds and paired reading comparison remain applicable.',
    original_reader_error='SSH #2157 rc=1 after completed hashes/counts: local reader incorrectly required two stored trajectory channels; actual predictions have five. Narrow corrected SSH #2158 rc=0 read only the four flipped actions. No original evidence changed.',
    original_files_changed=False, labels_read=False, predictions_regenerated=False, full_comparison_rerun=False,
    evidence=[dict(path=str(p.relative_to(HERE.parent.parent)).replace('\\','/'),sha256=sha(p)) for p in (
        HERE/'S07_PACKING_INVESTIGATION_20261206_01_RAW.txt',raw)],
    pending_execution='Do not generate access_check or start 08 certificate before owner disposition; keep existing stopped records and 08 formal.')
out = HERE/'S07_PACKING_INVESTIGATION_20261206_01.json'
with out.open('x',encoding='utf-8') as f:
    json.dump(summary,f,indent=2,sort_keys=True,allow_nan=False);f.write('\n')
with (HERE/'S07_PACKING_CROSSINGS_20261206_01.jsonl').open('x',encoding='utf-8') as f:
    for row in crossings:f.write(json.dumps(row,sort_keys=True)+'\n')
print(json.dumps(dict(counts=counts,crossing_windows=summary['crossing_windows'],
    packing=identities['packing'],flips=[dict(difference=x['difference'],mode_separation=x['mode_separation']) for x in flips]),indent=2))
