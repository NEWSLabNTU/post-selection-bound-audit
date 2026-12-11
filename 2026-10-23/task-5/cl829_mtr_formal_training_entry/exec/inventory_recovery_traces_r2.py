"""One diagnosed discovery repair on the same retained local invocation records."""

import hashlib
import json
import re

from inventory_recovery_traces import HERE, ROWS, inventory


def main():
    records = HERE / 'records'
    discovered = []
    for path in sorted(records.glob('*/remote.txt')):
        text = path.read_text(encoding='utf-8')
        named = bool(re.search(r'^INPUT_SCRIPT=supervise_\w+\.py SHA256=', text, re.MULTILINE))
        marked = 'CL829_SMOKE_SEGMENT_EXIT' in text or 'REFERENCE_SMOKE_EXIT ' in text
        if named or marked:
            discovered.append(path.parent.name)
    rows = inventory(ROWS, discovered)
    target = records / 'recovery_trace_inventory_r2.json'
    with target.open('x', encoding='utf-8') as handle:
        json.dump({'invocations': rows, 'discovered_invocations': discovered,
                   'historical_scope_pass': False,
                   'discovery': 'supervisor input filename OR retained supervisor exit marker',
                   'limits': ['Old %file traces do not prove a complete parent-child tree.',
                              'Unparsed calls and missing exit/footer evidence remain visible.',
                              'New-run strict checker does not replace the preserved first failure.']},
                  handle, sort_keys=True, indent=2)
        handle.write('\n')
    print('RECOVERY_HISTORY_INVENTORY', json.dumps({'traces': len(rows), 'path': str(target),
          'sha256': hashlib.sha256(target.read_bytes()).hexdigest(), 'historical_scope_pass': False}, sort_keys=True))


if __name__ == '__main__':
    main()
