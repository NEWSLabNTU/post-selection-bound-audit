"""Compute the CL722 DataLoader tensor envelope from the all-record shape scan."""
import argparse
import json
import re
from pathlib import Path


def memory_envelope(row_bytes, raw_row_bytes, batch, workers=8, prefetch=2):
    if min(row_bytes, raw_row_bytes, batch, workers, prefetch) <= 0:
        raise ValueError('memory inputs must be positive')
    batch_bytes = batch * row_bytes
    raw_batch_bytes = batch * raw_row_bytes
    shared = batch_bytes * workers * prefetch
    # Each worker can retain its raw records and a freshly collated batch.
    # The main process can retain the current and next collated batches.
    host = shared + workers * (raw_batch_bytes + batch_bytes) + 2 * batch_bytes
    return {'batch_bytes': batch_bytes, 'raw_batch_bytes': raw_batch_bytes, 'workers': workers,
            'prefetch_per_worker': prefetch, 'shared_tensor_bound_bytes': shared,
            'ram_tensor_bound_bytes': host}


def shape_payload(ssh_stdout):
    text = ssh_stdout.read_text(encoding='utf-8')
    fields = re.findall(r'^MAX_TENSOR_BYTES_PER_RECORD (\{.+\})$', text, flags=re.MULTILINE)
    counts = re.findall(r'^RECORDS (\d+)$', text, flags=re.MULTILINE)
    if len(fields) != 1 or counts != ['15772']:
        raise ValueError(f'metadata scope expected one payload record and 15772 groups; observed records={counts}')
    return json.loads(fields[0])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('ssh_stdout', type=Path)
    parser.add_argument('--mtr-config', required=True, type=Path)
    parser.add_argument('--resources', required=True, type=Path)
    args = parser.parse_args()
    payload = shape_payload(args.ssh_stdout)
    config = args.mtr_config.read_text(encoding='utf-8')
    resources = args.resources.read_text(encoding='utf-8')
    total_batch = int(re.search(r'^train_batch_size:\s+(\d+)', config, re.MULTILINE)[1])
    shm_free = int(re.search(r'^/dev/shm\s+\d+\s+\d+\s+(\d+)', resources, re.MULTILINE)[1])
    ram_available_kib = int(re.search(r'^MemAvailable:\s+(\d+) kB', resources, re.MULTILINE)[1])
    if total_batch <= 0 or total_batch % 2:
        raise ValueError('deployed total batch must be positive and divisible by two')
    result = {}
    for segment, batch, cap in (('R1', total_batch, 768), ('R2', total_batch // 2, 768), ('R3', total_batch, 256)):
        row = memory_envelope(payload[str(cap)], payload['768'], batch)
        row['polylines'] = cap
        row['shm_free_bytes'] = shm_free
        row['ram_available_bytes'] = ram_available_kib * 1024
        row['shm_within_half'] = 2 * row['shared_tensor_bound_bytes'] <= row['shm_free_bytes']
        row['ram_tensors_within_half'] = 2 * row['ram_tensor_bound_bytes'] <= row['ram_available_bytes']
        result[segment] = row
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
