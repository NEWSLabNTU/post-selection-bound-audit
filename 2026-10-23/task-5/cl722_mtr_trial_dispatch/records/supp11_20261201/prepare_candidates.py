"""Produce local candidates and historical diagnostics for Supplement 11."""

import ast
import base64
import difflib
import hashlib
import json
from datetime import datetime
from pathlib import Path


HERE = Path(__file__).resolve().parent
R2 = HERE.parent / 'supp10_20261201'
R1 = HERE.parent / 'supp08_09_20261201'
WORKSPACE = HERE.parents[2]


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def save(name, content):
    data = content.encode() if isinstance(content, str) else content
    # These are this session's unpublished local drafts. Frozen source inputs
    # are read from the preceding revision directories.
    with (HERE / name).open('wb') as stream:
        stream.write(data)
    print(name, sha(data), len(data))


def record(label, marker):
    raw = (HERE / (label + '_stdout.txt')).read_bytes()
    meta = json.loads((HERE / (label + '_meta.json')).read_bytes())
    assert meta['rc'] == 0 and sha(raw) == meta['stdout_sha256']
    return [json.loads(line.partition(' ')[2]) for line in raw.decode().splitlines() if line.startswith(marker + ' ')]


def without_main(text):
    return text[:text.index("if __name__ == '__main__':")]


def remove_functions(text, names):
    lines = text.splitlines(keepends=True)
    tree = ast.parse(text)
    for node in reversed(tree.body):
        if isinstance(node, ast.FunctionDef) and node.name in names:
            del lines[node.lineno - 1:node.end_lineno]
    return ''.join(lines)


def stage(name, directory, files):
    text = 'nvidia-smi -L\nset -euo pipefail\numask 077\ncd ' + directory + "\n/usr/bin/python3 -I -S -B - <<'PY'\nimport base64\nimport hashlib\nfrom pathlib import Path\n"
    for path in files:
        data = path.read_bytes()
        text += f"data = base64.b64decode({base64.b64encode(data)!r}, validate=True)\n"
        text += f"assert hashlib.sha256(data).hexdigest() == {sha(data)!r}\n"
        text += f"with Path({path.name!r}).open('xb') as stream:\n    stream.write(data)\n"
        text += f"print({path.name!r}, hashlib.sha256(Path({path.name!r}).read_bytes()).hexdigest())\n"
    save(name, text + 'PY\n')


def main():
    [snapshot] = record('241_process_chain', 'SUPP11_PROCESS_SNAPSHOT')
    role_rows = {row['argv'][-1].rsplit('/', 1)[-1]: row for row in snapshot['processes']}
    keys = ('boot_id', 'uid', 'pid', 'ppid', 'start_ticks', 'argv', 'cmdline_sha256')
    binding = {'uid': snapshot['uid'], 'controllers': {
        role: {key: role_rows[file][key] for key in keys}
        for role, file in [('launcher', 'launch_driver.sh'), ('driver', 'driver_real.json')]},
        'snapshot_sha256': sha((HERE / '241_process_chain_stdout.txt').read_bytes())}
    raw_binding = (json.dumps(binding, sort_keys=True, indent=2) + '\n').encode()
    save('controller_binding_r3.json', raw_binding)
    source = (R2 / 'womd_owner_mount_241_r2.py').read_text(encoding='utf-8')
    assert sha(source.encode()) == '419957098e3328e5ad57a9a123845b8b2611b659733a7b27d389540bcbe73fb5'
    sampler = without_main((HERE / 'process_snapshot.py').read_text())
    chain = (HERE / 'womd_chain_guard.py').read_text()
    start, end = source.index('def classify('), source.index('def timing_rows(')
    uploader = source[:start] + sampler + '\n' + chain + '\n\n' + source[end:]
    uploader = uploader.replace('TRACK_PIDS = {1095933, 1095936}\n', '')
    uploader = uploader.replace("self.audit = RUNTIME / 'job_classifications_r2.jsonl'",
        "self.audit = RUNTIME / 'job_classifications_r3.jsonl'\n"
        "        raw = (RUNTIME / 'controller_binding_r3.json').read_bytes()\n"
        f"        if sha(raw) != {sha(raw_binding)!r}:\n            raise ValueError('Controller binding changed')\n"
        "        self.chain = ControllerGate(json.loads(raw))")
    uploader = uploader.replace("rows = sorted(own_activity(UID), key=lambda row: row['pid'])", "rows = self.chain.classify(collect_snapshot())")
    uploader = uploader.replace("key = pid, row['cmdline_sha256'], path", "key = row['boot_id'], pid, row['start_ticks'], row['cmdline_sha256'], path")
    uploader = uploader.replace("same_training_timing(path, None if self.paused else self.basis.get(key))", "same_training_timing(path, self.basis.get(key))")
    first = uploader.index('"""', 3) + 3
    uploader = ('"""Supplement 11 candidate. Recognized controllers inherit a proven late run\n'
                'only while command, startup identity and ancestry remain bound.\n'
                'The uploader preserves the prior mount, source, pacing and file verification.\n"""' + uploader[first:])
    save('womd_owner_mount_241_r3.py', uploader)
    save('womd_r2_to_r3.diff', ''.join(difflib.unified_diff(source.splitlines(True), uploader.splitlines(True), fromfile='womd_owner_mount_241_r2.py', tofile='womd_owner_mount_241_r3.py')))
    stage('stage_womd_r3_241.sh', '/home/thsxw/cl722_supp06_20261129/supp09_owner_mount',
          [HERE / name for name in ('womd_owner_mount_241_r3.py', 'controller_binding_r3.json', 'womd_switch_r3_241.py')])
    for phase in ('trial', 'full'):
        text = 'nvidia-smi -L\nset -euo pipefail\ncd /home/thsxw/cl722_supp06_20261129/supp09_owner_mount\n'
        files = ('womd_switch_r3_241.py', 'womd_owner_mount_241_r3.py', 'controller_binding_r3.json')
        for name in files:
            text += f"printf '%s  %s\\n' {sha((HERE/name).read_bytes())} {name} | sha256sum -c -\n"
        text += f'/usr/bin/python3 -I -S -B womd_switch_r3_241.py {phase} {sha(uploader.encode())} {sha(raw_binding)}\n'
        save('switch_and_trial_womd_r3_241.sh' if phase == 'trial' else 'launch_full_womd_r3_241.sh', text)

    ledger = (R1 / 'relay_resume_candidate_events.jsonl').read_bytes()
    events = [json.loads(line) for line in ledger.splitlines()]
    windows = [row for row in events if row.get('batch') == 'train-s02-batch-0012' and row['event'] == 'guard_window']
    baseline = windows[0]['observation']['baseline']
    assert all(row['observation']['baseline'] == baseline for row in windows)
    history = {'original_baseline': baseline, 'baseline_steps': baseline['steps'],
               'ledger_sha256': sha(ledger), 'visible_windows': windows,
               'limit_changes': [row for row in events if row.get('batch') == 'train-s02-batch-0012' and row['event'] == 'cap_lowered'],
               'last_visible_window_time': datetime.fromtimestamp(windows[-1]['time']).astimezone().isoformat(timespec='seconds'),
               'missing_assembly_failure_window': True,
               'missing_reason': 'Old verify() raised before readings.append(). Its failed observation and precise slowdown are unavailable.',
               'receiver_statements': {'timing_path': '/tmp3/thsxw_wf/train/formal-s20261008-v1/runs/38af0583069d4375a18e7f356c61f25f/timing_rank0.jsonl',
                                       'timing_identity': [2080, 147861876]},
               'current_mark': record('142_bound_mark', 'SUPP08_RELAY_142')[0]}
    save('nuplan_guard_diagnosis.json', json.dumps(history, indent=2, sort_keys=True) + '\n')
    landed = record('142_completed_readback', 'SUPP10_NUPLAN_LANDED')
    source_path = HERE.parent / 'supp07_20261201' / '243_r2_stdout.txt'
    source_files = {row['label']: row['files'] for row in [json.loads(line.partition(' ')[2]) for line in source_path.read_text().splitlines()
                    if line.startswith(('SUPP07_BATCH_ONE ', 'SUPP07_PRODUCT '))]}
    assert [row['status'] for row in landed] == ['verified'] * 11 + ['pending'] * 9
    assert all(row['files'] == source_files[row['batch']] for row in landed[:11])
    plan = {'files': source_files, 'verified': {row['batch']: row for row in landed[:11]},
            'original_baseline': baseline,
            'original_baseline_source': {'ledger_sha256': sha(ledger), 'batch': 'train-s02-batch-0012',
                                         'first_window_time': windows[0]['time'], 'start_offset': None,
                                         'note': 'The old baseline retained its end offset and 96-step median, not the first-row byte offset.'}}
    plan_bytes = (json.dumps(plan, sort_keys=True, indent=2) + '\n').encode()
    save('resume_binding_r3.json', plan_bytes)
    receiver_old = (R1 / 'relay_receipt_142_candidate.py').read_text()
    receiver = remove_functions(without_main(receiver_old), {'timing', 'compare', 'open_batch', 'verify', 'main'})
    receiver = receiver.replace('import hashlib\n', 'import hashlib\nimport math\n')
    receiver = receiver.replace('        guard()\n        data = stream.read', '        require_normal_completion()\n        data = stream.read')
    receiver += '\n' + (HERE/'relay_guard_r3.py').read_text() + '\n'
    receiver += f'RECOVERY_SHA = {sha(plan_bytes)!r}\n' + (HERE/'relay_resume_r3.py').read_text()
    receiver += "\nif __name__ == '__main__':\n    main()\n"
    save('relay_receipt_142_r3.py', receiver)
    save('relay_receiver_r2_to_r3.diff', ''.join(difflib.unified_diff(receiver_old.splitlines(True), receiver.splitlines(True), fromfile='relay_receipt_142_candidate.py', tofile='relay_receipt_142_r3.py')))
    stage('stage_relay_r3_142.sh', '/tmp3/thsxw_cl722_supp06_20261129', [HERE/'relay_receipt_142_r3.py', HERE/'resume_binding_r3.json'])
    old_pc = (R1/'relay_pc_08_candidate.py').read_text()
    pc = remove_functions(without_main(old_pc), {'updated_cap', 'original_prefix', 'retained_prefix', 'transfer', 'main', 'source_sha'})
    pc = pc.replace('import hashlib\n', 'import hashlib\nimport os\n')
    pc = pc.replace("REMOTE = '/tmp3/thsxw_cl722_supp06_20261129/relay_receipt_142_candidate.py'", "REMOTE = '/tmp3/thsxw_cl722_supp06_20261129/relay_receipt_142_r3.py'")
    pc = pc.replace("DOSSIER = HERE / 'relay_resume_candidate_events.jsonl'", "DOSSIER = HERE / 'relay_resume_r3_events.jsonl'")
    pc = pc.replace("    stream.flush()\n    print", "    stream.flush()\n    os.fsync(stream.fileno())\n    print")
    pc += f'\nRECOVERY_SHA = {sha(plan_bytes)!r}\nRECEIVER_SHA = {sha(receiver.encode())!r}\n'
    pc += (HERE/'relay_pc_main_r3.py').read_text()
    save('relay_pc_r3.py', pc)
    save('relay_pc_r2_to_r3.diff', ''.join(difflib.unified_diff(old_pc.splitlines(True), pc.splitlines(True), fromfile='relay_pc_08_candidate.py', tofile='relay_pc_r3.py')))
    launcher = '''$ErrorActionPreference = 'Stop'
$root = (Get-Item -LiteralPath (Join-Path $PSScriptRoot '..\\..\\..')).FullName
$checks = @{ 'relay_pc_r3.py' = 'PC_SHA'; 'relay_receipt_142_r3.py' = 'RECEIVER_SHA'; 'resume_binding_r3.json' = 'PLAN_SHA'; 'stage_relay_r3_142.sh' = 'STAGE_SHA' }
foreach ($name in $checks.Keys) {
    if ((Get-FileHash -LiteralPath (Join-Path $PSScriptRoot $name) -Algorithm SHA256).Hash.ToLowerInvariant() -ne $checks[$name]) { throw 'Candidate bytes changed' }
}
$stage = Get-Content -LiteralPath (Join-Path $PSScriptRoot '142_stage_r3_meta.json') -Raw | ConvertFrom-Json
$proof = Join-Path $PSScriptRoot '142_stage_r3_stdout.txt'
if ($stage.rc -ne 0 -or $stage.request_sha256 -ne $checks['stage_relay_r3_142.sh'] -or (Get-FileHash -LiteralPath $proof -Algorithm SHA256).Hash.ToLowerInvariant() -ne $stage.stdout_sha256) { throw 'Verified r3 stage receipt is required' }
$receipt = [IO.File]::Open((Join-Path $PSScriptRoot 'nuplan_r3_launch.json'), [IO.FileMode]::CreateNew)
try {
    $python = (Get-Command python.exe -CommandType Application | Select-Object -First 1).Source
    $program = Join-Path $PSScriptRoot 'relay_pc_r3.py'
    $stdout = Join-Path $PSScriptRoot 'nuplan_r3.stdout.txt'
    $stderr = Join-Path $PSScriptRoot 'nuplan_r3.stderr.txt'
    if ((Test-Path -LiteralPath $stdout) -or (Test-Path -LiteralPath $stderr)) { throw 'Run output already exists' }
    $process = Start-Process -FilePath $python -ArgumentList @('-B', ('"' + $program + '"')) -WorkingDirectory $root -WindowStyle Hidden -RedirectStandardOutput $stdout -RedirectStandardError $stderr -PassThru
    $record = [ordered]@{ pid=$process.Id; started=(Get-Date).ToString('o'); controller_sha256=$checks['relay_pc_r3.py']; receiver_sha256=$checks['relay_receipt_142_r3.py']; recovery_sha256=$checks['resume_binding_r3.json']; mode='requires_normal_completion'; stdout=$stdout; stderr=$stderr }
    $bytes = [Text.UTF8Encoding]::new($false).GetBytes(($record | ConvertTo-Json -Compress) + "`n")
    $receipt.Write($bytes, 0, $bytes.Length)
} finally { $receipt.Dispose() }
'''
    for token, digest in [('PC_SHA', sha(pc.encode())), ('RECEIVER_SHA', sha(receiver.encode())), ('PLAN_SHA', sha(plan_bytes)),
                          ('STAGE_SHA', sha((HERE/'stage_relay_r3_142.sh').read_bytes()))]:
        launcher = launcher.replace(token, digest)
    save('launch_relay_r3.ps1', launcher)


if __name__ == '__main__':
    main()
