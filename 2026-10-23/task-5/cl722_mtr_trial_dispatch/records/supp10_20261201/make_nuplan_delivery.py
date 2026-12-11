"""Render the 142 landing delivery from the validated terminal receipts."""

import argparse
import hashlib
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
TASK = HERE.parents[1]
OLDER = HERE.parent / 'supp08_09_20261201'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser()
    p.add_argument('readback')
    args = p.parse_args()
    assert re.fullmatch(r'142_[a-z0-9_]+', args.readback)
    status_path = HERE / 'nuplan_142_landing_summary.json'
    summary = json.loads(status_path.read_bytes())
    proof = HERE / f'{args.readback}_stdout.txt'
    table = HERE / 'nuplan_final_142_paths.tsv'
    journal = HERE / 'nuplan_continuation_events.jsonl'
    assert sha(proof) == summary['destination_receipt_sha256'] and sha(table) == summary['path_table_sha256']
    assert sha(journal) == summary['event_log_sha256'] and summary['files'] == 60
    paths = [TASK / 'SUPPLEMENT_10_CL722_RELAY_REBIND_AND_WOMD_PHASE2.md', HERE / 'ACCEPTANCE_RELAY.md',
             OLDER / 'relay_pc_08_candidate.py', OLDER / 'relay_receipt_142_candidate.py',
             HERE / '142_receiver_stage_stdout.txt', HERE / 'nuplan_01_launch.json', HERE / 'nuplan_02_launch.json',
             HERE / '142_rebind_after_vpn_stdout.txt', status_path, table, journal, proof,
             HERE.parent / 'supp07_20261201' / '243_r2_stdout.txt', HERE / '142_receive_diag02_stdout.txt']
    delta = summary['maximum_active_guard_change']
    peak = 'n/a' if delta is None else f'{delta:+.2%}'
    modes = ', '.join(summary['guard_modes'])
    text = f'''# CL722 Supplement 10. nuPlan training input landed on 142

Tier 1 - the completed path manifest binds the files used by the later training dispatch.
Action: none

## 1 Landing and paths

The 142 end readback confirmed **20 batches and 60 files**, totaling **{summary['bytes']:,} B**. The certificate's sizes and SHA-256 values agree with the bound 243 source for each file. The first eight batches use their original verified destinations. Batches 0009–0020 use their physical completion-receipt paths below `relay_supp08_v1`. CL829 can take the absolute paths, byte counts and SHA-256 values from [the 60-file table](records/supp10_20261201/nuplan_final_142_paths.tsv). The controller's terminal receipt is dated {summary['last_receipt_time']}. [C01][C09][C10][C11][C12][C13]

## 2 Prefix, interruption and guard

The rebound controller checked the 22 retained 0009 ranges on both hosts, **{summary['retained_prefix_bytes']:,} B**. The first run encountered a short stream and later disappeared during the network interruption. The 142 readback showed four retained new-range receipts. The verified replacement launcher used the same bound code and the same durable event log after the user restored VPN access. The continuation saved each full-file result and preserved the previous receiver objects. Across both launchers the controller logged {summary['transport_retries']} transport retries and {summary['whole_file_retries']} whole-file retries. [C01][C05][C06][C07][C08][C09][C11][C14]

The controller used the 12 MiB/s ceiling. There were {summary['active_guard_windows']:,} measured active guard windows, with peak relative change {peak}. The receiver observed {modes}. The event ledger records any cap changes and the assembly/readback guard observations. [C01][C03][C04][C09][C11]

## 3 Premises and scope

- Premise for §1: the 243 manifest readback, 142 final certificate readback, per-file path join, and the terminal controller marker. The readback compares file metadata and actual completion digests. [C09][C10][C11][C12][C13]
- Premise for §2: the release, stage digest match, two process receipts, post-VPN preflight, and the exact continuation ledger. [C01][C05][C06][C07][C08][C11][C14]
- Tooling: the bound acceptance plan, controller and receiver. Scope review covered the executed stage, local launchers, limited job/process observations, and the validated data writes beneath the continuation root. The later CL829 training entry is a separate dispatch. [C01][C02][C03][C04][C05][C06][C07][C12]
'''
    claims = '\n'.join(f'C{i:02d} | sha | T5\\{x.relative_to(ROOT)} | {sha(x)}' for i, x in enumerate(paths, 1))
    report = TASK / 'DELIVERY_CL722_SUPP10_NUPLAN_142_20261201.md'
    with report.open('x', encoding='utf-8', newline='\n') as out:
        out.write(text + '\n```claims\n' + claims + '\n```\n')
    print(report, sha(report))


if __name__ == '__main__':
    main()
