"""Join the stored receipts and estimate remaining relay time without network access."""

import csv
import json
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path


HERE = Path(__file__).resolve().parent
TZ = timezone(timedelta(hours=8))


def raw(name):
    return (HERE / name).read_text(encoding='utf-8')


def rows(file, prefix):
    return [json.loads(line.partition(' ')[2]) for line in raw(file).splitlines() if line.startswith(prefix + ' ')]


def one(file, prefix):
    row, = rows(file, prefix)
    return row


def clock(row):
    return datetime.fromtimestamp(row['clock'], TZ).isoformat(timespec='milliseconds')


def file_bytes(item):
    return sum(details['bytes'] for details in item['files'].values())


def closure(file):
    m = json.loads(raw(file + '_meta.json'))
    assert m['rc'] == 0
    return {k: m[k] for k in ('n', 'host', 'start', 'end')}


def main():
    upstream = [one('243_r2_stdout.txt', 'SUPP07_BATCH_ONE'), *rows('243_r2_stdout.txt', 'SUPP07_PRODUCT')]
    receiver = rows('142_stdout.txt', 'SUPP07_DEST')
    labels = [f'train-s02-batch-{i:04d}' for i in range(1, 21)]
    assert [x['label'] for x in upstream] == [x['label'] for x in receiver] == labels
    assert {x['status'] for x in upstream} == {'reused_verified', 'verified'}
    for source, dest in zip(upstream, receiver, strict=True):
        if dest['status'] != 'absent':
            assert dest['files'] == source['files']
    landed = [x for x in receiver if x['status'] == 'whole_file_verified']
    partial, = [x for x in receiver if x['status'] == 'partial']
    assert [i['label'] for i in landed] == labels[:8] and partial['label'] == labels[8]
    upstream_summary = one('243_r2_stdout.txt', 'SUPP07_BUILD_SUMMARY')
    assert sum(x['records'] for x in upstream) == upstream_summary['terminal'][-1]['records'] == 705832
    womd = one('241_stdout.txt', 'SUPP07_BUILD_SUMMARY')
    shards = rows('241_stdout.txt', 'SUPP07_PRODUCT')
    assert len(shards) == womd['complete'] == 100 and sum(x['records'] for x in shards) == womd['records']
    free = {line.split()[-1]: int(line.split()[-2]) for line in raw('241_stdout.txt').splitlines() if line.startswith('/dev/')}
    assert set(free) == {'/home', '/mnt/evo', '/mnt/toshiba'}

    pc = one('pc_stdout.txt', 'SUPP07_PC')
    events = [json.loads(line) for line in raw('pc_relay_events_snapshot.jsonl').splitlines()]
    last_event = events[-1]
    assert json.loads(pc['last_event']) == last_event and last_event['batch'] == partial['label']
    assert pc['query_error'] is None and not pc['own_matching_processes']
    failure = raw('pc_relay_last_stderr.txt')
    match = re.search(r'RuntimeError: Stream stopped for (\S+) \(sender rc=(\d+), receiver rc=(\d+)\)', failure)
    assert match and 'Short transfer stream or write' in failure and 'Timeout, server 10.4.42.243 not responding.' in failure
    assert int(match[1].rpartition('@')[2]) == partial['first_missing_offsets']['0.h5']
    assert sum(e['batch'] == partial['label'] for e in events) == 8

    complete = [x for x in events if x['event'] == 'complete' and x['batch'] in labels[1:8]]
    assert [x['batch'] for x in complete] == labels[1:8]
    assert all(x['new_bytes'] == file_bytes(upstream[labels.index(x['batch'])]) for x in complete)
    sample_bytes = sum(x['new_bytes'] for x in complete)
    transfer_seconds = sum(x['transfer_seconds'] for x in complete)
    verified_seconds = sum(x['end_to_end_s'] - x['transfer_seconds'] for x in complete)
    all_pending_bytes = sum(file_bytes(x) for x in upstream[8:])
    send_left = all_pending_bytes - partial['certified_chunk_bytes']
    waves = [x for x in events if x['event'] == 'wave' and x['during']['steps']]
    slow = [x for x in waves if x['batch'] == partial['label']]
    send_rate = sample_bytes / transfer_seconds
    verify_rate = sample_bytes / verified_seconds
    slow_rate = sum(x['bytes'] for x in slow) / sum(x['seconds'] for x in slow)
    between_batches = 11 * 120

    def projected(rate):
        return (send_left / rate + all_pending_bytes / verify_rate + between_batches) / 3600

    def step_pair(wave):
        base = wave['baseline']['batch_s']['median']
        actual = wave['during']['batch_s']['median']
        return {'batch': wave['batch'], 'time': clock(wave), 'baseline': base, 'during': actual,
                'steps': wave['during']['steps'], 'percent': (actual / base - 1) * 100}

    peak = max((step_pair(x) for x in waves), key=lambda x: x['percent'])
    cap_changes = [{k: x[k] for k in ('batch', 'old', 'new', 'rate_change_percent')} for x in events if x['event'] == 'rate_lowered']
    assert len(cap_changes) == 1 and cap_changes[0]['batch'] == peak['batch']
    guard = one('142_guard_stdout.txt', 'SUPP07_WF_NOW')
    trainer = one('142_stdout.txt', 'SUPP07_WF_STATE')
    assert guard['trainer']['pid'] == trainer['record']['pid'] == partial['formal']['pid']
    assert guard['timing_inode'] == trainer['timing']['inode']

    with (HERE / 'nuplan_batches.tsv').open('x', encoding='utf-8', newline='') as stream:
        writer = csv.writer(stream, delimiter='\t')
        writer.writerow(('batch', '243_status', 'records', 'source_packed_bytes', '243_certificate_time',
                         '142_status', '142_certificate_time', '142_certified_bytes'))
        for source, dest in zip(upstream, receiver, strict=True):
            writer.writerow((source['label'], source['status'], source['records'], file_bytes(source), source['certificate_mtime'],
                             dest['status'], dest.get('certificate_mtime', ''), file_bytes(dest) if dest in landed else
                             dest.get('certified_chunk_bytes', 0)))
    result = {'observations': {site: closure(site) for site in ('243_r2', '241', '142', '142_guard')},
              'upstream': upstream_summary, 'womd': womd, 'available_bytes': free, 'pc_observed': pc['observed'],
              'pc_last_pid': pc['bound_launches'][-1]['pid'], 'pc_process_count': len(pc['own_matching_processes']),
              'relay_failure': {'at_log_mtime': pc['stderr_mtime'], 'path_and_offset': match[1],
                                'sender_rc': int(match[2]), 'receiver_rc': int(match[3]),
                                'last_event_clock': clock(last_event), 'last_event': last_event['event'],
                                'last_event_bytes': last_event['bytes'], 'last_event_seconds': last_event['seconds']},
              'receiver_complete': len(landed), 'partial': partial, 'guard': guard,
              'guard_latest_relay': step_pair(slow[-1]), 'guard_peak': peak, 'guard_cap_changes': cap_changes,
              'eta': {'sample_bytes': sample_bytes, 'sample_batches': len(complete), 'send_rate_Bps': send_rate,
                      'verify_rate_Bps': verify_rate, 'slow_rate_Bps': slow_rate, 'verify_bytes': all_pending_bytes,
                      'send_left_bytes': send_left, 'between_batches_seconds': between_batches,
                      'usual_hours': projected(send_rate), 'slow_hours': projected(slow_rate)}}
    with (HERE / 'readback_summary.json').open('x', encoding='utf-8', newline='\n') as stream:
        json.dump(result, stream, sort_keys=True, indent=2)
        stream.write('\n')
    print(json.dumps({k: result[k] for k in ('eta', 'relay_failure', 'guard_peak', 'guard_latest_relay',
                                            'guard_cap_changes', 'available_bytes')}, indent=2))


if __name__ == '__main__':
    main()
