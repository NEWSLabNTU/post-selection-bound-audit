"""Read the shared event ledger across a network-interrupted Windows launcher."""

import argparse
import json
import re
from pathlib import Path

import nuplan_status as original


HERE = Path(__file__).resolve().parent


def latest():
    launch, events = original.load()
    starts = [i for i, event in enumerate(events) if event['event'] == 'resume_start']
    launches = sorted(HERE.glob('nuplan_[0-9][0-9]_launch.json'))
    final = json.loads(launches[-1].read_bytes())
    assert final['event_log'] == launch['event_log'] and final['controller_sha256'] == launch['controller_sha256']
    assert 0 < len(launches) and len(starts) <= len(launches)
    recent = events[starts[-1]:] if starts and len(starts) == len(launches) else []
    return final, events, recent


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--record')
    opts = parser.parse_args()
    launcher, all_events, new = latest()
    result = original.info(launcher, new)
    old_prefix = {e['offset']: e['sha256'] for e in all_events if e['event'] == 'old_prefix_matched'}
    result.update({'unique_legacy_prefix_ever_matched': len(old_prefix),
                   'waves_across_launchers': sum(e['event'] == 'wave' for e in all_events),
                   'transport_retries_across_launchers': sum(e['event'] == 'transport_retry' for e in all_events),
                   'retained_staged_ranges_rechecked_this_launcher': sum(e['event'] == 'new_prefix_matched' for e in new),
                   'verified_new_batches_across_launchers': sorted({e['batch'] for e in all_events if e['event'] == 'batch_verified'})})
    line = (json.dumps(result, indent=2, sort_keys=True) + '\n').encode()
    if opts.record:
        assert re.fullmatch(r'nuplan_[A-Za-z0-9_]+\.json', opts.record)
        with (HERE / opts.record).open('xb') as stream:
            stream.write(line)
    print(line.decode())


if __name__ == '__main__':
    main()
