"""Summarize the controller's append-only progress without touching remote jobs."""

import argparse
import json
from datetime import datetime
from pathlib import Path


HERE = Path(__file__).resolve().parent


def load():
    launcher = json.loads((HERE / 'nuplan_01_launch.json').read_bytes())
    assert launcher['controller_sha256'] == '0644af5e59cd6e6f0228b92c7e6050b7066bebbef50478263feef8a45e8c279b'
    log = Path(launcher['event_log'])
    raw = log.read_bytes() if log.is_file() else b''
    lines = raw[:raw.rfind(b'\n')+1].splitlines()
    return launcher, [json.loads(line) for line in lines]


def info(launcher, events):
    prefix = [e for e in events if e['event'] == 'old_prefix_matched']
    waves = [e for e in events if e['event'] == 'wave']
    guard = [e for e in events if e['event'] == 'guard_window']
    landed = [e['batch'] for e in events if e['event'] == 'batch_verified']
    error = Path(launcher['stderr']).read_text(encoding='utf-8', errors='replace')
    last = events[-1] if events else {}
    current = last.get('batch')
    active = [e for e in waves if e['batch'] == current]
    return {'observed': datetime.now().astimezone().isoformat(timespec='seconds'), 'pid': launcher['pid'],
            'prefix_chunks': len(prefix), 'prefix_bytes': sum(e['bytes'] for e in prefix), 'new_waves': len(waves),
            'new_chunks': sum(len(e['chunks']) for e in waves), 'verified_new_batches': landed,
            'guard_comparisons': len(guard), 'latest_event': last.get('event'), 'latest_batch': current,
            'current_batch_bytes_sent': sum(c['bytes'] for e in active for c in e['chunks']),
            'latest_cap': guard[-1]['cap'] if guard else None, 'latest_guard': guard[-1]['observation'] if guard else None,
            'transport_retry_count': sum(e['event'] == 'transport_retry' for e in events),
            'complete_marker': bool(events and last['event'] == 'all_remaining_batches_verified'),
            'stderr_tail': error[-4000:]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--record')
    args = parser.parse_args()
    launcher, rows = load()
    result = info(launcher, rows)
    line = (json.dumps(result, indent=2, sort_keys=True) + '\n').encode()
    if args.record:
        if not args.record.startswith('nuplan_') or Path(args.record).name != args.record:
            raise ValueError('Invalid status receipt filename')
        with (HERE/args.record).open('xb') as stream:
            stream.write(line)
    print(line.decode())


if __name__ == '__main__':
    main()
