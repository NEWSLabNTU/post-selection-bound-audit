"""Bind the CL722 trial-only scheduler API revision and its SSH requests."""

import base64
import difflib
import hashlib
import json
from pathlib import Path

import prepare_phase_b_requests_20261129 as base


RECORDS = base.HERE / 'records' / 'phase_b_20261129'
REASON = 'TRIAL_PHASE_B_R5_REASON_20261129.md'
ADDENDUM = 'TRIAL_PHASE_B_RELEASE_ADDENDUM_R5_20261129.md'
DIFF = 'trial_phase_b_r4_to_r5_20261129.diff'
CHECK = 'check_phase_b_lambda_lr_r5.py'
FILES = {'trial_train.py': '375904e5cd90e39ca5aa725c9bf3ea863fdb859c05a155254f50eb6ff6e2526b',
         'trial_run_r4.py': base.DRIVER_SHA, 'trial_segment_r4.sh': base.LAUNCHER_SHA}


def replace_once(source, before, after):
    if source.count(before) != 1:
        raise ValueError(f'Expected one original occurrence of {before!r}')
    return source.replace(before, after)


def write_local(name, content):
    raw = content.encode('utf-8')
    with (base.HERE / name).open('xb') as stream:
        stream.write(raw)
    return raw


def training(source):
    source = replace_once(source, 'import time\n', 'import time\nfrom inspect import signature\nfrom unittest.mock import patch\n')
    prefix = '''@contextlib.contextmanager
def accept_legacy_scheduler_verbosity():
    scheduler = torch.optim.lr_scheduler.LambdaLR
    original = scheduler.__init__
    if 'verbose' in signature(original).parameters:
        yield
        return

    omitted = object()

    def initialize(instance, *args, verbose=omitted, **kwargs):
        if verbose is not omitted and verbose is not True:
            raise TypeError('Unexpected LambdaLR verbose value in the CL722 compatibility adapter')
        return original(instance, *args, **kwargs)

    with patch.object(scheduler, '__init__', initialize):
        yield


'''
    source = replace_once(source, 'class TimedDataLoader', prefix + 'class TimedDataLoader')
    return replace_once(source, '        trainer.fit(model, train_dataloaders=loader)',
                        '        with accept_legacy_scheduler_verbosity():\n            trainer.fit(model, train_dataloaders=loader)')


def driver(source):
    changes = [
        ("TRAIN_SEGMENTS = ('R1', 'R2', 'R3')", "TRAIN_SEGMENTS = ('R1', 'R2', 'R3')\nRUN_LABELS = {name + 'r5': name for name in TRAIN_SEGMENTS}"),
        ('def launch(plan, segment):', 'def launch(plan, segment, label):'),
        ("output = TASK / f'trial_{segment.lower()}'", "output = TASK / f'trial_{label.lower()}'"),
        ('from trial_train import train', 'from trial_train_r5 import train'),
        ("choices=(*TRAIN_SEGMENTS, 'R4', 'R5', 'smoke')", 'choices=tuple(RUN_LABELS)'),
        ("TASK / 'trial_segment_r4.sh'", "TASK / 'trial_segment_r5.sh'"),
        ('launch(plan, args.segment)', 'launch(plan, RUN_LABELS[args.segment], args.segment)'),
    ]
    for original, revised in changes:
        source = replace_once(source, original, revised)
    return source


def launcher(source):
    source = replace_once(source, '    smoke) test "$#" -eq 2; cap=600s ;;\n    R1|R2|R3|R4|R5)',
                          '    R1r5|R2r5|R3r5)')
    return replace_once(source, 'trial_run_r4.py', 'trial_run_r5.py')


def stage(staged):
    manifest = {name: (hashlib.sha256(raw).hexdigest(), base64.b64encode(raw).decode('ascii'))
                for name, raw in staged.items()}
    return base.HEADER + f'''umask 077
df -B1 --output=avail,target .
timeout 25s /usr/bin/python3 -I -S -B - <<'PY'
import base64
import hashlib
from pathlib import Path

manifest = {manifest!r}
for name, (expected, encoded) in manifest.items():
    path = Path(name)
    if path.exists() or path.is_symlink():
        raise SystemExit('Revision path already exists: ' + name)
    if hashlib.sha256(base64.b64decode(encoded, validate=True)).hexdigest() != expected:
        raise SystemExit('Payload digest differs: ' + name)
for name, (expected, encoded) in manifest.items():
    path = Path(name)
    with path.open('xb') as stream:
        stream.write(base64.b64decode(encoded, validate=True))
    observed = hashlib.sha256(path.read_bytes()).hexdigest()
    print('REVISION_READBACK', name, 'observed=' + observed, 'expected=' + expected)
    if observed != expected:
        raise SystemExit('Stored revision digest differs: ' + name)
PY
date -Ins
'''


def main():
    outputs = {}
    delta = []
    transforms = {'trial_train.py': ('trial_train_r5.py', training),
                  'trial_run_r4.py': ('trial_run_r5.py', driver),
                  'trial_segment_r4.sh': ('trial_segment_r5.sh', launcher)}
    for original, (name, transform) in transforms.items():
        source = base.read_verified(base.HERE / original, FILES[original]).decode('utf-8')
        revised = transform(source)
        if name.endswith('.py'):
            compile(revised, name, 'exec')
        outputs[name] = write_local(name, revised)
        delta.extend(difflib.unified_diff(source.splitlines(keepends=True), revised.splitlines(keepends=True), original, name))
    outputs[DIFF] = write_local(DIFF, ''.join(delta))
    outputs[CHECK] = (base.HERE / CHECK).read_bytes()
    digests = {name: hashlib.sha256(raw).hexdigest() for name, raw in outputs.items()}
    reason = (base.HERE / REASON).read_bytes()
    outputs[ADDENDUM] = write_local(ADDENDUM, f'''# CL722 Phase B addendum for launcher r5

The R1 process reached native optimizer and scheduler setup but exited before the first measured training step because the installed LambdaLR constructor rejected its legacy logging keyword. The process-local trial adapter accepts exactly that observed keyword value while preserving the native scheduler class, optimizer, numerical rule and step code. R1r5, R2r5 and R3r5 retain their original settings, and the r4 release remains the authority for all conditions and for R4 and R5.

Original release SHA-256 `{base.RELEASE_SHA}`.
Revised launcher SHA-256 `{digests['trial_segment_r5.sh']}`.
Diff SHA-256 `{digests[DIFF]}`.
''')
    digests[ADDENDUM] = hashlib.sha256(outputs[ADDENDUM]).hexdigest()
    write_local('trial_phase_b_binding_r5_20261129.json', json.dumps({
        'reason_first': {'file': REASON, 'sha256': hashlib.sha256(reason).hexdigest()},
        'release_sha256': base.RELEASE_SHA, 'raw_failure_ssh_receipt': '0073_10.2.15.142',
        'files': digests,
    }, indent=2) + '\n')
    base.write_request('stage_revision_r5', stage(outputs))
    base.write_request('check_revision_r5', base.HEADER + f'''printf '%s  %s\\n' '{digests[CHECK]}' '{CHECK}' \\
  '{digests['trial_train_r5.py']}' trial_train_r5.py | sha256sum -c -
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled
export TMPDIR="$PWD/tmp" XDG_CACHE_HOME="$PWD/cache" XDG_CONFIG_HOME="$PWD/cache" MPLCONFIGDIR="$PWD/cache"
timeout 40s /home/thsxw/cl464/venv310/bin/python -I -B {CHECK}
date -Ins
''')
    preflight = base.read_verified(base.HERE / 'phase_b_preflight_20261129.sh', base.PREFLIGHT_SHA).decode('ascii')
    check = preflight.split("<<'PY'\n", 1)[1].split('\nresources = resource_free()', 1)[0]
    readback_files = {base.RELEASE.name: base.RELEASE_SHA,
                      'trial_formal_config.py': 'd1fef081d65774da5231b6ca1c81337106a4fa3ea611a522aaab6d83b0f83e3c',
                      **digests}
    check = check.replace('files = {', 'files = {\n' + ''.join(f'    {name!r}: {sha!r},\n'
                                                              for name, sha in readback_files.items()), 1)
    previous = None
    for segment in ('R1r5', 'R2r5', 'R3r5'):
        pre = base.readback(check, segment, previous)
        pre = replace_once(pre, "row = plan['memory'].get(segment)", "row = plan['memory'].get(segment[:2])")
        base.write_request(segment + '_pre', pre)
        launch = base.launch(segment).replace(base.RELEASE.name, ADDENDUM).replace(base.RELEASE_SHA, digests[ADDENDUM])
        launch = launch.replace('trial_segment_r4.sh', 'trial_segment_r5.sh').replace(base.LAUNCHER_SHA, digests['trial_segment_r5.sh'])
        launch = launch.replace('trial_run_r4.py', 'trial_run_r5.py').replace(base.DRIVER_SHA, digests['trial_run_r5.py'])
        base.write_request(segment + '_launch', launch)
        base.write_request(segment + '_poll', base.poll(segment))
        base.write_request(segment + '_post', base.readback(check, segment, previous, post=True))
        previous = segment
    base.write_request('R4_pre_after_revision_r5', base.readback(check, 'R4', previous))


if __name__ == '__main__':
    main()
