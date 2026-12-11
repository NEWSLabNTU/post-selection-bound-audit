"""Run the bound Phase C sequence via the pinned SSH wrapper and retain receipts."""

import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

from prepare_phase_c_20261129 import ADDENDUM, BINDING, PLAN_SHA, RECORDS, T5, TASK


REMOTE_PYTHON = '/home/thsxw/cl464/venv310/bin/python'
WRAPPER = T5 / 'cl447_wayformer_train_h5_build/remote/ssh142.py'
LOG = WRAPPER.parent / 'ssh142_log'
BINDING_SHA = 'f63999093a51621c491b49953663b3bfefb1f54a29088fd3bbc4e1a412eae797'
ADDENDUM_SHA = '6c410ab76027af37349c2c47774d823b07cf729baac1226ba0a629cc4aeb63f4'
SEQUENCE = ('C1', 'C2', 'C3', 'C4m1', 'C4m4', 'C4m8', 'C4w1', 'C4w4', 'C4w8')
TRAIN = SEQUENCE[:3]
HEADER = f'set -euo pipefail\nnvidia-smi -L\ncd {TASK}\ndate -Ins\n'
EXPORTS = 'export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=\'\' WANDB_MODE=disabled\n'
OUT = RECORDS / 'fetched'


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def note(*values):
    print(*values, flush=True)


def immutable(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('xb') as stream:
        stream.write(raw)


def invoke(label, operation, occurrence, body):
    request = (HEADER + body).encode('ascii')
    file = RECORDS / 'requests' / f'{label}_{operation}_{occurrence:02d}.sh'
    immutable(file, request)
    request_sha = digest(request)
    note('REQUEST', label, operation, occurrence, request_sha)
    cmd = [sys.executable, '-B', str(WRAPPER), '10.2.15.142', '--script', str(file), '--timeout', '59']
    result = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=65,
                            env={**os.environ, 'PYTHONIOENCODING': 'utf-8'})
    match = re.search(r'^\[ssh_log\] #(\d+) host=10\.2\.15\.142 rc=(.+)$', result.stdout, re.M)
    if result.returncode or not match:
        raise RuntimeError(f'Wrapper did not leave a final receipt: {result.stdout[-4000:]!r} {result.stderr[-3500:]!r}')
    number = int(match[1])
    directory = LOG / f'{number:04d}_10.2.15.142'
    meta = json.loads((directory / 'meta.json').read_bytes())
    raw = (directory / 'stdout.txt').read_bytes()
    stderr = (directory / 'stderr.txt').read_bytes()
    if meta['request_sha256'] != request_sha or meta['stdout_sha256'] != digest(raw) or meta['stderr_sha256'] != digest(stderr):
        raise ValueError(f'SSH receipt hashes differ for {number:04d}')
    if meta['rc'] != 0:
        raise RuntimeError(f'Remote {label} {operation} failed in {number:04d}: {raw[-4800:]!r} {stderr[-3500:]!r}')
    note('RECEIPT', label, operation, number)
    return number, raw.decode('utf-8')


def match_state(text, marker, label=None):
    line = marker + (f' {label}' if label is not None else '')
    match = re.search(r'^' + line + r' (\{.+\})$', text, re.M)
    if not match:
        raise RuntimeError(f'Readback marker absent: {line}')
    return json.loads(match[1])


def unpack(text, label):
    artifacts = {path: {'bytes': int(size), 'sha256': sha} for path, size, sha in re.findall(
        r'^PHASE_C_ARTIFACT (\S+) (\d+) ([a-f0-9]{64})$', text, re.M)}
    payloads = {}
    for path, body in re.findall(r'^PHASE_C_JSON (\S+) (\{.+\})$', text, re.M):
        data = json.loads(body)
        raw = (json.dumps(data, indent=2, sort_keys=True) + '\n').encode('utf-8')
        if artifacts[path] != {'bytes': len(raw), 'sha256': digest(raw)}:
            raise ValueError(f'Artifact bytes cannot be recovered from receipt: {path}')
        relative = Path(path)
        expected = f'trial_{label.lower()}'
        names = {'before.json', 'after.json', 'trial_result.json', 'r7_wayformer_timing.json'}
        if relative.parts != (expected, relative.name) or relative.name not in names:
            raise ValueError(f'Out-of-scope artifact returned: {path}')
        immutable(OUT / relative, raw)
        payloads[relative.name] = data
    return artifacts, payloads


def arguments(previous):
    return (f'--previous {previous} --plan-sha {PLAN_SHA} --binding {TASK}/{BINDING} --binding-sha {BINDING_SHA} '
            f'--release {TASK}/{ADDENDUM} --release-sha {ADDENDUM_SHA}')


def guard_request(label, operation, occurrence, args):
    driver = f'{TASK}/phase_c_run.py'
    body = EXPORTS + f'timeout 44s {REMOTE_PYTHON} -B {driver} {operation} {label} {args}\n'
    return invoke(label, operation, occurrence, body)


def run_segment(label, previous, manifest):
    args = arguments(previous)
    occurrence = 1
    while True:
        pre_no, raw = guard_request(label, 'pre', occurrence, args)
        pre = match_state(raw, 'PHASE_C_PRE', label)
        cooldown = pre.get('cooldown')
        remaining = cooldown['remaining_s'] if cooldown else 0
        if remaining <= 0:
            break
        if remaining > 900:
            raise ValueError(f'Remote clock produced an invalid wait: {remaining}')
        note('COOLDOWN', label, 'after', previous, f'{remaining:.1f}s', 'gate_floor', pre['previous_end']['offset'])
        time.sleep(remaining + 0.15)
        occurrence += 1
    note('PRE', label, 'WF', pre['wayformer']['pid'], 'MIG', pre['gpu0']['uuid'],
         'floor', pre['previous_end']['offset'], 'cache', pre.get('page_cache'))

    shell = 'trial_segment_phase_c.sh'
    driver = 'phase_c_run.py'
    checks = ''.join(f'{wanted}  {name}\n' for name, wanted in (
        (shell, manifest['files'][shell]), (driver, manifest['files'][driver]),
        (BINDING, BINDING_SHA), (ADDENDUM, ADDENDUM_SHA)))
    body = f'''sha256sum -c <<'SHA'
{checks}SHA
umask 077
for path in trial_{label}_terminal.txt trial_{label}_started_ns.txt trial_{label}_stdout.log trial_{label}_stderr.log trial_{label}_session.log trial_{label.lower()}; do
    if [[ -e "$path" || -L "$path" ]]; then printf 'Used Phase C output: %s\\n' "$path" >&2; exit 2; fi
done
set -C
setsid -f bash {TASK}/{shell} {label} {args} </dev/null > trial_{label}_session.log 2>&1
printf 'PHASE_C_SUBMITTED {label}\\n'
date -Ins
'''
    launch_no, raw = invoke(label, 'launch', 1, body)
    if f'PHASE_C_SUBMITTED {label}\n' not in raw:
        raise RuntimeError(f'No submission marker in {launch_no:04d}')
    note('SUBMITTED', label, launch_no)

    poll_body = f'''for ((index=0; index<20; index++)); do
    if [[ -s trial_{label}_terminal.txt ]]; then
        printf 'PHASE_C_POLL_TERMINAL {label} '
        cat trial_{label}_terminal.txt
        exit 0
    fi
    sleep 2
done
printf 'PHASE_C_POLL_PENDING {label}\\n'
'''
    monitor_started = time.monotonic()
    for occurrence in range(1, 34):
        _, raw = invoke(label, 'poll', occurrence, poll_body)
        match = re.search(r'^PHASE_C_POLL_TERMINAL ' + label + r' (.+)$', raw, re.M)
        if match:
            break
        if f'PHASE_C_POLL_PENDING {label}\n' not in raw or time.monotonic() - monitor_started > 1235:
            raise RuntimeError(f'No terminal receipt recovered within the bound for {label}')
        note('PENDING', label, int(time.monotonic() - monitor_started), 'seconds since monitor start')
    else:
        raise RuntimeError(f'No terminal receipt after the bounded poll count for {label}')

    post_no, raw = guard_request(label, 'post', 1, args)
    post = match_state(raw, 'PHASE_C_STATE')
    post_terminal = re.search(r'^PHASE_C_TERMINAL ' + label + r' (.+)$', raw, re.M)[1]
    artifacts, payloads = unpack(raw, label)
    classified = payloads.get('trial_result.json', {}).get('status')
    phase = {'label': label, 'pre_receipt': pre_no, 'launch_receipt': launch_no, 'post_receipt': post_no,
             'terminal': post_terminal, 'status': classified, 'pre': pre, 'post': post, 'artifacts': artifacts}
    if post_terminal != match[1] or not post_terminal.endswith(' rc=0') or 'PHASE_C_MISSING' in raw:
        note('FAILED_SEGMENT', json.dumps(phase, sort_keys=True), raw[-5500:])
        raise RuntimeError(f'{label} stopped with terminal {post_terminal}, raw receipt {post_no:04d}')
    if pre['wayformer'] != post['wayformer'] or pre['task_pids'] or post['task_pids']:
        raise ValueError(f'Unsafe pre/post identity or process readback for {label}')
    r7 = payloads['r7_wayformer_timing.json']
    if r7['previous_end_offset'] != pre['previous_end']['offset']:
        raise ValueError(f'R7 floor differs from pre-readback for {label}')
    if r7['preceding']['steps'] > r7['during']['steps']:
        raise ValueError(f'R7 preceding count exceeds during count for {label}')
    first = r7['preceding_first_offset']
    if first is not None and first < r7['previous_end_offset']:
        raise ValueError(f'R7 floor violated for {label}')
    result = payloads['trial_result.json']
    note('DONE', label, classified, 'terminal', post_terminal, 'post', post_no,
         'R7', r7['preceding']['steps'], '/', r7['during']['steps'],
         'peak', result.get('peaks', result.get('nvidia_smi_gpu0_parent_peak_mib')),
         'rate', result.get('samples_per_second'))
    return phase


def main():
    raw = (T5 / 'cl722_mtr_trial_dispatch' / BINDING).read_bytes()
    if digest(raw) != BINDING_SHA:
        raise ValueError('Local Phase C binding differs')
    manifest = json.loads(raw)
    if manifest['release_sha256'] != ADDENDUM_SHA or manifest['plan_sha256'] != PLAN_SHA:
        raise ValueError('Local Phase C addendum or plan does not match')
    previous = 'R5'
    blocked_models = set()
    with (RECORDS / 'monitor.jsonl').open('x', encoding='utf-8', newline='\n') as ledger:
        for label in SEQUENCE:
            model = label[2] if label not in TRAIN else None
            if model in blocked_models:
                ledger.write(json.dumps({'label': label, 'status': 'skipped_after_ladder_failure'}) + '\n')
                ledger.flush()
                note('SKIPPED', label, 'ladder stopped')
                continue
            entry = run_segment(label, previous, manifest)
            ledger.write(json.dumps(entry, sort_keys=True) + '\n')
            ledger.flush()
            if entry['status'] in ('oom', 'startup_failure') and model is not None:
                blocked_models.add(model)
            elif entry['status'] not in ('complete', 'oom'):
                raise RuntimeError(f'Unsupported classification: {label} {entry["status"]}')
            previous = label
    note('CL722_PHASE_C_SEQUENCE_COMPLETE')


if __name__ == '__main__':
    main()
