"""Bind Supplement 12 WOMD execution and landing evidence into one delivery."""

import argparse
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
RELEASE = ROOT / 'cl858_handoff_wayformer_review_4/gate_cl722_s11/SUPPLEMENT_12_CL722_R3_RELEASE.md'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def capture(label):
    meta_path = HERE / (label + '_meta.json')
    stdout_path = HERE / (label + '_stdout.txt')
    request_path = HERE / (label + '_request.txt')
    meta = json.loads(meta_path.read_bytes())
    assert meta['rc'] == 0
    assert sha(stdout_path.read_bytes()) == meta['stdout_sha256']
    assert sha(request_path.read_bytes().replace(b'\r\n', b'\n')) == meta['request_sha256']
    return meta


def save(path, text):
    with path.open('x', encoding='utf-8', newline='\n') as stream:
        stream.write(text)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('mark')
    args = parser.parse_args()
    latest = capture(args.mark)
    raw_mark = (HERE / (args.mark + '_stdout.txt')).read_text(encoding='utf-8')
    [state] = [json.loads(line.partition(' ')[2]) for line in raw_mark.splitlines() if line.startswith('SUPP08_RELAY_142 ')]
    labels = ['241_supp12_preflight', '241_stage_r3', '241_switch_trial_r3']
    labels += [f'241_trial_r3_status{i:02d}' for i in range(1, 4)]
    labels += ['241_launch_full_r3'] + [f'241_full_r3_status{i:02d}' for i in range(1, 6)]
    labels += ['241_final_r3', '142_supp12_bound_mark', '142_stage_r3']
    if args.mark != '142_supp12_bound_mark':
        labels.append(args.mark)
    receipts = {label: capture(label) for label in labels}
    bound = json.loads((HERE / 'womd_landing_summary.json').read_bytes())
    guard = json.loads((HERE / 'womd_job_classifications_summary.json').read_bytes())
    pilot = json.loads((HERE / 'womd_trial_metrics_r3.json').read_bytes())
    cert = HERE / 'MTR_WOMD_LZF_V1_LANDING_CERTIFICATE.json'
    audit = HERE / 'womd_job_classifications_r3.jsonl'
    assert sha(cert.read_bytes()) == bound['certificate_sha256']
    assert sha(audit.read_bytes()) == guard['sha256']
    assert bound['files'] == bound['matched_source_and_target'] == 300 and pilot == bound['trial']
    assert receipts['241_stage_r3']['request_sha256'] == 'd80575cb48083e7db5db37dbcbf96f581ae93ba6ef36fad0bf2e23b9684933db'
    assert receipts['241_switch_trial_r3']['request_sha256'] == '92954186c4d73484191253e0c1679f4cad59eb71bc161f52e2e13459cac4684c'
    assert receipts['241_launch_full_r3']['request_sha256'] == '5fb096ed7e0013796578e06cecdeb4308a9743e1d3b18374ae0e5139a9c45a93'
    assert receipts['142_stage_r3']['request_sha256'] == '0c3bcf00b8bc3d91f2921a389977b6f23759bbbb17943da5bbd458a39ac600ae'
    scan = HERE / 'supp12_command_scope.txt'
    lines = ['Codex Supplement 12 execution scan', 'Scope covers archived executions of bound local requests for both transfer lines.']
    for label in labels:
        data = receipts[label]
        request = HERE / (label + '_request.txt')
        lines.append(f"{request.name} lines 1-{len(request.read_bytes().splitlines())} | normalized SHA-256 {data['request_sha256']} | receipt {data['n']} | {data['end']}")
    lines.extend([
        'The 241 staging request creates the three r3 files exclusively.',
        'The approved switch sends SIGTERM through a PID descriptor for the identified task-owned r2 uploader.',
        'The trial and full r3 processes share the uploader lock and write within the task runtime and existing owner mount destination.',
        'The 142 stage creates the bound receiver and recovery binding in the task root.',
        'The 142 mark reads the bound seed status and timing via the pinned old receiver.',
        'The 241 diagnostic, status and final fetch read task receipts, mount metadata and task process classification records.',
    ])
    save(scan, '\n'.join(lines) + '\n')

    artifacts = [
        ('Premise', RELEASE, 'Release scope and exact stage/switch/full and mark gates'),
        ('Premise', HERE / '241_supp12_preflight_stdout.txt', '241 account, pidfd, owner mount and free space'),
        ('Premise', HERE / '241_stage_r3_stdout.txt', 'Live stage read-back digests'),
        ('Premise', HERE / '241_switch_trial_r3_stdout.txt', 'The signal target and r3 trial launch'),
        ('Premise', HERE / '241_trial_r3_status03_stdout.txt', 'r2 exit and r3 trial exit, mount and three pilot proofs'),
        ('Premise', HERE / 'womd_trial_metrics_r3.json', 'Measured pilot rates'),
        ('Premise', HERE / '241_launch_full_r3_stdout.txt', 'Full launch'),
        ('Premise', HERE / '241_final_r3_stdout.txt', 'Both phase exit codes and NAS and runtime receipt read-back'),
        ('Premise', cert, 'PC copy of the same landing certificate'),
        ('Premise', HERE / 'womd_verified_journal.jsonl', 'All per-file receipt digests'),
        ('Premise', HERE / 'womd_source_manifest.json', 'Source per-file reference'),
        ('Premise', audit, 'Every trial and full classification observation'),
        ('Premise', HERE / 'womd_job_classifications_summary.json', 'Classifications and cap aggregate'),
        ('Premise', HERE / '142_stage_r3_stdout.txt', 'Receiver and recovery binding read-back'),
        ('Premise', HERE / (args.mark + '_stdout.txt'), 'Latest bound Wayformer mark'),
        ('Tool', scan, 'Exact command and receipt scope'),
        ('Tool', HERE / 'validate_womd_r3.py', 'Local validation'),
        ('Tool', HERE / 'fetch_womd_final_r3_241.sh', 'Final read-only source of the raw receipt'),
        ('Tool', HERE / 'womd_owner_mount_241_r3.py', 'Deployed classification and transport source'),
        ('Premise', HERE / 'womd_landing_summary.json', 'Reconciled landing totals and digests'),
        ('Premise', HERE / '142_completed_readback_stdout.txt', 'Supplement 11 verified nuPlan receipts'),
    ]
    report = HERE / 'DELIVERY_CL722_SUPP12_WOMD_LANDING_20261202.md'
    body = f"""# CL722 Supplement 12 WOMD landing and nuPlan release status

Tier 1 - The artifact binds data landing and production receipts for subsequent review.
Action: none

## 1 WOMD landing

The source manifest, NAS landing certificate and per-file receipts agree on **100 shards, 300 files, 486,991 records and 207,770,522,588 B**. The uploader computed the source digest during write and read the NAS file back through the owner SSHFS mount after fsync. The final read-back at {receipts['241_final_r3']['end']} matched the NAS certificate to its 241 runtime copy. The PC certificate has SHA-256 `{bound['certificate_sha256']}` [C08][C09][C10][C11][C19][C20].

The remote certificate is at `{bound['certificate_remote_path']}`. The classification audit and per-file journal accompany the certificate in this directory. [C08][C09][C10][C12]

## 2 Cutover, pilot and guard

The release verified the deployed r3 file hashes. The switch signalled the task-owned r2 trial worker identified by the bound command and PID descriptor. The old trial exited 143. The r3 trial exited 0 for shard 00008 with three matching files and the owner mount intact. Across {pilot['bytes']:,} B, average write throughput was **{pilot['write_MBps']:.2f} MB/s** and read-back throughput was **{pilot['readback_MBps']:.2f} MB/s**. The full run then started at {receipts['241_launch_full_r3']['end']} and exited 0. [C01][C02][C03][C04][C05][C06][C07][C08]

The audit records **{guard['rows']:,} checks**, including {guard['wait_checks']:,} waits and {guard['checks_with_reduction']:,} cap reductions. It has {guard['category_observations'].get('cl739_controller_late',0):,} observations of an allowed late controller. The recorded peaks respect the 48 MiB/s ceiling. [C12][C13][C19]

## 3 nuPlan status under the conditional release

142 retains eleven accepted nuPlan batches. The new receiver and recovery binding were deployed and their digests verified. The bound seed mark at {latest['end']} returned `{state['mode']}`. nuPlan is waiting for the normal-completion gate. [C01][C14][C15][C21]

## 4 Execution evidence

The scope scan records archived remote requests and their receipt times. The evidence table lists the premise and tool files used in this report. [C16][C17][C18]

| Claim | Role | File | Supports |
| --- | --- | --- | --- |
"""
    for i, (role, path, support) in enumerate(artifacts, 1):
        body += f'| C{i:02d} | {role} | [{path.name}](<{path.as_posix()}>) | {support} |\n'
    body += '\n```claims\n'
    for i, (_, path, _) in enumerate(artifacts, 1):
        body += f'C{i:02d} | sha | T5\\{path.relative_to(ROOT)} | {sha(path.read_bytes())}\n'
    body += '```\n'
    save(report, body)
    print(report, sha(report.read_bytes()))


if __name__ == '__main__':
    main()
