"""Verify a nested recovery supplement against its adjacent receipt and exact bindings."""

import hashlib
import re
from pathlib import Path, PureWindowsPath


T5 = Path(__file__).resolve().parents[2]
DOCUMENT = T5 / 'cl858_handoff_wayformer_review_4/gate_cl829_scope/SUPPLEMENT_CL829_WRITE_SCOPE_RECOVERY.md'
RECEIPT = DOCUMENT.with_name('CLAIMS_SUPPLEMENT_CL829_WRITE_SCOPE_RECOVERY.txt')
EXPECTED = '2c2ee158faee4a880092000789e474323dcdf9ffe2be9e528056f3ee6127bfd0'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    observed = sha(DOCUMENT)
    print('RECOVERY_DOCUMENT', observed, 'EXPECTED', EXPECTED)
    lines = RECEIPT.read_text(encoding='utf-8-sig').splitlines()
    recorded = [line.partition(': ')[2] for line in lines if line.startswith('draft sha256 after fill: ')]
    print('RECOVERY_RECEIPT', recorded, 'EXPECTED', [EXPECTED], 'LAST_LINE', lines[-1:])
    if observed != EXPECTED or recorded != [observed] or lines[-1:] != ['RESULT: PASS']:
        raise ValueError('Received recovery identity or receipt differs')
    body = DOCUMENT.read_text(encoding='utf-8-sig').split('```claims\n', 1)[1].split('\n```', 1)[0]
    bindings = re.findall(r'^(C\d+) \| (?:sha|exec) \| (T5\\[^|]+?) \| ([0-9a-f]{64})$', body, re.MULTILINE)
    expected_count = len(re.findall(r'^C\d+ \| (?:sha|exec) \|', body, re.MULTILINE))
    print('RECOVERY_BINDINGS_COUNT', len(bindings), 'EXPECTED', expected_count)
    if len(bindings) != expected_count or not bindings:
        raise ValueError('Recovery binding parse is incomplete')
    for identifier, name, expected in bindings:
        path = T5.joinpath(*PureWindowsPath(name).parts[1:]).resolve(strict=True)
        if not path.is_relative_to(T5):
            raise ValueError('Binding leaves the workspace')
        observed = sha(path)
        print('RECOVERY_BINDING', identifier, name, 'OBSERVED', observed, 'EXPECTED', expected)
        if observed != expected:
            raise ValueError('Recovery binding differs')
    print('RECOVERY_STEP0 PASS')


if __name__ == '__main__':
    main()
