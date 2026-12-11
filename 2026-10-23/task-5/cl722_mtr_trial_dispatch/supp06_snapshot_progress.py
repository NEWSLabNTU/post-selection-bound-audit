"""Verify and preserve immutable Supplement 06 progress tables from observed receipts."""

import argparse
import csv
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
T5 = HERE.parent
OUT = HERE / 'records/supp06_20261129'
LOGS = {'243': ('cl131_post_seed2_tools/phase_b/ssh_log', '10.4.42.243'),
        '241': ('cl250_womd_eval_ledger_forward/phase_b/ssh_log', '10.4.42.241')}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def parse(raw, marker):
    start = marker + ' '
    return [json.loads(line[len(start):]) for line in raw.decode().splitlines() if line.startswith(start)]


def receipt(host, number):
    folder, address = LOGS[host]
    path = T5 / folder / f'{number:04d}_{address}'
    m = json.loads((path / 'meta.json').read_bytes())
    raw = (path / 'stdout.txt').read_bytes()
    if (m['rc'], m['host'], m['n'], m['stdout_sha256']) != (0, address, number, sha(raw)):
        raise ValueError('Receipt binding or exit status differs')
    return raw, m


def index(host, number):
    raw, m = receipt(host, number)
    records = parse(raw, 'SUPP06_PRODUCT_CERTIFICATE')
    totals, = parse(raw, 'SUPP06_CERTIFICATE_TOTAL')
    assert len(records) == len({row['product'] for row in records}) == totals['complete']
    assert sum(row['records'] for row in records) == totals['records']
    assert sum(row['reference_rows'] for row in records) == totals['expected_identity_rows']
    result = OUT / f'builds_{host}_receipt_{number:04d}.tsv'
    with result.open('x', newline='', encoding='utf-8') as stream:
        w = csv.writer(stream, delimiter='\t')
        w.writerow(('product', 'records', 'reference_rows', 'native_s', 'pack_s', 'raw_h5_bytes', 'lzf_h5_bytes',
                    'raw_to_lzf_ratio', 'lzf_h5_sha256', 'file_list_sha256', 'record_proof_sha256', 'certificate_sha256'))
        for row in records:
            p = row['pack']
            f = p['files']
            w.writerow((row['product'], row['records'], row['reference_rows'], row['native_seconds'], row['pack_seconds'],
                        p['raw_h5_bytes'], f['0.h5']['bytes'], p['raw_to_lzf_ratio'], f['0.h5']['sha256'],
                        f['file_list.pkl']['sha256'], f['record_digests.jsonl']['sha256'], row['certificate_sha256']))
    print('SUPP06_SNAPSHOT', json.dumps({'observed': m['end'], 'receipt': number, 'host': host,
          'filename': result.name, 'sha256': sha(result.read_bytes()), **totals}, sort_keys=True))


def relay_batch(batch):
    raw = (OUT / 'relay_events.jsonl').read_bytes()
    if not raw.endswith(b'\n'):
        raw = raw.rpartition(b'\n')[0] + b'\n'
    rows = [row for line in raw.splitlines() if (row := json.loads(line))['batch'] == batch]
    verified = [row for row in rows if row['event'] == 'complete']
    if len(verified) != 1:
        raise ValueError('Relay has no unambiguous final digest receipt')
    final, = verified
    writes = [row for row in rows if row['event'] == 'wave']
    chunks = [chunk for wave in writes for chunk in wave['chunks']]
    distinct = {(p['name'], p['offset']): p for p in chunks}
    assert len(distinct) == len(chunks)
    expected = {name: sum(p['bytes'] for (n, _), p in distinct.items() if name == n) for name in final['evidence']['files']}
    assert all(size == final['evidence']['files'][n]['bytes'] for n, size in expected.items())
    target = OUT / f'relay_{batch}_complete.jsonl'
    with target.open('xb') as stream:
        stream.write(b''.join(line + b'\n' for line in raw.splitlines() if json.loads(line)['batch'] == batch))
    evidence = final['evidence']
    print('SUPP06_RELAY_SNAPSHOT', json.dumps({'filename': target.name, 'sha256': sha(target.read_bytes()), 'batch': batch,
          'waves': len(writes), 'chunks': len(chunks), 'rate_changes': sum(row['event'] == 'rate_lowered' for row in rows),
          'maximum_wave_step_median_s': max(row['during']['batch_s']['median'] for row in writes if row['during']['steps']),
          'bytes': sum(expected.values()), 'stream_and_control_s': final['transfer_seconds'], 'verified_s': final['end_to_end_s'],
          'preceding': evidence['preceding'], 'during': evidence['during'], 'verification': evidence['verification']}, sort_keys=True))


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--build', nargs=2, metavar=('HOST', 'RECEIPT'))
    p.add_argument('--relay', metavar='BATCH_ID')
    args = p.parse_args()
    if args.build:
        index(args.build[0], int(args.build[1]))
    if args.relay:
        relay_batch(args.relay)


if __name__ == '__main__':
    main()
