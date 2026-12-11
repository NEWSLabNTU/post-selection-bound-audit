"""Preserve local recovery evidence and raw runtime-resource candidates for handover."""

import difflib
import hashlib
import json
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    records = HERE / 'records'
    for before, after, name in [
        ('inventory_recovery_traces.py', 'inventory_recovery_traces_r2.py', 'scope_recovery_inventory_repair.diff'),
        ('supervise_smoke_118_supp05.py', 'supervise_scope_validation_118.py', 'scope_recovery_supervisor.diff'),
    ]:
        text = ''.join(difflib.unified_diff((HERE / before).read_text(encoding='utf-8').splitlines(True),
                                          (HERE / after).read_text(encoding='utf-8').splitlines(True),
                                          fromfile=before, tofile=after))
        with (records / name).open('x', encoding='utf-8') as handle:
            handle.write(text)
    history = json.loads((records / 'recovery_trace_inventory_r2.json').read_bytes())
    resources = []
    for row in history['invocations']:
        calls = {item['line']: item for item in row['analysis']['outside_success']
                 if item['path'].startswith('/dev/shm/')}
        if calls:
            resources.append({'invocation': row['invocation'], 'trace_sha256': row['trace_sha256'],
                              'namespace_calls': list(calls.values())})
    resource_file = records / 'scope_recovery_ipc_evidence.json'
    with resource_file.open('x', encoding='utf-8') as handle:
        json.dump({'historical_invocations_with_named_ipc': resources,
                   'observed_namespace_syscall_lines': sum(len(row['namespace_calls']) for row in resources),
                   'disposition': 'HOLD. No IPC, procfs or additional device allow rule was added.',
                   'candidate_status': 'NOT_READY_FOR_TARGET_EXECUTION'}, handle, sort_keys=True, indent=2)
        handle.write('\n')
    print('RECOVERY_IPC_EVIDENCE', json.dumps({'invocations': len(resources),
          'namespace_syscall_lines': sum(len(row['namespace_calls']) for row in resources),
          'sha256': sha(resource_file), 'candidate_status': 'NOT_READY_FOR_TARGET_EXECUTION'}, sort_keys=True))
    paths = [HERE / name for name in (
        'RECOVERY_ACCEPTANCE_PLAN_CL829.md', 'recovery_scope_guard.py', 'recovery_scope_child_probe.py',
        'check_recovery_trace.py', 'prepare_scope_recovery.py', 'supervise_scope_validation_118.py',
        'run_scope_validation_118_candidate.py', 'inventory_recovery_traces.py', 'inventory_recovery_traces_r2.py',
        'test_scope_recovery_local.py', 'test_recovery_inventory_cases.py')]
    paths += [records / name for name in (
        'step0_scope_recovery.txt', 'scope_recovery_preparation_v1.txt', 'scope_recovery_request_render_v1.txt',
        'scope_recovery_local_tests_v1.txt', 'scope_recovery_trace_inventory_v1.txt',
        'scope_recovery_inventory_diagnostic.txt', 'scope_recovery_inventory_repair_reason.md',
        'scope_recovery_inventory_negative_cases.txt', 'scope_recovery_trace_inventory_r2.txt',
        'recovery_trace_inventory_r2.json', 'scope_recovery_history_candidates_raw.txt',
        'scope_recovery_ipc_evidence.json', 'scope_recovery_inventory_repair.diff', 'scope_recovery_supervisor.diff')]
    paths += sorted((HERE / 'prepared_recovery_v1').iterdir())
    inventory = []
    for path in paths:
        row = {'path': str(path.relative_to(HERE)), 'bytes': path.stat().st_size, 'sha256': sha(path),
               'role': 'premise' if path.parent == records or path.suffix in ('.json', '.md') else 'tooling'}
        inventory.append(row)
        print('RECOVERY_DELIVERY_ARTIFACT', json.dumps(row, sort_keys=True))
    target = records / 'recovery_delivery_index.json'
    with target.open('x', encoding='utf-8') as handle:
        json.dump({'artifacts': inventory, 'unread_or_unverified': ['Target kernel support and CUDA execution',
                   'Any old external-directory content', 'Live runtime IPC or thread-name side effects',
                   'New formal training or clustering results'],
                   'scope': 'Own saved local evidence and prepared candidate; no remote action'},
                  handle, sort_keys=True, indent=2)
        handle.write('\n')
    print('RECOVERY_DELIVERY_INDEX', str(target), sha(target))


if __name__ == '__main__':
    main()
