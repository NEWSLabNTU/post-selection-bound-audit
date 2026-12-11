"""Write the final landing delivery from the validated receipt population."""

import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
RECORDS = HERE.parent


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    summary_path = HERE / 'nuplan_final_summary.json'
    summary = json.loads(summary_path.read_bytes())
    assert summary['verified_batches'] == 20 and summary['verified_files'] == 60
    assert summary['guard_modes'] == ['normal_completion']
    launch = json.loads((HERE / 'nuplan_r5_launch.json').read_bytes())
    artifacts = [
        (summary_path, 'Final reconciled file and batch counts'),
        (HERE / 'nuplan_final_142_paths.tsv', 'The sixty physical paths and source digests for CL829'),
        (HERE / '142_final_r4_stdout.txt', 'Final 142 completion certificate and file metadata read-back'),
        (RECORDS / 'supp07_20261201/243_r2_stdout.txt', 'Original 243 source manifests'),
        (HERE / 'relay_resume_r5_events.jsonl', 'Final accepted batches, receiver identity and terminal marker'),
        (HERE / 'nuplan_r5_launch.json', 'Successful final launch identity'),
        (HERE / 'cache_reuse_record.json', '128 MiB source cache copied and SHA-256 compared on reconnect'),
        (RECORDS / 'supp12_spooled_r5_20261202/PROPOSAL_CL722_R5_SPOOLED_RELAY.md', 'r5 cached transport and bounded receiver entry'),
        (HERE / 'relay_pc_r5.py', 'Executed local controller'),
        (HERE / 'relay_receipt_142_r4.py', 'Bound remote receiver'),
        (RECORDS / 'supp12_spooled_r5_20261202/relay_resume_r5_events.jsonl', 'First r5 transfer receipts and retries'),
        (RECORDS / 'supp12_spooled_r5_20261202/nuplan_r5.stderr.txt', 'First r5 interrupted receiver timeout'),
        (RECORDS / 'supp12_fast_20261202/142_r5_evening_reconnect_stdout.txt', '49 existing ranges and quiet 142 before the final restart'),
        (RECORDS / 'supp12_fast_20261202/243_r5_evening_reconnect_stdout.txt', '243 source identity and quiet sender before restart'),
        (ROOT / 'cl858_handoff_wayformer_review_4/gate_cl722_s11/SUPPLEMENT_12_CL722_R3_RELEASE.md', 'Original scope, source population and normal-completion gate'),
        (RECORDS / 'supp12_fast_20261202/PROPOSAL_CL722_NUPLAN_32MIB_R4.md', 'Bound 32 MiB/s r4 speed proposal'),
        (RECORDS / 'supp11_20261201/142_supp12_requested_resume_mark_stdout.txt', 'Bound Wayformer normal completion before any data continuation'),
        (HERE / 'validate_landing.py', 'Source, completion receipt and physical-path reconciliation'),
        (HERE / 'command_scope.txt', 'Execution record and residual evidence scope'),
    ]
    first = RECORDS / 'supp12_fast_20261202'
    generations = [('r3',RECORDS/'supp11_20261201/relay_resume_r3_events.jsonl'),
                   ('r4-first',first/'relay_resume_r4_events.jsonl'),
                   ('r4-reconnect',RECORDS/'supp12_fast_reconnect_20261202/relay_resume_r4_events.jsonl'),
                   ('r4-retry',RECORDS/'supp12_fast_batch17_retry_20261202/relay_resume_r4_events.jsonl')]
    for role, path in generations:
        artifacts.append((path, role + ' historical continuation ledger'))
    scope = ['Codex CL722 nuPlan continuation execution scope',
             'Bound original source products, range objects and completion receipts on 243 and 142.',
             'The existing SSH and host-key bindings were used by the released r3, r4 and r5 controllers.',
             'Supplement 12 staged the receiver and allowed continuation after bound normal completion.',
             'User approved the 32 MiB/s r4 entries, the named orphan receiver terminations, and the r5 local controller.',
             'The final reconnect used an identical r5 source and launcher, new PC logs and the verified 128 MiB local cache.',
             'The attempted local hardlink returned WinError 5. Exclusive byte copying preserved the cache and its SHA-256.',
             'Newly created working cache files were released by r5 only after matching destination range acceptance.',
             'Every final path below is taken from a 142 completion receipt and reconciled with the source certificate.']
    for name in ('supp11_20261201','supp12_fast_20261202','supp12_fast_reconnect_20261202',
                 'supp12_fast_batch17_retry_20261202','supp12_spooled_r5_20261202',HERE.name):
        for path in sorted((RECORDS / name).glob('*_request.txt')):
            if name == 'supp11_20261201' and not ('supp12' in path.name or 'r3' in path.name or 'requested_resume' in path.name):
                continue
            scope.append(f'{path.relative_to(ROOT)} | lines 1-{len(path.read_bytes().splitlines())} | SHA-256 {sha(path)}')
    with (HERE / 'command_scope.txt').open('x',encoding='utf8',newline='\n') as stream:
        stream.write('\n'.join(scope) + '\n')
    report = HERE / 'DELIVERY_CL722_NUPLAN_142_COMPLETE_20261202.md'
    text = f'''# CL722 nuPlan training-input landing on 142

Tier 1 - The verified physical-path table binds a later training dispatch to the certified source products.
Action: none

## Landing

At {summary['terminal_readback']}, 142 read-back confirmed **20 batches and 60 files**, totaling **{summary['bytes']:,} B**. All file sizes and SHA-256 digests agree with the original 243 certificates. The path table gives each actual 142 path, byte count, file digest, batch receipt digest and receipt time for CL829 [C01][C02][C03][C04][C05][C18].

## Continuation and recovery

The bound third Wayformer seed's normal completion preceded the r3 continuation. r3 accepted batch 0012. r4 accepted batches 0013–0016 with the user-cleared 32 MiB/s ceiling. Repeated short streams, timeouts and orphaned receivers interrupted batch 0017. The historical ledgers and first r5 error retain those failures [C11][C12][C15][C16][C17][C20][C21][C22][C23].

The user-cleared r5 controller cached a complete source range locally before sending it to 142 and bounded its remote calls. After another disconnection, the first r5 run exited with its 128 MiB cache intact. Both endpoints were quiet before the identical controller resumed at {launch['started']}. The cache was copied and its SHA-256 compared. The attempted local hardlink had returned WinError 5, and exclusive byte copying succeeded. Previously certified ranges and old partial receiver objects were preserved [C06][C07][C08][C09][C10][C12][C13][C14][C19].

The final run accepted batches 0017–0020. Source-to-PC and PC-to-142 transport was serial in r5. The configured ceiling remained **32 MiB/s**. The r4/r5 ledgers together contain {summary['range_receipts_combined']:,} accepted range receipts, {summary['verification_windows_combined']:,} assembly/read-back windows and {summary['transport_retries_combined']} transport retry events. The receiver recorded normal-completion mode for those verification windows [C01][C05][C09][C10][C11][C21][C22][C23].

## Evidence scope

The final read-back inspected completion certificates, physical file identities and sizes. Actual range and whole-file digests were computed by the transfer/assembly/read-back entries and matched the original source digests. The final local join compares all sixty entries across the source manifest, receiver certificates and terminal controller ledger. The archived requests and historical ledgers retain process observations, authorized signal targets and intermediate failures [C02][C03][C04][C05][C18][C19].

| Claim | Artifact | Supports |
| --- | --- | --- |
'''
    for i,(path,description) in enumerate(artifacts,1):
        text += f'| C{i:02d} | [{path.name}](<{path.as_posix()}>) | {description} [C{i:02d}] |\n'
    text += '\n```claims\n'
    for i,(path,_) in enumerate(artifacts,1):
        text += f'C{i:02d} | sha | T5\\{path.relative_to(ROOT)} | {sha(path)}\n'
    text += '```\n'
    with report.open('x',encoding='utf8',newline='\n') as stream:
        stream.write(text)
    print(report,sha(report))


if __name__ == '__main__':
    main()
