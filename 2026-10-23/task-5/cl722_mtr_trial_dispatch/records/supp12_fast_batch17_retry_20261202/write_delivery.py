"""Write the verified nuPlan delivery using the final certificate reconciliation."""

import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OLDER = HERE.parent / 'supp11_20261201'
FAST = HERE.parent / 'supp12_fast_20261202'
RELEASE = ROOT / 'cl858_handoff_wayformer_review_4/gate_cl722_s11/SUPPLEMENT_12_CL722_R3_RELEASE.md'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def main():
    summary = load(HERE / 'nuplan_final_summary.json')
    assert (summary['verified_batches'], summary['verified_files']) == (20, 60)
    assert summary['guard_modes_r4'] == ['normal_completion']
    old = load(OLDER / 'nuplan_r3_launch.json')
    first = load(FAST / 'nuplan_r4_launch.json')
    reconnect = HERE.parent / 'supp12_fast_reconnect_20261202'
    second = load(reconnect / 'nuplan_r4_launch.json')
    third = load(HERE / 'nuplan_r4_launch.json')
    assert third['controller_sha256'] == second['controller_sha256']
    assert first['controller_sha256'] == second['controller_sha256']
    cutover = load(FAST / 'r3_boundary_stop.json')
    assert cutover['last_verified_batch'] == 'train-s02-batch-0012'
    artifacts = [
        (RELEASE, 'Governing data scope and normal-completion rule'),
        (OLDER / '142_supp12_requested_resume_mark_stdout.txt', 'Bound normal-completion observation'),
        (OLDER / 'nuplan_r3_launch.json', 'r3 deployment-bound launch'),
        (OLDER / 'relay_resume_r3_events.jsonl', 'Batch 0012 receipt and prior batch reconciliation'),
        (FAST / 'PROPOSAL_CL722_NUPLAN_32MIB_R4.md', 'Approved r4 bound entries and speed ceiling'),
        (FAST / '142_stage_r4_stdout.txt', 'Deployed receiver bytes'),
        (FAST / 'r3_boundary_stop.json', 'r3 controller exit at the verified boundary'),
        (FAST / '142_r3_quiet_before_r4_stdout.txt', 'No old receiver at cutover'),
        (FAST / 'nuplan_r4_launch.json', 'First r4 launch'),
        (FAST / 'relay_resume_r4_events.jsonl', 'Batch 0013 receipt and two 0014 transport retries'),
        (FAST / '142_r4_reconnect_stdout.txt', 'Retained range receipts on 142'),
        (FAST / '243_r4_reconnect_stdout.txt', 'Original 243 certificate and sender status'),
        (FAST / '142_orphan_r4_end_stdout.txt', 'Identity-checked orphan exit'),
        (reconnect / 'nuplan_r4_launch.json', 'Identical r4 controller after reconnect'),
        (HERE / 'relay_resume_r4_events.jsonl', 'Post-reconnect ranges, per-window evidence and terminal event'),
        (HERE / '142_final_r4_stdout.txt', 'Read-back of all paths, sizes and completion digests'),
        (HERE.parent / 'supp07_20261201/243_r2_stdout.txt', 'Original source certificates'),
        (HERE / 'nuplan_final_142_paths.tsv', 'The 60 entry paths for CL829'),
        (HERE / 'nuplan_final_summary.json', 'Validated totals and observations'),
        (HERE / 'validate_landing.py', 'Local reconciliation tool'),
        (reconnect / 'relay_resume_r4_events.jsonl', 'Completion of batches 0014-0016 and batch 0017 retries'),
        (reconnect / 'nuplan_r4.stderr.txt', 'Batch 0017 sender timeout and receiver short stream'),
        (HERE / 'STOP_CL722_NUPLAN_BATCH17_RETRY_LIMIT_20261202.md', 'Batch 0017 stop and saved ranges'),
        (HERE / 'nuplan_r4_launch.json', 'Owner-released continuation of batch 0017'),
        (FAST / '142_batch17_release_preflight_stdout.txt', 'Receiver quiet and 47 existing range receipts'),
        (FAST / '243_batch17_release_preflight_stdout.txt', 'No stale sender at owner-released restart'),
    ]
    report = HERE / 'DELIVERY_CL722_NUPLAN_142_R4_20261202.md'
    content = f'''# CL722 nuPlan train-s02 landing on 142

Tier 1 - The path table binds this delivery to accepted source and destination certificates.
Action: none

## Landing

The final 142 read-back at {summary['terminal_readback']} verified **20 batches and 60 files**, totaling **{summary['bytes']:,} B**. Each file's size and SHA-256 match the 243 source certificate. The [142 path table](nuplan_final_142_paths.tsv) provides actual paths, byte counts, digests and the per-batch receipt identity for CL829 [C15][C16][C17][C18][C19][C20].

## Continuation and switch

The third Wayformer seed's bound normal completion was verified. r3 started at {old['started']} and accepted batch 0012 from its 115 retained ranges. The r3 controller exited during the verified inter-batch interval, and 142 showed the old receiver absent before r4 launched at {first['started']} [C01][C02][C03][C04][C05][C06][C07][C08][C09].

The first r4 launch accepted batch 0013. During batch 0014 a connection interruption triggered two logged transport retries. The old Windows controller disappeared, 243 had no old sender, and 142 retained 32 certified ranges totaling 4,294,967,296 B. A receiver held the operation lock while blocked on its input pipe. After the user's explicit clearance, the exact orphan was identified and terminated. The same r4 executable started in a new local record directory at {second['started']}. It reused the retained chunks and accepted batches 0014–0016 [C10][C11][C12][C13][C14][C21].

Batch 0017 exhausted three retries after retaining 47 certified ranges. The user cleared a new run of the identical r4 controller, launched at {third['started']} after confirming both endpoints were quiet. It reused the 0017 ranges and accepted batches 0017–0020 [C15][C21][C22][C23][C24][C25][C26].

r4 used a shared 32 MiB/s upper bound for the single stream, assembly and read-back. The successful range transfers averaged {summary['average_transfer_mib_s']:.2f} MiB/s over {summary['range_receipts_r4']:,} range receipts. The three r4 ledgers contain {summary['verification_windows_r4']:,} verification windows in normal-completion mode [C10][C15][C19][C21].

## Premises and execution records

| Claim | Input | Supports |
| --- | --- | --- |
'''
    for number, (path, reason) in enumerate(artifacts, 1):
        content += f'| C{number:02d} | [{path.name}](<{path.as_posix()}>) | {reason} [C{number:02d}] |\n'
    content += '\n```claims\n'
    for number, (path, _) in enumerate(artifacts, 1):
        content += f'C{number:02d} | sha | T5\\{path.relative_to(ROOT)} | {sha(path)}\n'
    content += '```\n'
    with report.open('x', encoding='utf-8', newline='\n') as stream:
        stream.write(content)
    print(report, sha(report))


if __name__ == '__main__':
    main()
