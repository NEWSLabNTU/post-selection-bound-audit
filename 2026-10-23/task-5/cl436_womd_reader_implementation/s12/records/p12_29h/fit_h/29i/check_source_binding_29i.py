"""Compare already-named local administrative copies. Print no path pins or rows."""

import hashlib
import json
import re
from pathlib import Path


T5 = Path(__file__).resolve().parent.parents[5]
PRESIGN = 'cl436_womd_reader_implementation/s12/records/cl436_formal_presign'
REPORTS = 'cl250_womd_eval_ledger_forward'
PORT = 'cl279_womd_analysis_port'
HEX = re.compile(r'[0-9a-f]{64}')


def check(label, value, expected=True):
    print(f'{label} observed={value} expected={expected}', flush=True)
    if value != expected:
        raise ValueError(label)


def bound(relative, expected):
    raw = (T5 / relative).read_bytes()
    check('approved_copy_' + Path(relative).stem, hashlib.sha256(raw).hexdigest() == expected)
    return raw.decode('utf-8-sig')


def digest_at(lines, line):
    matches = HEX.findall(lines[line - 1])
    if len(matches) != 1:
        raise ValueError('administrative_line_identity')
    return matches[0]


def recorded_ledgers(config, wanted):
    return tuple((seed, kind, config['ledgers'][seed][kind] == expected)
                 for seed, kind, expected in wanted)


def main():
    config = json.loads(bound(f'{PRESIGN}/FORMAL_CONFIG.json',
                             '1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1'))
    manifest = json.loads(bound(f'{PRESIGN}/FORMAL_CODE_MANIFEST.json',
                               'c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987'))
    first = bound(f'{REPORTS}/REPORT_CL250_PHASE_B.md',
                  '2f6c753a09625a085ff405bc6173f2cc6ed1142136ac9703791b1bf4d9d1f958').splitlines()
    third = bound(f'{REPORTS}/REPORT_CL250_SEED3.md',
                  'b7226958c4ff6e08f40595b324c80a7ca354df6075c5206e5215149417a40ec8').splitlines()
    history = bound(f'{PORT}/REPORT_CL279.md',
                    'a4f7502ac9e4169bd1f96a0159868a0c5bc46f88a1d639563f47c76ec93fc142').splitlines()
    adapter = bound(f'{PORT}/port/adapters.py',
                    '3e3383f56c7bec8f6c9d7f9d8b02c2e69d5b063ec130808bd0b1107dc1b5e481').splitlines()
    want = tuple((seed, kind, digest_at(lines, n)) for seed, lines, index, header, identities in
                 (('20261006', first, 54, 56, 50), ('20261007', first, 55, 57, 50),
                  ('20261008', third, 180, 181, 182))
                 for kind, n in (('index_sha256', index), ('header_sha256', header),
                                 ('identities_sha256', identities)))
    for seed, kind, match in recorded_ledgers(config, want):
        check(f'ledger_{seed[-2:]}_{kind}', match)
    check('history_fold_axis_cache', config['cache']['index_sha256'] == digest_at(adapter, 32))
    entries = (('folds', config['folds'][1], 31), ('history', config['history'][1], 32),
               ('s0_features/20261006', config['s0_features']['20261006'][1], 33),
               ('s0_features/20261007', config['s0_features']['20261007'][1], 34))
    for name, digest, n in entries:
        check(f'historical_{name}', digest == digest_at(history, n) == manifest['inputs']['/' + name])
    s3 = config['s0_features']['20261008'][1]
    check('s0_08_frozen_pointer', s3 == manifest['inputs']['/s0_features/20261008'])
    check('s0_08_independent_writer_receipt_in_CL279_report',
          any('FEATURES_WOMD_S0_s20261008.csv' in row for row in history), False)

    changed = dict(config, ledgers={**config['ledgers'],
                                  '20261008': {**config['ledgers']['20261008'], 'index_sha256': 'z' * 64}})
    refused = [(seed[-2:], kind) for seed, kind, match in recorded_ledgers(changed, want) if not match]
    check('single_08_index_mutation', refused, [('08', 'index_sha256')])
    print('Ordinary administrative copies only. No ledger member or actual ordered list opened.')


if __name__ == '__main__':
    main()
