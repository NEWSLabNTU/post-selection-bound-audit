"""Independent local audit; reads admitted code and synthetic records only.

Expected properties come from dispatch P1-P11 and confirmed M3/M4.
This script records counterexamples instead of changing candidate sources.
All generated inputs are synthetic and written below this script's folder.
"""
import ast
from contextlib import redirect_stdout, redirect_stderr
from copy import deepcopy
from difflib import unified_diff
import hashlib
import importlib.util
from io import StringIO
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
IMPL = T5 / 'cl770_cl417_eval_implementation/cl770_amendment01_impl'
sys.path.insert(0, str(IMPL))
from amendment01 import coordinator, evidence, publication, release, reporting, second_pair
from amendment01.common import digest, load, object_digest, write_once
from amendment01.same_arm import AccessLedger, ArmIdentity
from amendment01.sources import baseline

def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value

def emit(label, observed, expected=None):
    print(json.dumps(dict(label=label, observed=observed, expected=expected), ensure_ascii=False, sort_keys=True))

def check(label, observed, expected):
    assert observed == expected, (label, observed, expected)
    emit(label, observed, expected)

def provenance():
    lock = load(IMPL / 'IMPLEMENTATION_LOCK_r2.json')
    for name, sha in lock['implementation_files'].items():
        assert digest(IMPL / 'amendment01' / name) == sha
    for row in lock['original_sources']:
        assert digest(T5 / row['path']) == row['sha256']
    check('locked_modules', len(lock['implementation_files']), 14)
    check('original_sources', len(lock['original_sources']), 38)
    check('implementation_aggregate', object_digest(lock['implementation_files']), lock['implementation_sha256'])
    manifest_results = []
    for line in (IMPL / 'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
        if not line.strip():
            continue
        sha, name = line.split(maxsplit=1)
        name = name.lstrip('* ')
        path = IMPL / name
        assert path.resolve().is_relative_to(IMPL)
        manifest_results.append(dict(path=name, expected=sha, actual=digest(path)))
    failures = [x for x in manifest_results if x['expected'] != x['actual']]
    emit('sha256_manifest', dict(count=len(manifest_results), failures=failures))
    assert not failures
    pre = load(IMPL / 'records/parent_acceptance_03/pre_run.json')
    for name, sha in pre['files'].items():
        assert digest(IMPL / name) == sha
    check('pre_run_pins', len(pre['files']), 19)
    raw = IMPL / 'records/parent_acceptance_03'
    results = load(raw / 'RESULTS.json')
    for result in results['outcomes']:
        for channel in ('stdout', 'stderr'):
            assert digest(raw / ('%02d.%s.txt' % (result['stage'], channel))) == result[channel + '_sha256']
    for stage, prefix, count in ((0, 'PASS ', 142), (2, 'CHECK ', 484)):
        lines = (raw / ('%02d.stdout.txt' % stage)).read_text(encoding='utf-8').splitlines()
        rows = [json.loads(line[len(prefix):]) for line in lines if line.startswith(prefix)]
        check('raw_assertion_count_' + str(stage), len(rows), count)
        check('raw_assertion_mismatches_' + str(stage), sum(x['observed'] != x['expected'] for x in rows), 0)
        if stage == 2:
            check('M3_cartesian_rows', sum(x['label'].startswith('M3_') and x['label'][3:].isdigit() for x in rows), 375)
    lines = (raw / '01.stdout.txt').read_text(encoding='utf-8').splitlines()
    same = [json.loads(x.split(' ', 1)[1]) for x in lines if x.startswith('P7_NEW_ARM_PASS ')]
    check('same_arm_count', len(same), 2)
    emit('same_arm_raw', same)
    for x in same:
        assert all(v['equal_count'] == 5 and v['max_abs_diff_mm'] == 0 for v in x['statistics'].values())
    for name in ('REPORT_IMPLEMENTATION_r2', 'DESIGN_IMPLEMENTATION_DELTA_DRAFT', 'WALK_IMPLEMENTATION_DRAFT_r2', 'EVIDENCE_IMPLEMENTATION_DRAFT'):
        receipt = (IMPL / ('CLAIMS_' + name + '.txt')).read_text(encoding='utf-8')
        assert receipt.rstrip().endswith('RESULT: PASS')
        assert digest(IMPL / (name + '.md')) in receipt
    emit('four_document_receipts', 'exact-byte PASS')
    patches = []
    for path in sorted((IMPL / 'amendment01').glob('*.py')):
        patches.extend(unified_diff([], path.read_text(encoding='utf-8').splitlines(keepends=True),
                                    fromfile='/dev/null', tofile='b/' + path.relative_to(IMPL).as_posix()))
    check('additive_diff_exact', ''.join(patches), (IMPL / 'IMPLEMENTATION_r2.diff').read_text(encoding='utf-8'))

def scope():
    audit = load(IMPL / 'records/SCOPE_AUDIT.json')
    commands = []
    changes = []
    for source in audit['projections']:
        path = IMPL / source['source']
        assert digest(path) == source['sha256']
        value = load(path)
        items = value.get('items')
        if items is None:
            items = [item for turn in value['turns'] for item in turn['items']]
        commands.extend(item for item in items if item['type'] == 'commandExecution')
        changes.extend(change for item in items if item['type'] == 'fileChange' for change in item['changes'])
    check('scope_command_count', len(commands), 51)
    check('scope_explicit_change_count', len(changes), 47)
    unsafe = [c for c in changes if c['kind'] == 'delete' or not Path(c['path']).resolve().is_relative_to(IMPL)]
    check('scope_explicit_unsafe_changes', len(unsafe), 0)
    filtered = []
    for c in commands:
        filtered.append({key: c.get(key) for key in ('id', 'command', 'exitCode', 'aggregatedOutput')})
    write_once(HERE / 'SCOPE_COMMANDS_REVIEW.json', filtered)
    emit('scope_command_projection_saved', len(filtered))
    # Read all command strings for broad destructive/network markers; ordinary prose matches are kept for review.
    markers = [dict(id=c['id'], command=c['command']) for c in commands
               if re.search(r'\b(ssh|scp|sftp|Remove-Item|unlink|rmdir|curl|Invoke-WebRequest)\b', c['command'], re.I)]
    emit('scope_broad_markers', markers)
    histories = []
    for folder in ('parent_acceptance_01','parent_acceptance_02','parent_acceptance_03'):
        result = load(IMPL / 'records' / folder / 'RESULTS.json')
        errors = [(IMPL / 'records' / folder / ('%02d.stderr.txt' % x['stage'])).read_text(encoding='utf-8')
                  for x in result['outcomes'] if x['rc']]
        histories.append(dict(folder=folder, result=result, errors=errors))
    emit('retained_parent_runs', histories)
    events = [c for c in filtered if 'run_acceptance.py' in (c['command'] or '')]
    emit('acceptance_invocation_records', events)

def counterexamples():
    fixtures = module('audit_cl770_fixtures', IMPL / 'tests/test_release.py')
    work = HERE / 'synthetic'
    work.mkdir()
    fixtures.WORK = work
    root, spec, pins, impl, inputs, _, _ = fixtures.fixture_chain('mixed_state')
    check('valid_chain_control', evidence.verify_pair(root, spec, pins, impl, inputs).state, 'ready')
    mixed = deepcopy(pins)
    del mixed['M_X']['identity']
    mixed['M_Y']['seal']['sha256'] = '0' * 64
    emit('R1_missing_masks_corrupt_other_arm', evidence.verify_pair(root, spec, mixed, impl, inputs).state, 'integrity_stop')

    original_ref = fixtures.file_ref
    def premature(root, relative, value, binary=False):
        if relative.endswith('/score/process.json'):
            value = dict(value, started_at='2000-01-01T00:00:00+00:00') # deliberate synthetic impossible order
        return original_ref(root, relative, value, binary)
    fixtures.file_ref = premature
    late, cs, ps, im, ins, _, _ = fixtures.fixture_chain('score_before_f3')
    fixtures.file_ref = original_ref
    emit('R2_score_started_before_f3_accepted', evidence.verify_pair(late, cs, ps, im, ins).state, 'integrity_stop')

    def failed_f3(root, relative, value, binary=False):
        if relative.endswith('/f3/receipt.json'):
            value = dict(value, status='fail')
        if relative.endswith('/f3/f3.json'):
            value = deepcopy(value)
            value['minimum_usability_gate']['passed'] = False
        return original_ref(root, relative, value, binary)
    fixtures.file_ref = failed_f3
    bad, cs, ps, im, ins, _, _ = fixtures.fixture_chain('scientific_f3_failure')
    fixtures.file_ref = original_ref
    emit('R1_valid_f3_fail_misclassified', evidence.verify_pair(bad, cs, ps, im, ins).state, 'pending')

    # A fully coherent candidate seeded 08 must not be treated as the registered first pair.
    orig_candidates = fixtures.candidates
    fixtures.candidates = lambda: orig_candidates(20261008)
    repeat, _, _, _, _, _, request = fixtures.fixture_chain('seed08_as_first', cli=True)
    fixtures.candidates = orig_candidates
    request_path = repeat / 'request.json'
    sha = write_once(request_path, request)
    emit('R2_seed08_accepted_as_first_pair', release.run_request(request_path, sha), {'status': 'integrity_stop'})

    activation_root, cs, ps, im, ins, interval, _ = fixtures.fixture_chain('real_trigger')
    # This fixture has an actual validated and persisted append decision in this synthetic run.
    band = {q: fixtures.band(1, 2, 1.5) for q in ('J','H','Hdel')}
    new_intervals = original_ref(activation_root, 'positive_intervals.json', band)
    check('activation_trigger_control', publication.evaluate(activation_root, cs, ps, im, ins, new_intervals, write_once), {'append': True})
    decision = load(activation_root / 'trigger_control/decision.json')
    first, second = deepcopy(cs), orig_candidates(20261008)
    # Keep every declared first/second recipe match valid while disconnecting it from the actual trigger's first pair.
    first['M_X']['cut_sha256'] = second['M_X']['cut_sha256'] = 'f' * 64
    plan_path = work / 'different_deletion_plan.json'
    plan_sha = write_once(plan_path, {'first':first, 'second':second})
    cap = second_pair.SecondPairActivation(activation_root,
        dict(path='trigger_control/decision.json', sha256=digest(activation_root / 'trigger_control/decision.json')),
        dict(path='trigger_control/seal.json', sha256=digest(activation_root / 'trigger_control/seal.json')),
        decision['binding_sha256'], plan_path, plan_sha)
    try:
        second_pair.verify_activation(cap, second['M_X'])
        accepted = True
    except ValueError:
        accepted = False
    emit('R3_unrelated_deletion_plan_accepted', accepted, False)

    audit_path = IMPL / 'records/parent_acceptance_03/release_synthetic/0015_coordinator/B3.json'
    audit = coordinator.HistoricalAudit(audit_path, digest(audit_path), (20261006,20261007,20261008))
    registry = AccessLedger(work / 'new_registry')
    candidate = dict(orig_candidates()['M_X'], access_registry=str(registry.root))
    identity = ArmIdentity(**{k:candidate[k] for k in ('arm','seed','native_run_id','checkpoint_sha256')})
    called, stream = [], StringIO()
    def gate_callback():
        called.append('called_without_identity_receipt')
        print('synthetic_scientific_value=12.34')
        return {'synthetic_result': 'pass'}
    with redirect_stdout(stream), redirect_stderr(stream):
        coordinator.run_f3_after_audit(identity, registry, 'a'*64, audit, candidate, gate_callback, work / 'f3_no_identity.json')
    emit('R2_F3_without_identity_evidence', called, [])
    emit('R2_F3_callback_stream_not_captured', stream.getvalue(), '')

    authority, roster, identities, systems = fixtures.fixture_values()
    d5, reports = baseline(T5)
    output = reporting.report(systems, authority, roster, identities, d5, reports,
        known_city_days=set(roster), exclusion_hits={'tight':set(),'wide':set()},
        official_systems=systems[:3], appended=True, second_state='available')
    write_once(work / 'report.json', output)
    row = output['metrics']['J']
    expected_diff = row['supports']['first_common']['bands']['e']['point'] - row['supports']['second_common']['bands']['e']['point']
    emit('R4_difference_point_not_reported', dict(required_difference_mm=expected_diff,
         report_keys=list(row), support_keys=list(row['supports'])), 'explicit first-minus-second point on common support')
    emit('R4_known_city_has_no_coverage', list(row['sensitivity']['values']['known_city']['e']), 'window/recording/day counts')
    consumers = []
    for path in (IMPL / 'amendment01').glob('*.py'):
        tree = ast.parse(path.read_text(encoding='utf-8'))
        for n in ast.walk(tree):
            if isinstance(n, ast.Call) and ((isinstance(n.func, ast.Attribute) and n.func.attr == 'report') or
                                           (isinstance(n.func, ast.Name) and n.func.id == 'report')):
                consumers.append(dict(file=path.name,line=n.lineno))
    emit('R5_report_production_callers', consumers, 'a verified terminal entry joining persisted gate/trigger/second receipts')
    # Independent positive: unequal recording sizes and Y sign, plus an effective vehicle appearing in both blocks.
    from amendment01.statistics import vehicle_jackknife
    tables = ({'x1':1.,'x2':5.},{'y1':2.,'y2':8.},{})
    ids = {'x1':dict(vehicle='A',date='1'),'x2':dict(vehicle='B',date='2'),
           'y1':dict(vehicle='A',date='3'),'y2':dict(vehicle='C',date='4')}
    roster2 = dict(x1='X',x2='X',y1='Y',y2='Y')
    jk = vehicle_jackknife(tables,roster2,ids)
    # Omit A -> 6.5; B -> 3; C -> 2.5. Mean 4; variance (2/3)*(6.25+1+2.25)=19/3.
    check('independent_jackknife_points', [x['point'] for x in jk['omissions']], [6.5,3.,2.5])
    check('independent_jackknife_variance', abs(jk['se_mm']**2-19/3) < 1e-12, True)

def main():
    emit('audit_script_sha256', digest(__file__))
    provenance()
    scope()
    counterexamples()
    print('INDEPENDENT_AUDIT_COMPLETED')

if __name__ == '__main__':
    main()
