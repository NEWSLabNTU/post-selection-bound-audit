"""Summarize the verified batches and actual received ranges from the r4 ledger."""

import json
from datetime import datetime
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    rows = (root / 'relay_resume_r5_events.jsonl').read_bytes()
    events = [json.loads(line) for line in rows.split(b'\n')[:-1]]
    model = json.loads((root / 'resume_binding_r3.json').read_bytes())['files']
    verified = {row['batch'] for row in events if row['event'] in ('existing_batch_verified', 'batch_verified')}
    current = next((row['batch'] for row in reversed(events) if row.get('batch') not in verified and 'batch' in row), None)
    ranges = [row for row in events if row['event'] == 'range_received' and row['batch'] == current]
    last = events[-1]
    cache = root / 'source_cache'
    cache_bytes = sum(path.stat().st_size for path in cache.glob('*.bin')) if cache.exists() else 0
    print(json.dumps({'observed': datetime.now().astimezone().isoformat(timespec='seconds'),
                      'last_event': last['event'], 'latest_verified_batch': max(verified) if verified else None,
                      'verified_batches': len(verified), 'active_batch': current,
                      'active_batch_bytes_received': sum(row['chunk']['bytes'] for row in ranges),
                      'active_batch_expected_bytes': sum(x['bytes'] for x in model.get(current, {}).values()),
                      'average_transfer_mib_s': (sum(row['chunk']['bytes'] for row in ranges) /
                           sum(row['seconds'] for row in ranges) / 2**20) if ranges else None,
                      'complete': last['event'] == 'all_remaining_batches_verified',
                      'transport_retries': sum(row['event'] == 'transport_retry' for row in events),
                      'local_cached_bytes': cache_bytes, 'stderr_tail': (root / 'nuplan_r5.stderr.txt').read_text(encoding='utf8', errors='replace')[-2800:]}, indent=2))


if __name__ == '__main__':
    main()
