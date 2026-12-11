"""Verify v4 package provenance and exercise descriptor-table concurrency offline."""
import hashlib
import importlib.util
import json
from pathlib import Path


here = Path(__file__).resolve().parent
bundle = here / 'prepared_gpu_boundary_v4_r2'
previous = here / 'prepared_gpu_boundary_v3'
legacy = here / 'check_gpu_boundary_v3_local.py'
ruling = here.parent.parent / 'cl858_handoff_wayformer_review_4' / 'gate_cl829_v3'


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


manifest = json.loads((bundle / 'manifest.json').read_bytes())
old_manifest = json.loads((previous / 'manifest.json').read_bytes())
assert all(digest((bundle / name).read_bytes()) == value for name, value in manifest.items())
assert set(manifest) == set(old_manifest) - {'audit_gpu_boundary_v3.py'} | {'audit_gpu_boundary_v4_r2.py'}
for name in set(old_manifest) - {'audit.diff', 'audit_gpu_boundary_v3.py'}:
    assert (bundle / name).read_bytes() == (previous / name).read_bytes()
assert (bundle / 'audit_gpu_boundary_v4_r2.py').read_bytes() == (here / 'audit_gpu_boundary_v4_r2.py').read_bytes()

legacy_raw = legacy.read_bytes()
assert digest(legacy_raw) == '847fecf057a8287e938baa34aa4e339cd26b8fee5ea0569c7dd8b5e738dc32e2'
source = legacy_raw.decode()
for before, after in (
    ('prepared_gpu_boundary_v3', 'prepared_gpu_boundary_v4_r2'),
    ("import_module('audit_gpu_boundary_v3')", "import_module('audit_gpu_boundary_v4_r2')"),
    ('GPU_V3_CASE', 'GPU_V4_REGRESSION_CASE'),
    ('GPU_V3_LOCAL', 'GPU_V4_REGRESSION'),
):
    assert source.count(before) == 1
    source = source.replace(before, after)
regression = {'__file__': str(legacy)}
exec(compile(source, str(legacy), 'exec'), regression)
audit = regression['audit']

review_raw = (ruling / 'audit.py').read_bytes()
assert digest(review_raw) == '1dd654c3399b02f4d023db80e7db2dc3f3341dc101ae04af3818d1ff89395e01'
review_source = review_raw.decode()
review_cases = review_source[review_source.index("p='/dev/shm/review-concurrent'"):review_source.index('def check(name,rows):')]
review = {}
exec(compile(review_cases, str(ruling / 'audit.py'), 'exec'), review)
spec = importlib.util.spec_from_file_location('prior_review_auditor', previous / 'audit_gpu_boundary_v3.py')
audit_v3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit_v3)

trace = regression['trace']
normal, interleaved = review['normal'], review['interleaved']
p, mapped, end = review['p'], review['mapped'], review['end']
head = normal[:4]
child = (2, mapped)
tail = [(2, end), (1, end)]
count = 0


def check(label, rows, expected, diagnostic=None, implementation=audit):
    global count
    raw = trace(rows)
    try:
        result = implementation(raw)
        errors = [message for _, message in result['errors']]
    except ValueError as exc:
        errors = [str(exc)]
    observed = 'REFUSE' if errors else 'ACCEPT'
    print('GPU_V4_CONCURRENCY_CASE', json.dumps({
        'case': label, 'expected': expected, 'observed': observed, 'errors': errors, 'trace': raw,
    }, sort_keys=True))
    assert observed == expected, label
    assert diagnostic is None or any(diagnostic in error for error in errors), label
    count += 1


check('review original ordered v3 control', normal, 'ACCEPT', implementation=audit_v3.audit)
check('review original false refusal v3 control', interleaved, 'REFUSE',
      'precedes proved descriptor table inheritance', audit_v3.audit)
check('review exact ordered trace', normal, 'ACCEPT')
check('review exact interleaved trace', interleaved, 'ACCEPT')
clone_enter, clone_resume = interleaved[4], interleaved[6]
clone3_enter = (1, 'clone3({flags=CLONE_FILES, exit_signal=SIGCHLD}, 88 <unfinished ...>')
clone3_resume = (1, '<... clone3 resumed>) = 2')
fork_enter = (1, 'fork( <unfinished ...>')
fork_resume = (1, '<... fork resumed>) = 2')
check('split clone3', head + [clone3_enter, child, clone3_resume] + tail, 'ACCEPT')
check('split fork', head + [fork_enter, child, fork_resume] + tail, 'ACCEPT')
check('wrong return PID', head + [clone_enter, child, (1, '<... clone resumed>) = 3')] + tail,
      'REFUSE', 'returned child has no trace')
check('missing return', head + [clone_enter, child, (2, end)], 'REFUSE', 'remain at EOF')
check('wrong descriptor', head + [clone_enter, (2, mapped.replace('5<', '7<')), clone_resume] + tail,
      'REFUSE', 'unowned IPC')
check('child call before birth entry', head + [child, clone_enter, clone_resume] + tail,
      'REFUSE', 'appears before creation')
new_generation = (1, review['create'].replace('5<', '7<'))
check('same path with wrong generation',
      head + [new_generation, clone_enter, (2, mapped.replace(' (deleted)', '')), clone_resume,
              (1, review['remove'])] + tail, 'REFUSE', 'unowned IPC')
check('copy excludes later parent open', normal[:1] + [fork_enter, fork_resume] + head[1:] + [child] + tail,
      'REFUSE', 'unowned IPC')
check('shared table sees later parent open', normal[:1] + [clone_enter, clone_resume] + head[1:] + [child] + tail,
      'ACCEPT')
check('child closes shared fd before parent resumes',
      head + [clone_enter, (2, 'close(5) = 0'), clone_resume, (1, mapped)] + tail, 'REFUSE', 'unowned IPC')
check('child closes private copy before parent resumes',
      head + [fork_enter, (2, 'close(5) = 0'), fork_resume, (1, mapped)] + tail, 'ACCEPT')

sibling = (1, 'clone(flags=CLONE_FILES|SIGCHLD) = 3')
sibling_exit = (3, end)
closing = (3, 'close(5) = 0')
check('shared sibling close races copied inheritance',
      head + [sibling, fork_enter, closing, child, fork_resume, sibling_exit] + tail,
      'REFUSE', 'ambiguous descriptor inheritance')
check('shared sibling close spans the entire birth',
      head + [sibling, (3, 'close(5 <unfinished ...>'), fork_enter, child, fork_resume,
              (3, '<... close resumed>) = 0'), sibling_exit] + tail,
      'REFUSE', 'ambiguous descriptor inheritance')
check('shared sibling split close spans a single-line birth',
      head + [sibling, (3, 'close(5 <unfinished ...>'), (1, 'fork() = 2'), child,
              (3, '<... close resumed>) = 0'), sibling_exit] + tail,
      'REFUSE', 'ambiguous descriptor inheritance')
check('shared sibling close is after child proves copied birth',
      head + [sibling, fork_enter, child, closing, fork_resume, sibling_exit] + tail, 'ACCEPT')
check('private sibling close has no effect on copied birth',
      head + [(1, 'fork() = 3'), fork_enter, closing, child, fork_resume, sibling_exit] + tail, 'ACCEPT')
print('GPU_V4_LOCAL PASS', count, 'concurrency cases including 2 v3 controls, in addition to inherited regressions')
