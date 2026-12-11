"""Audit the CL799 Codex tool projection and the original SSH receipts."""

import hashlib
import json
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parent
T5 = ROOT.parents[2]
RECORDS = ROOT / 'records'
LOG = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log'
SSH_RECORD = re.compile(r'^\[ssh_log\] #(\d+) host=(10\.4\.42\.(?:241|243)) rc=(.+)$', re.MULTILINE)
DELETION = re.compile(r'(?:^|[\n|;&])\s*(?:Remove-Item\b|rm\s|rmdir\s|unlink\s|del\s)', re.IGNORECASE)
REMOTE_WRITERS = {
    3421: '243 selection root, qualification receipts, window lists',
    3442: '243 synthetic cache-tool subdirectory and fixture',
    3502: '241 ledger root, input window lists and membership proof',
    3503: '243 cache root, derived routing inputs, cache and archive',
    3515: '241 cache ingestion, pair worker, ledgers and numerical checks',
}


def sha(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def scan_tool_items(path):
    data = json.loads(path.read_bytes())
    commands, edits, operations = 0, 0, 0
    deletions = []
    print('CODEX_SOURCE', json.dumps({'thread': data['thread_id'], 'turns': [t['id'] for t in data['turns']]}, sort_keys=True))
    for turn in data['turns']:
        for row in turn['items']:
            kind = row['type']
            operations += 1
            if kind == 'commandExecution':
                commands += 1
                if DELETION.search(row.get('command', '')):
                    deletions.append(row['id'])
            if kind == 'fileChange':
                edits += 1
                for change in row.get('changes', []):
                    if change.get('kind') == 'delete':
                        deletions.append(row['id'])
    print('CODEX_COUNTS', json.dumps(dict(items=operations, commands=commands, file_changes=edits,
                                         deletion_matches=deletions), sort_keys=True))
    require(not deletions, 'unexpected destructive operation in CL799 tools')


def scan_ssh_receipts():
    receipts = {}
    for path in RECORDS.glob('*.wrapper.stdout.txt'):
        matches = list(SSH_RECORD.finditer(path.read_text(encoding='utf-8', errors='replace')))
        require(len(matches) <= 1, f'ambiguous wrapper receipt in {path.name}')
        for match in matches:
            number, host, printed_rc = match.groups()
            key = int(number), host
            raw_root = LOG / f'{int(number):04d}_{host}'
            meta = json.loads((raw_root / 'meta.json').read_bytes())
            require((meta['n'], meta['host'], str(meta['rc'])) == (int(number), host, printed_rc) and
                    sha(raw_root / 'stdout.txt') == meta['stdout_sha256'] and
                    sha(raw_root / 'stderr.txt') == meta['stderr_sha256'], f'raw receipt differs: {number}')
            if key in receipts:
                require(receipts[key] == meta, f'duplicate receipt disagrees: {number}')
            receipts[key] = meta
    require(REMOTE_WRITERS.keys() <= {key[0] for key in receipts}, 'a CL799 remote write receipt is missing')
    for (number, host), meta in sorted(receipts.items()):
        writes = REMOTE_WRITERS.get(number)
        data = dict(receipt=number, host=host, rc=meta['rc'], request_sha256=meta['request_sha256'],
                    mode='write only to CL799' if writes else 'read-only', scope=writes)
        print('SSH_SCOPE', json.dumps(data, sort_keys=True))
    transfer = json.loads((RECORDS / 'cache_archive_transfer.meta.json').read_bytes())
    require(transfer['rc'] == 0, 'cache transfer receipt differs')
    print('ARCHIVE_SCOPE', json.dumps(dict(source=transfer['argv'][-2], destination=transfer['argv'][-1],
                                          bytes=transfer['archive_bytes'], sha256=transfer['archive_sha256']), sort_keys=True))
    print('SCOPE_SCAN_PASS', json.dumps(dict(ssh_receipts=len(receipts), ssh_writes=len(REMOTE_WRITERS),
                                            scp_writes=1), sort_keys=True))


if __name__ == '__main__':
    scan_tool_items(Path(sys.argv[1]).resolve(strict=True))
    scan_ssh_receipts()
