"""Local acceptance for only the new fixed launch, inventory, custody and write audit."""

import csv
import io
import json
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import worker_ab_29j as worker


STAGED = r"""
import sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import worker_ab_29j as worker
from worker_ab_29j import bind_owner
m=bind_owner().bind_supervisor()
entry=m._entry('AutoBot')
import ab_collect_r2
_,select,_,_=ab_collect_r2.modules()
select.bind_selection(m.meter.ROOT)
assert Path(m.__file__).name == 'supervise_p12_open.py'
assert entry.__name__ == 'autobot'
print('staged C4513, AutoBot and original pure selections imported')
"""


AUDIT = r"""
import os,sys
from pathlib import Path
sys.path.insert(0,sys.argv[1])
from worker_ab_29j import audit_attempt
attempt=Path(sys.argv[2])
sys.addaudithook(audit_attempt(attempt))
attempt.mkdir()
for name in ('START.json','OWNER_RETURN.json'):
    with (attempt/name).open('x') as f:
        f.write('fabricated marker\n')
def refused(fn, code):
    try:
        fn()
    except PermissionError as e:
        assert str(e)==code
        return
    raise AssertionError('audit accepted out-of-scope operation')
refused(lambda: (attempt/'EXTRA.json').open('x'), 'p12-write-outside-attempt')
refused(lambda: (attempt/'START.json').open('w'), 'p12-write-outside-attempt')
refused(lambda: (attempt/'EXTRA').mkdir(), 'p12-mkdir-outside-attempt')
refused(lambda: os.unlink(attempt/'START.json'), 'p12-mutation-outside-attempt')
print('both exclusive markers accepted; four unrelated mutations refused')
"""


def require(label, actual, expected):
    print(f'{label}: observed={actual!r} expected={expected!r}', flush=True)
    if actual != expected:
        raise AssertionError(label)


def refusal(label, action, expected):
    try:
        action()
    except ValueError as error:
        require(label, str(error), expected)
    else:
        raise AssertionError(label)


def launch_interface():
    raw = (HERE / 'launch_ab_29j.sh').read_text(encoding='utf-8')
    require('silent_help_first', raw.splitlines()[1], 'nvidia-smi --help >/dev/null 2>&1 || exit $?')
    expected = (str(worker.SITE.as_posix()) + '/t5/'
                + (HERE / 'worker_ab_29j.py').relative_to(worker.TT).as_posix())
    require('single_fixed_isolated_launch',
            ('-I -B' in raw, raw.count(expected + ' --supervise'),
             "CUDA_VISIBLE_DEVICES=''" in raw, 'ulimit -c 0' in raw), (True, 1, True, True))
    doc = {'purpose': worker.PURPOSE, 'site': '241', 'attempt': 'fabricated',
           **dict.fromkeys(('worker_sha256', 'stage_manifest_sha256', 'grant_sha256', 'f0_view_sha256'), 'a' * 64)}
    raw = json.dumps(doc).encode()
    require('fabricated_release_shape', worker.read_release(raw, worker.sha(raw)) == doc, True)
    refusal('external_release_pin_mismatch', lambda: worker.read_release(raw, 'b' * 64), 'external-release-digest')
    raw = json.dumps(dict(doc, attempt='../fabricated')).encode()
    refusal('attempt_escape_refused', lambda: worker.read_release(raw, worker.sha(raw)), 'release-attempt')


def staged_interface(work):
    stage = work / 't5'
    raw = (HERE / 'AB_29J_STAGE.tsv').read_bytes()
    rows = list(csv.DictReader(io.StringIO(raw.decode('utf-8')), delimiter='\t'))
    require('build_inventory_count', len(rows), 51)
    for row in rows:
        target = stage / row['path']
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(worker.TT / row['path'], target)
    require('all_staged_bytes_checked', len(worker.check_stage(raw, stage)), 51)
    subdir = stage / HERE.relative_to(worker.TT)
    child = subprocess.run((sys.executable, '-IB', '-c', STAGED, str(subdir)), capture_output=True,
                           text=True, check=False)
    require('mirror_child', (child.returncode, child.stdout.strip(), child.stderr),
            (0, 'staged C4513, AutoBot and original pure selections imported', ''))
    changed = next(r for r in rows if r['path'].endswith('/supervise_p12_open.py'))
    row = f"{changed['path']}\t{changed['sha256']}"
    wrong = raw.replace(row.encode(), f"{changed['path']}\t{'0' * 64}".encode(), 1)
    refusal('one_staged_digest_wrong', lambda: worker.check_stage(wrong, stage), 'file-digest')


def custody_surface(work):
    held = worker.DomainResult()
    obj = {key: object() for key in worker.WORLDS}
    held.retain(obj)
    require('in_domain_single_object', held.value is obj, True)
    refusal('second_result_refused', lambda: held.retain(obj), 'custody-result')
    attempt = work / 'synthetic-attempt'
    child = subprocess.run((sys.executable, '-IB', '-c', AUDIT, str(HERE), str(attempt)),
                           capture_output=True, text=True, check=False)
    require('audit_child', (child.returncode, child.stdout.strip(), child.stderr),
            (0, 'both exclusive markers accepted; four unrelated mutations refused', ''))
    require('exact_two_attempt_files', sorted(p.name for p in attempt.iterdir()),
            ['OWNER_RETURN.json', 'START.json'])


def main():
    launch_interface()
    with TemporaryDirectory() as temp:
        work = Path(temp).resolve()
        staged_interface(work)
        custody_surface(work)


if __name__ == '__main__':
    main()
