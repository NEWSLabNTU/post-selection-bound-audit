"""Summarize committed relay events without modifying the live ledger."""
import argparse
import json
import statistics
from datetime import datetime
from pathlib import Path


def load_complete_rows(path):
    raw = path.read_bytes()
    lines = raw.split(b'\n')[:-1]
    return [json.loads(line) for line in lines if line.strip()]


def progress(path):
    rows = load_complete_rows(path)
    plan = next(row for row in rows if row['event'] == 'plan')
    records = {(row['name'], row['offset']): row for row in rows if row['event'] == 'chunk_verified'}
    certified = sum(row['bytes'] for row in records.values())
    expected = sum(value[0] for value in plan['products'].values())
    lower = [row['bytes'] / row['seconds'] for row in records.values() if row['seconds'] > 0]
    rate = statistics.median(lower) if lower else None
    return {'observed_at': datetime.now().astimezone().isoformat(timespec='seconds'),
            'certified_chunks': len(records), 'certified_bytes': certified, 'expected_bytes': expected,
            'last_complete_event': rows[-1], 'file_sha256_receipts': [row for row in rows if row['event'] == 'file_verified'],
            'rate_mib_per_second_median': rate / 2**20 if rate else None,
            'remaining_hours_estimate': (expected - certified) / rate / 3600 if rate else None}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('ledger', type=Path)
    args = parser.parse_args()
    print(json.dumps(progress(args.ledger), sort_keys=True, indent=2))
