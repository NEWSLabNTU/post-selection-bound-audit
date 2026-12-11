"""Inventory all retained failed/retry/success GPU invocations without reclassifying history."""

import hashlib
import json
import re
from pathlib import Path

from check_recovery_trace import examine


HERE = Path(__file__).resolve().parent
ROWS = [
    ('smoke_118_segment-a', 'pre_supp05_access/decoded_scope_retry/trace_a.txt', '8f7db01e95e8f16c8d03cdf988ef0eca6d87ed41bf82b2f02b3632d07ed70987', 2),
    ('smoke_118_segment-a-r2', 'pre_supp05_access/decoded_scope_retry/trace_a_r2.txt', '7836a4a390a62bb214f2f8c59c1b2dc97b01e61268b055c7c072095fb4ffaac0', 9),
    ('supplement05_smoke_segment', 'supplement05_decoded_traces/trace_a_supp05.txt', 'ed30d2b8cdd5190b21530737562a2fe7d658da93d62373762e6fc1f5b0a95470', 0),
    ('supplement05_resume_segment', 'supplement05_decoded_traces/trace_b_supp05.txt', 'd8ac7774521e483043922db51b1881cec55ba2502ff61a318fda3b7c0f5da66f', 0),
    ('reference_smoke_a', 'reference_smoke_access_r2/decoded_scope_retry/reference_smoke_a_trace.txt', '80e86209f1307b5d88f0dabab73fa6958025a936e3cd0b2f271340d64ade3276', 2),
    ('reference_smoke_a_r2', 'reference_smoke_access_r2/decoded_scope_retry/reference_smoke_a_r2_trace.txt', '683ac402aeba92f4b637cd76becdbf4d32427ed2b250c3712b585772b8203a5e', 0),
    ('reference_smoke_b_r2', 'reference_smoke_access_r2/decoded_scope_retry/reference_smoke_b_r2_trace.txt', '435fb58649f6ad9305d80750b2c50f8a365d39a261f3b669c268bc0ce0d15125', 0),
    ('reference_smoke_c_r2', 'reference_smoke_access_r2/decoded_scope_retry/reference_smoke_c_r2_trace.txt', 'be7cc7913d67ca60ecf0a09cbdce102f901a93c7173e93e471863aecbeb97e50', 4),
    ('reference_smoke_c_r3', 'reference_smoke_access_r2/decoded_scope_retry/reference_smoke_c_r3_trace.txt', '2304275c9690851105596fa6de6297dfe4ce21ceca4ca434b0054c3019a58e12', 0),
]


def inventory(rows, discovered):
    identifiers = [row[0] for row in rows]
    if len(identifiers) != len(set(identifiers)) or set(identifiers) != set(discovered):
        raise ValueError('Retained GPU invocation list is missing, duplicated or unmapped')
    result = []
    for label, relative, expected, expected_status in rows:
        path = HERE / 'records' / relative
        raw = path.read_bytes()
        actual = hashlib.sha256(raw).hexdigest()
        if actual != expected:
            raise ValueError('Historical trace identity differs: ' + label)
        log = HERE / 'records' / label / 'remote.txt'
        text = log.read_text(encoding='utf-8')
        observations = []
        for line in text.splitlines():
            value = line.removeprefix('REFERENCE_SMOKE_EXIT ')
            if value.startswith('{'):
                item = json.loads(value)
                if 'gpu_compute_after' in item and isinstance(item.get('status'), int):
                    observations.append(item)
        if len(observations) != 1 or observations[0]['status'] != expected_status:
            raise ValueError('Saved invocation exit differs: ' + label)
        detail = examine(raw, ['/home/thsxw/mtr_formal_118', '/home/thsxw/labdrive_home/mtr_formal'],
                         ['/home/thsxw/labdrive_home/cl820_sample1024/0.h5'], require_process_tree=False)
        row = {'invocation': label, 'trace_path': str(path), 'trace_sha256': actual, 'bytes': len(raw),
               'expected_child_status_from_retained_record': expected_status, 'child_exit': observations[0],
               'wrapper_ssh_exit': re.findall(r'^SSH_EXIT=(.+)$', text, re.MULTILINE),
               'source_record_sha256': hashlib.sha256(log.read_bytes()).hexdigest(),
               'historical_process_tree_proven': False, 'historical_trace_selector': '%file only',
               'analysis': detail}
        result.append(row)
        print('RECOVERY_HISTORY_TRACE', json.dumps({'invocation': label, 'sha256': actual,
              'bytes': len(raw), 'child_status': expected_status, 'pids': detail['pids'],
              'successful_outside': len(detail['outside_success']), 'unparsed': len(detail['unparsed']),
              'forbidden_calls': len(detail['forbidden_calls']), 'process_tree_proven': False}, sort_keys=True))
    return result


def main():
    records = HERE / 'records'
    discovered = []
    for path in sorted(records.glob('*/remote.txt')):
        text = path.read_text(encoding='utf-8')
        if re.search(r'^INPUT_SCRIPT=supervise_\w+\.py SHA256=', text, re.MULTILINE):
            discovered.append(path.parent.name)
    rows = inventory(ROWS, discovered)
    target = records / 'recovery_trace_inventory_v1.json'
    with target.open('x', encoding='utf-8') as handle:
        json.dump({'invocations': rows, 'discovered_invocations': discovered,
                   'historical_scope_pass': False,
                   'limits': ['Old %file traces do not prove a complete parent-child tree.',
                              'Unparsed calls and missing exit/footer evidence remain visible.',
                              'New-run strict checker does not replace the preserved first failure.']},
                  handle, sort_keys=True, indent=2)
        handle.write('\n')
    print('RECOVERY_HISTORY_INVENTORY', json.dumps({'traces': len(rows), 'path': str(target),
          'sha256': hashlib.sha256(target.read_bytes()).hexdigest(), 'historical_scope_pass': False}, sort_keys=True))


if __name__ == '__main__':
    main()
