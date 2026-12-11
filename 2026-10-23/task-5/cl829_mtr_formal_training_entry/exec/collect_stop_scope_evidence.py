"""Inventory the exact local premises for the write-scope stop; no server operation."""

import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
T5 = HERE.parents[1]
TASK = HERE.parent


def digest(path):
    result = hashlib.sha256()
    with path.open('rb') as handle:
        for block in iter(lambda: handle.read(2**20), b''):
            result.update(block)
    return result.hexdigest()


def main():
    rows = []
    groups = {
        'premise/S1 governing scope': [
            T5 / 'cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md',
            TASK / 'DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md',
            TASK / 'SUPPLEMENT_01_CL829_R2_WOMD_ATTRIBUTION_WRITE_SCOPE.md',
            TASK / 'SUPPLEMENT_02_CL829_R2_READ_SCOPE.md',
            TASK / 'SUPPLEMENT_03_CL829_R2_ACCESS_BLOCK.md',
            TASK / 'SUPPLEMENT_04_CL829_R2_TRAINING_ORDER.md',
            TASK / 'SUPPLEMENT_05_CL829_R2_ENV118_EXCEPTIONS.md',
            HERE / 'records/step0_supplement05_bindings.txt'],
        'premise/S2 first refusal and actual outside writes': [
            HERE / 'STOP_CL829_R2_STEP2_118_ENVIRONMENT.md',
            HERE / 'records/pre_supp05_access/remote.txt',
            HERE / 'records/pre_supp05_access/wire.jsonl',
            HERE / 'records/pre_supp05_access/decoded_scope_retry/trace_a.txt',
            HERE / 'records/pre_supp05_access/decoded_scope_retry/trace_a_r2.txt',
            HERE / 'records/pre_supp05_scope_outcomes.txt',
            HERE / 'records/pre_supp05_scope_diagnostic.txt',
            HERE / 'check_pre_supp05_trace_scope.py',
            HERE / 'diagnose_pre_supp05_scope.py',
            HERE / 'export_pre_supp05_traces.py'],
        'premise/S3 current GPU and CPU snapshots': [
            HERE / 'records/stop_scope_gpu_cleanup_118/remote.txt',
            HERE / 'records/cpu_durable_241_fifth/ssh_log/0001_10.4.42.241/meta.json',
            HERE / 'records/cpu_durable_241_fifth/ssh_log/0001_10.4.42.241/stdout.txt',
            HERE / 'records/cpu_durable_243_fourth/ssh_log/0001_10.4.42.243/meta.json',
            HERE / 'records/cpu_durable_243_fourth/ssh_log/0001_10.4.42.243/stdout.txt',
            HERE / 'records/cpu_timeout_retry_durable_241/request_source.sh',
            HERE / 'records/cpu_timeout_retry_durable_243/request_source.sh',
            HERE / 'read_cl829_gpu_cleanup_118.py',
            HERE / 'read_durable_cpu_progress.py'],
        'premise/S4 limited completed engineering, not scientific acceptance': [
            HERE / 'records/reference_comparison_identical/remote.txt',
            HERE / 'records/reference_comparison_repair_resume/remote.txt',
            HERE / 'records/real_smoke_checkpoint_pc_readback_r2.txt',
            HERE / 'records/reference_smoke_scope_outcomes_r3.txt',
            HERE / 'records/supplement05_smoke_data_scope.txt',
            HERE / 'records/formal_drafts_v2_checks.txt',
            HERE / 'formal_drafts_v2/DRAFT_MANIFEST.json',
            HERE / 'entry_r3/entry_derivation.json'],
        'premise/S5 request inventory limits': [
            HERE / 'scan_cl829_scope_records.py',
            HERE / 'records/scope_request_scan_cl829.json'],
        'context': [HERE / 'PC_ARCHIVE_PLAN_CL829.md', HERE / 'CLUSTER_CACHE_PLAN_CL829.md'],
        'incidental-closure': [HERE / 'records/reference_smoke_cli_retry_reason.md',
                               HERE / 'records/reference_scope_parser_retry_reason.md',
                               HERE / 'records/pc_archive_link_retry_reason.md'],
    }
    for role, paths in groups.items():
        for path in paths:
            row = {'path': str(path.relative_to(T5)), 'role': role, 'exists': path.is_file()}
            if row['exists']:
                row.update(bytes=path.stat().st_size, sha256=digest(path))
            rows.append(row)
            print('STOP_PREMISE', json.dumps(row, sort_keys=True))
    selected = {}
    for role in ('context', 'incidental-closure'):
        selected[role] = min((row for row in rows if row['role'] == role and row['exists']),
                             key=lambda row: row['sha256'])['path']
    result = {'premises': rows, 'fixed_rule_readback': selected,
              'expected_but_absent': [row['path'] for row in rows if not row['exists']],
              'coverage': 'Exact local stop premises plus separately retained request inventory; not a complete Codex transcript export.'}
    target = HERE / 'records/stop_scope_evidence_index.json'
    with target.open('x', encoding='utf-8') as handle:
        json.dump(result, handle, sort_keys=True, indent=2)
        handle.write('\n')
    print('STOP_PREMISE_INDEX', json.dumps({'path': str(target), 'sha256': digest(target),
                                           'expected_but_absent': result['expected_but_absent'],
                                           'fixed_rule_readback': selected}, sort_keys=True))


if __name__ == '__main__':
    main()
