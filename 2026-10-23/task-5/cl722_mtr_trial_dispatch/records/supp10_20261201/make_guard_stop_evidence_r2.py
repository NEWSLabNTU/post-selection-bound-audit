"""The archived SSH request uses CRLF while the wrapper binds normalized LF.

Validate 142's retained evidence and publish the stopped-lane checkpoint."""

import csv
import json
import re
from operator import itemgetter
from pathlib import Path

from validate_nuplan_landing import HERE, ROOT, SOURCE, clock, latest, select, sha


TASK = HERE.parents[1]
WORKSPACE = TASK.parent
OLD = HERE.parent / 'supp08_09_20261201'
NAMES = ('0.h5', 'file_list.pkl', 'record_digests.jsonl')


def capture(folder, label, expected_rc=0):
    meta = json.loads((folder / f'{label}_meta.json').read_bytes())
    assert meta['rc'] == expected_rc
    data = {}
    for name in ('request', 'stdout', 'stderr'):
        path = folder / f'{label}_{name}.txt'
        data[name] = path.read_bytes()
        bound_bytes = data[name].replace(b'\r\n', b'\n') if name == 'request' else data[name]
        assert sha(bound_bytes) == meta[f'{name}_sha256']
    return meta, data


def save(path, text):
    with path.open('x', encoding='utf-8', newline='\n') as stream:
        stream.write(text)


def scan_commands():
    receipts = sorted(HERE.glob('*_request.txt'))
    executables = [OLD / 'relay_pc_08_candidate.py', OLD / 'relay_receipt_142_candidate.py',
                   HERE / 'launch_bound_nuplan.ps1', HERE / 'restart_bound_nuplan_after_vpn.ps1',
                   HERE / 'womd_owner_mount_241_r2.py', HERE / 'capture.py']
    pattern = re.compile(r'\b(?:sudo|rm|rmdir|kill|pkill|chmod|chown|mkfs|umount|ssh-keygen|ssh-add|'
                         r'os\.replace|unlink|rmtree|Remove-Item|Move-Item|Stop-Process)\b', re.I)
    output = ['Scope: exact archived Supplement 10 remote requests and named local or data-plane executables.',
              'Method: Codex keyword scan with line numbers and manual review of authorized mutations.']
    for path in receipts + executables:
        raw = path.read_bytes()
        lines = raw.decode('utf-8-sig').splitlines()
        matches = [(number, ','.join(pattern.findall(line))) for number, line in enumerate(lines, 1)
                   if pattern.search(line)]
        detail = '; '.join(f'{number} {names}' for number, names in matches) or 'none'
        output.append(f'{path.relative_to(WORKSPACE)} | lines 1-{len(lines)} | SHA-256 {sha(raw)} | matches {detail}')
    output.extend([
        'Review: the 241 old-trial termination matched the task worker PID, ownership, parent and command digest.',
        'It was the only intentional signal sent to an existing remote process.',
        'Authorized writes were the new bound 142 receiver, task chunk/batch data and receipts, the new 241 uploader and task launch records.',
        'Windows launchers started the pinned controller. Readbacks and diagnostics inspected task artifacts and scoped process metadata.',
        'The stop diagnostics written after receipt 1553 inspected metadata and did not read payload ranges or change existing files.',
        'Scope does not include unrelated historical operations named in source documents, or wrapper logging outside this task beyond the request and receipt evidence.'
    ])
    return '\n'.join(output) + '\n'


def main():
    _, source = capture(SOURCE.parent, '243_r2')
    landing_meta, landing = capture(HERE, '142_guard_stop_landing')
    stop_meta, stage = capture(HERE, '142_batch12_guard_stop')
    latest_womd_meta, womd = capture(HERE, '241_womd_r2_status_2027')
    first_womd_meta, first_womd = capture(HERE, '241_preflight')
    failures = [capture(HERE, label, 255) for label in ('241_womd_r2_status_2128', '241_womd_r2_status_2131_retry')]
    assert all(b'port 22: Connection timed out' in data['stderr'] for _, data in failures)
    assert b'SUPP09_FILE_RECEIPTS 0' in womd['stdout']
    audit = next(json.loads(line) for line in womd['stdout'].decode().splitlines() if line.startswith('{"at":'))
    blockers = set(audit['blocked_pids'])
    assert blockers == {1095933, 1095936}
    initial = {x['pid']: x for x in select(first_womd['stdout'], ('SUPP10_OWN_PROCESS',)) if x['pid'] in blockers}
    assert set(initial) == blockers and all(not x['gpu_compute'] and not x['groups_from_command'] for x in initial.values())

    controller_result = json.loads((HERE / 'nuplan_local_guard_stop.json').read_text(encoding='utf-8-sig'))
    trace = (HERE / 'nuplan_02.stderr.txt').read_bytes()
    assert sha(trace) == controller_result['trace_sha256'] and not controller_result['pid_present']
    assert b'RouteError: verify train-s02-batch-0012 rc=1' in trace
    assert b'Wayformer exceeds the active guard at the minimum verification rate' in trace

    batches = [f'train-s02-batch-{n:04d}' for n in range(1, 21)]
    source_files = {x['label']: x['files'] for x in select(source['stdout'], ('SUPP07_BATCH_ONE', 'SUPP07_PRODUCT'))}
    landing_rows = select(landing['stdout'], ('SUPP10_NUPLAN_LANDED',))
    assert set(source_files) == set(batches) and [x['batch'] for x in landing_rows] == batches
    assert [x['status'] for x in landing_rows] == ['verified'] * 11 + ['pending'] * 9
    launch, events, current = latest()
    assert launch['pid'] == controller_result['expected_controller_pid']
    assert not any(x['event'] == 'all_remaining_batches_verified' for x in current)
    prefix = [x for x in current if x['event'] == 'old_prefix_matched']
    assert len(prefix) == 22 and sum(x['bytes'] for x in prefix) == 2952790016
    assert sum(x['event'] == 'new_prefix_matched' for x in current) == 4
    newly_verified = {x['batch']: x['certificate'] for x in events if x['event'] == 'batch_verified'}
    assert list(newly_verified) == batches[8:11]

    paths = []
    for entry in landing_rows[:11]:
        batch = entry['batch']
        assert entry['files'] == source_files[batch] and set(entry['paths']) == set(NAMES)
        if batch in newly_verified:
            assert entry['files'] == newly_verified[batch]['files'] and entry['paths'] == newly_verified[batch]['paths']
        for name in NAMES:
            paths.append({'batch': batch, 'file': name, 'path_142': entry['paths'][name], **entry['files'][name],
                          'receipt_sha256': entry['receipt_sha256'], 'receipt_time': entry['receipt_time']})
    assert len(paths) == 33 and len({x['path_142'] for x in paths}) == len(paths)

    [partial] = select(stage['stdout'], ('SUPP10_BATCH12_GUARD_STOP',))
    assert partial['folder'] == str(ROOT / 'relay_supp08_v1' / (batches[11] + '-a1'))
    assert not partial['certified'] and not partial['active_verifiers'] and partial['binding'] == source_files[batches[11]]
    sent = [item for row in current if row.get('batch') == batches[11] and row['event'] == 'wave' for item in row['chunks']]
    key = itemgetter('name', 'offset')
    assert sorted(sent, key=key) == sorted(partial['chunk_receipts'], key=key)
    retained_bytes = sum(item['bytes'] for item in sent)
    assert retained_bytes == sum(x['bytes'] for x in partial['binding'].values()) and len(sent) == 115
    guard = [x for x in current if x.get('batch') == batches[11] and x['event'] == 'guard_window']
    assert guard[-1]['cap'] == 2**20

    table = HERE / 'nuplan_guard_stop_142_verified_paths.tsv'
    with table.open('x', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, delimiter='\t', fieldnames=list(paths[0]))
        writer.writeheader()
        writer.writerows(paths)
    scope = HERE / 'guard_stop_command_scope.txt'
    save(scope, scan_commands())
    _, partial_bytes = next(iter(partial['assembled_files'].items()))
    local_time = controller_result['trace_last_write'][:19]
    verified_bytes = sum(item['bytes'] for item in paths)
    completed = [f"{x['batch'][-4:]} at {x['receipt_time'][11:19]}" for x in landing_rows[8:11]]
    report = TASK / 'STOP_CL722_SUPP10_NUPLAN_GUARD_AND_WOMD_WAIT_20261201.md'
    artifacts = [
        ('governing release for both lanes', TASK / 'SUPPLEMENT_10_CL722_RELAY_REBIND_AND_WOMD_PHASE2.md'),
        ('release’s reference for the floor stop', TASK / 'SUPPLEMENT_08_CL722_RELAY_RESUME_AND_WOMD_TO_LABDRIVE.md'),
        ('exact runtime refusal in §1', HERE / 'nuplan_02.stderr.txt'),
        ('Windows process exit observation and trace time in §1', HERE / 'nuplan_local_guard_stop.json'),
        ('142 landing paths and pending receipts in §2', HERE / '142_guard_stop_landing_stdout.txt'),
        ('142 retained ranges and assembly state in §2', HERE / '142_batch12_guard_stop_stdout.txt'),
        ('243 source certificate manifest in §2', SOURCE),
        ('PC prefix, range and guard ledger in §§1–2', OLD / 'relay_resume_candidate_events.jsonl'),
        ('33 verified landing paths in §2', table),
        ('first exact CL739 command lines in §3', HERE / '241_preflight_stdout.txt'),
        ('last authenticated 241 trial and classification observations in §3', HERE / '241_womd_r2_status_2027_stdout.txt'),
        ('241 connection failures in §3', HERE / '241_womd_r2_status_2128_stderr.txt'),
        ('241 connection retry in §3', HERE / '241_womd_r2_status_2131_retry_stderr.txt'),
        ('deployed WOMD guard and uploader source in §3', HERE / 'womd_owner_mount_241_r2.py'),
        ('command scope scan in §4', scope),
        ('bound relay acceptance plan', HERE / 'ACCEPTANCE_RELAY.md'),
        ('uploader acceptance plan', HERE / 'ACCEPTANCE_WOMD_R2.md'),
        ('post-VPN restart receipt', HERE / 'nuplan_02_launch.json'),
        ('previous WOMD pilot termination receipt in §3', HERE / '241_old_trial_end_stdout.txt'),
        ('replacement WOMD pilot start receipt in §3', HERE / '241_womd_r2_trial_stdout.txt'),
        ('bound receiver’s exact refusal before collection in §1', OLD / 'relay_receipt_142_candidate.py'),
        ('local receipt-reader line-ending diagnosis and diff in §4', HERE / 'guard_stop_parser_diagnosis.txt'),
    ]
    files = [(reason, path.relative_to(TASK).as_posix() if path.is_relative_to(TASK) else str(path), sha(path.read_bytes()))
             for reason, path in artifacts]
    body = f'''# CL722 Supplement 10. nuPlan guard stop and WOMD trial wait

Tier 2 - A stopped transfer preserves its certified ranges and protects the active registered training. A later release can use the receipts to bind a continuation.
Action: none

## 1 nuPlan guard stop

At approximately {local_time.replace('T', ' ')} Taipei time, the bound 142 receiver refused batch 0012 during assembly. The receiver reported `Wayformer exceeds the active guard at the minimum verification rate`. The batch was already at **1 MiB/s** and the expected Windows controller PID 14948 was absent at the subsequent process check. The receiver raises before storing the offending window in a batch certificate. The precise slowdown percentage for that window is unavailable. Supplement 08 §1 supplies the stop condition, which Supplement 10 preserves. [C01][C02][C03][C04][C08][C21]

## 2 Files on 142

The end readback at {landing_meta['end']} confirmed **11/20 batches and 33 files**, totaling **{verified_bytes:,} B**. The per-file sizes and SHA-256 records match the 243 source certificates. The three newly verified batches completed on December 1 at {', '.join(completed)} Taipei time. The partial path table is a progress record for the eleven completed batches. Batches 0012–0020 lack final completion receipts in that readback. [C05][C07][C08][C09]

The Windows continuation reused the bound controller and matched 22 original 0009 ranges totaling 2,952,790,016 B on both hosts. After the VPN interruption, it also rechecked the four newly retained ranges. At {stop_meta['end']}, all **{len(sent)}** batch 0012 chunk receipts, totaling **{retained_bytes:,} B**, matched the PC ledger. The read-only observation found an assembled HDF5 prefix of **{partial_bytes:,} B** and zero running 0012 verifiers under `{partial['folder']}`. The range objects and the partial assembly remain in place. [C05][C06][C07][C08][C18]

## 3 WOMD on the owner mount

The first process readback at {first_womd_meta['end']} showed the following two commands. Both are owned CL739 processes without a draw in their own arguments, and the GPU list reported neither PID as a compute process. [C10]

- PID 1095933 `{ ' '.join(initial[1095933]['cmdline']) }`
- PID 1095936 `{ ' '.join(initial[1095936]['cmdline']) }`

The old task-owned trial exited, and the replacement trial uses nice 19, idle I/O and a 48 MiB/s ceiling. The last successful 241 readback at {latest_womd_meta['end']} confirmed **0 verified files** and the same two waiting PIDs. Its GPU children with explicit draws 16 and 17 were classified as permitted. The existing NAS mount was present. Both later readbacks timed out connecting to 241 port 22 at {failures[0][0]['end'][11:19]} and {failures[1][0]['end'][11:19]} Taipei time, so the subsequent trial state is unconfirmed. A pilot rate and full landing certificate are pending. Poll-by-poll classification evidence remains in the 241 task runtime `job_classifications_r2.jsonl`. [C11][C12][C13][C14][C19][C20]

## 4 Premises and execution records

The linked raw SSH and Windows observations carry their observed times. The 142 readback enumerates the expected completion locations and identifies the missing 0012–0020 receipts. The scoped command scan covers archived Supplement 10 requests, the local launchers and the bound data-plane code. The local receipt reader's first pass rejected the CRLF request archive. Revision 2 checks the wrapper's LF bytes, leaving stdout, stderr and expected digests in their original form. [C04][C05][C06][C15][C22]

| Claim | Role | Support | Evidence |
| --- | --- | --- | --- |
'''
    for i, (reason, filepath, _) in enumerate(files, 1):
        role = 'Tool' if i in (14, 15, 16, 17, 21) else 'Premise'
        body += f'| C{i:02d} | {role} | {reason} | [{Path(filepath).name}]({filepath}) |\n'
    claims = '\n'.join(f'C{i:02d} | sha | T5\\{path.relative_to(WORKSPACE)} | {digest}'
                       for i, ((_, path), (_, _, digest)) in enumerate(zip(artifacts, files), 1))
    save(report, body + '\n```claims\n' + claims + '\n```\n')
    print(report, sha(report.read_bytes()))
    print(table, sha(table.read_bytes()))
    print(f'{len(paths)} verified files, {verified_bytes} B. Batch 0012 staged {len(sent)} ranges, {retained_bytes} B.')


if __name__ == '__main__':
    main()
