"""Verify raw wrapper receipts and enumerate the exact task scripts and requests."""

import argparse
import csv
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
T5 = HERE.parent
RECORDS = HERE / 'records/supp04_20261129'
WRAPPERS = {'142': ('cl447_wayformer_train_h5_build/remote/ssh142_log', '10.2.15.142'),
            '241': ('cl250_womd_eval_ledger_forward/phase_b/ssh_log', '10.4.42.241'),
            '243': ('cl131_post_seed2_tools/phase_b/ssh_log', '10.4.42.243')}
BASE = [
    ('243', 3158, 0, 'bound source and LZF preflight'), ('243', 3160, 0, 'full repack and readback'),
    ('243', 3161, 31, 'no TCP route to 142'), ('243', 3171, 0, 'repack progress'),
    ('142', 166, 0, 'CL465 method and formal preflight'), ('142', 167, 0, 'relay timing before'),
    ('142', 168, 0, 'relay timing after and digest readback'), ('142', 169, 0, 'eight-worker decode'),
    ('142', 170, 0, 'deployed h5py driver and page-cache readback'),
    ('241', 157, 0, 'mounts and first GPU observation'), ('241', 159, 0, 'training shard and legacy cache bounds'),
    ('241', 160, 31, 'no TCP route to 142'), ('241', 161, 0, 'Torch and deployed source readback'),
    ('241', 162, 0, 'existing home cache physical one-reader rate'),
    ('241', 163, 0, 'existing home cache physical eight-reader rate'),
    ('241', 164, 1, 'first WOMD build, missing dependency path'), ('241', 165, 0, 'CUDA 12.8 and mount access'),
    ('241', 166, 0, 'revised one-shard native build'), ('241', 167, 0, 'native operators built and imported'),
    ('241', 168, 1, 'Toshiba root permission and first dd flag error'),
    ('241', 169, 0, 'synthetic home write and direct reads'), ('241', 170, 0, 'Toshiba first-level listing'),
    ('241', 171, 0, 'paused GPU prelaunch and native imports'), ('241', 172, 0, 'synthetic Toshiba write and direct reads'),
    ('241', 173, 0, 'raw training manifest key comparison'), ('241', 174, 0, 'both cards occupied at recheck'),
    ('241', 175, 0, 'native group naming source readback'), ('241', 176, 0, 'normalized positional key comparison'),
    ('241', 177, 0, '241 relay destination before'), ('241', 178, 0, '241 relay digest readback'),
]


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def check(host, receipt, rc, purpose):
    folder, address = WRAPPERS[host]
    path = T5 / folder / f'{receipt:04d}_{address}'
    meta = json.loads((path / 'meta.json').read_bytes())
    if (meta['host'], meta['n'], meta['rc']) != (address, receipt, rc):
        raise ValueError(f'Wrong host/receipt/status {host}/{receipt}: {meta}')
    for kind in ('request', 'stdout', 'stderr'):
        raw = (path / f'{kind}.txt').read_bytes()
        digests = {sha(raw)}
        if kind == 'request':
            digests.add(sha(raw.replace(b'\r\n', b'\n')))
        if meta[kind + '_sha256'] not in digests:
            raise ValueError(f'Receipt checksum differs for {host}/{receipt}/{kind}')
    return (host, receipt, purpose, rc, meta['request_sha256'], meta['stdout_sha256'], meta['stderr_sha256'],
            path.relative_to(T5).as_posix())


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--add-241', nargs=3, action='append', default=[], metavar=('RECEIPT', 'RC', 'PURPOSE'))
    args = p.parse_args()
    rows = [check(*row) for row in BASE]
    rows.extend(check('241', int(n), int(rc), purpose) for n, rc, purpose in args.add_241)
    output = RECORDS / 'receipt_inventory.tsv'
    with output.open('x', encoding='utf-8', newline='') as stream:
        writer = csv.writer(stream, delimiter='\t')
        writer.writerow(('host', 'receipt', 'purpose', 'rc', 'request_sha256', 'stdout_sha256', 'stderr_sha256', 'raw_directory'))
        writer.writerows(rows)
    scripts = [p for p in HERE.glob('supp04*') if p.suffix in ('.py', '.sh', '.md') and p.is_file()]
    scripts.extend(RECORDS.glob('*.sh'))
    scripts.extend(RECORDS.glob('relay*.json'))
    scripts.extend(RECORDS.glob('relay*_terminal.txt'))
    with (RECORDS / 'script_and_relay_digests.tsv').open('x', encoding='utf-8', newline='') as stream:
        writer = csv.writer(stream, delimiter='\t')
        writer.writerow(('path_from_t5', 'bytes', 'sha256'))
        for path in sorted(scripts):
            raw = path.read_bytes()
            writer.writerow((path.relative_to(T5).as_posix(), len(raw), sha(raw)))
    print(f'SUPP04_RECEIPTS_VERIFIED {len(rows)}')
    print(f'SUPP04_TASK_ARTIFACTS_BOUND {len(scripts)}')


if __name__ == '__main__':
    main()
