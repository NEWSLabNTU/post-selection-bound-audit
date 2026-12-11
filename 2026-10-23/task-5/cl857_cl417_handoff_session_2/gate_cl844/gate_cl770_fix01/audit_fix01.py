"""Independent saved-byte audit and one-variable synthetic F3-failure experiment.

Read only the named delivery, its source bindings and synthetic records. Write
only under this review directory. No server, real label, or delivered edit.
The workflow.execute consumer is exercised unchanged; CLI path admission is
not retested because the review's fixtures live outside the delivery root.
"""
from pathlib import Path
import difflib
import hashlib
import json
import re
import sys

OUT = Path(__file__).resolve().parent
T5 = OUT.parents[2]
ROOT = T5 / 'cl770_cl417_eval_implementation/cl770_amendment01_fix_01'
OLD = ROOT.with_name('cl770_amendment01_impl')

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def read(path):
    return json.loads(path.read_bytes())

def save(path, data):
    with path.open('x', encoding='utf-8') as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2, sort_keys=True)
        handle.write('\n')

def log(label, observed, expected=None):
    print(json.dumps(dict(label=label, observed=observed, expected=expected), ensure_ascii=False, sort_keys=True), flush=True)

def manifest(root):
    failures, count = [], 0
    for line in (root / 'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
        expected, rel = line.split('  ', 1)
        path = (root / rel).resolve()
        assert path.is_relative_to(root), rel
        count += 1
        if sha(path) != expected:
            failures.append(rel)
    log('manifest_' + root.name, dict(entries=count, failures=failures), 'no mismatches')
    assert not failures

def audit_bytes():
    lock = read(ROOT / 'IMPLEMENTATION_LOCK_FIX01.json')
    for name, pairs in [('modules', {('amendment01/' + k):v for k,v in lock['implementation_files'].items()}),
                        ('tests', lock['tests']), ('providers', lock['synthetic_providers'])]:
        bad = [p for p,h in pairs.items() if sha(ROOT / p) != h]
        log(name, dict(count=len(pairs), mismatches=bad))
        assert not bad
    bad = [x['path'] for x in lock['original_sources'] if sha(T5 / x['path']) != x['sha256']]
    log('upstream_sources', dict(count=len(lock['original_sources']), mismatches=bad))
    assert not bad
    aggregate = hashlib.sha256(json.dumps(lock['implementation_files'], sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    assert aggregate == lock['implementation_sha256']
    log('implementation_aggregate', aggregate)
    manifest(ROOT)
    manifest(OLD)
    for number in (1,2,3):
        record = ROOT / f'records/parent_acceptance_{number:02d}'
        result, pre = read(record / 'RESULTS.json'), read(record / 'pre_run.json')
        source_root = record / 'exact_sources' if number < 3 else ROOT
        bad = [p for p,h in pre['files'].items() if sha(source_root / p) != h]
        log('parent_' + str(number), dict(status=result['status'], rc=[r['rc'] for r in result['results']],
             pre_run_matches=sha(record / 'pre_run.json') == result['pre_run_sha256'], source_count=len(pre['files']), source_mismatch=bad))
        assert not bad
        for i, item in enumerate(result['results']):
            for kind in ('stdout','stderr'):
                assert sha(record / f'{i:02d}.{kind}.txt') == item[kind + '_sha256']
        if number < 3:
            diffs={}
            for p in pre['files']:
                if sha(source_root / p) != sha(ROOT / p):
                    diffs[p] = ''.join(difflib.unified_diff((source_root/p).read_text(encoding='utf-8').splitlines(True),
                                    (ROOT/p).read_text(encoding='utf-8').splitlines(True)))
            log('repair_diffs_' + str(number), diffs)
    record = ROOT / 'records/parent_acceptance_03'
    for number in (0,1,2,4):
        rows=[]
        for line in (record / f'{number:02d}.stdout.txt').read_text(encoding='utf-8').splitlines():
            if line.startswith(('CHECK ', 'PASS ')):
                rows.append(json.loads(line.split(' ',1)[1]))
        bad = [row for row in rows if row.get('observed') != row.get('expected')]
        log('raw_checks_' + str(number), dict(count=len(rows), mismatches=bad))
        assert not bad
    docs = ['REPORT_FIX01_r2','DESIGN_FIX01_DELTA_DRAFT_r2','WALK_FIX01_DELTA_DRAFT','EVIDENCE_FIX01_DELTA_DRAFT_r2']
    for name in docs:
        receipt=(ROOT / ('CLAIMS_' + name + '.txt')).read_text(encoding='utf-8')
        assert sha(ROOT / (name + '.md')) in receipt and 'RESULT: PASS' in receipt
    log('final_document_receipts',len(docs))
    scope=read(ROOT/'records/SCOPE_AUDIT.json')
    save(OUT/'commands_to_read.json',scope['commands_detail'])
    log('scope', dict(commands=len(scope['commands_detail']),changes=len(scope['changes_detail']),
                     outside=[x['path'] for x in scope['changes_detail'] if not Path(x['path']).resolve().is_relative_to(ROOT)],
                     markers=[i for i,x in enumerate(scope['commands_detail']) if re.search(r'(?i)\b(ssh|scp|Remove-Item|Start-Process)\b',x['command'])]))
    for item in scope['projections']:
        assert sha(ROOT/item['path']) == item['sha256']

def experiment():
    sys.path.insert(0,str(ROOT))
    sys.path.insert(0,str(ROOT/'tests'))
    import test_fix_workflow as builder
    from amendment01 import workflow as workflow
    from amendment01.private_io import private_streams
    from amendment01.same_arm import Runtime
    runtime=Runtime.from_sources(T5)
    original=builder.make_case
    def changed(*args, **kwargs):
        values=original(*args, **kwargs)
        root=Path(args[1])
        # Alter only the generated second M_X target, before any inventory,
        # preaccess commitment, F3 or score. Keep model and all production code.
        target=root/values['arm_files']['20261008']['M_X']['truth']
        data=read(target)
        for row in data['windows'].values():
            for step in row['gt']:
                step[0]=0.1
        target.write_text(json.dumps(data,sort_keys=True),encoding='utf-8')
        return values
    save(OUT/'experiment_plan.json',dict(script_sha256=sha(Path(__file__)),
        workflow_sha256=sha(ROOT/'amendment01/workflow.py'),provider_sha256=sha(ROOT/'synthetic/provider.py'),
        control='available -> direction_qualified',negative='second M_X legal F3 failure -> repeat_unavailable',
        mutation='second M_X generated gt.x=0.1 before binding; no receipt injection',
        invocation='workflow.execute unchanged; review-root data, not CLI root-admission test'))
    for name, generator in [('control',original),('second_f3_fail',changed)]:
        builder.make_case=generator
        root=OUT/name
        request=builder.fixture(runtime,root,'append','available')
        save(root/'review_request.json',request)
        with private_streams(root/'review_process_streams'):
            answer=workflow.execute(root,request)
        report=read(root/'terminal_report.json')
        pins=read(root/'second_pair_index.json')
        f3s={arm:read(root/pins[arm]['f3']['path'])['status'] for arm in pins}
        observed=dict(public=answer,second_state=report['provenance']['second_state'],f3=f3s,
            second_scored={arm:(root/'second'/arm/'score').exists() for arm in pins},
            Q={q:row['main_statement'] for q,row in report['metrics'].items()})
        log('experiment_' + name,observed,'direction_qualified' if name=='control' else 'repeat_unavailable')
    builder.make_case=original

if __name__ == '__main__':
    log('review_script_sha256',sha(Path(__file__)))
    audit_bytes()
    experiment()
    print('INDEPENDENT_FIX01_AUDIT_COMPLETED',flush=True)
