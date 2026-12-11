"""Summarize Supplement 02 order evidence from saved SSH outputs."""

import json
from pathlib import Path


RECORDS = Path(__file__).resolve().parent / 'records'
ADDRESSES = {'142': '10.2.15.142', '241': '10.4.42.241', '243': '10.4.42.243'}


def rows(group, host, label):
    record = RECORDS / f'supplement02_{group}_{host}' / 'ssh_log' / f'0001_{ADDRESSES[host]}' / 'stdout.txt'
    prefix = label + ' '
    return [json.loads(line[len(prefix):]) for line in record.read_text(encoding='utf-8').splitlines()
            if line.startswith(prefix)]


def emit(label, value):
    print(label, json.dumps(value, sort_keys=True))


def main():
    configs = rows('step1', '142', 'FORMAL_ORDER_CONFIG')
    emit('WAYFORMER_FORMAL_CONFIGS', [
        {key: config[key] for key in ('run_identity', 'seed', 'data_order_seed', 'train_shuffle',
                                     'use_cache', 'root_order_sha256', 'config_sha256')}
        for config in configs])
    sources = rows('order_evidence', '142', 'BOUND_ORDER_SOURCE')
    emit('WAYFORMER_BOUND_SOURCE_MATCHES', [{'path': item['path'],
         'all_formal_config_digests_match': all(sha == item['observed_sha256'] for sha in item['expected_sha256']),
         'matched_lines': item['matched_lines']} for item in sources])
    replay = rows('order_evidence', '142', 'ORDER_REPLAY')
    emit('NUPLAN_FIRST_ROOT_REPLAY', {'receipts': replay, 'distinct_orders': len({r['order_sha256'] for r in replay}),
         'distinct_input_manifests': len({r['source_file_list_sha256'] for r in replay})})
    paths = rows('order_evidence', '241', 'FORMAL_CONFIG_PATH')
    emit('AUTOBOT_LOCAL_CONFIGS', {'observed_configs': sum(row['exists'] and row['path'].endswith('.json')
         for row in paths), 'observed_parent': paths[0], 'paths': paths[1:]})

    (earlier,) = rows('step1', '243', 'BATCH_0001_SOURCE')
    (reference,) = rows('order_evidence', '243', 'WAYFORMER_REFERENCE_FILES')
    emit('NUPLAN_SOURCE_STATUS', {'wayformer_expected': reference['expected_batches'],
         'wayformer_present': reference['observed_batches'], 'batch_0001_rows': earlier['records'],
         'batch_0001_metadata_sha_matches': {name: item['observed_sha256'] == item['expected']['sha256']
              for name, item in earlier['files'].items() if 'observed_sha256' in item},
         'batch_0001_h5_bytes_match': earlier['files']['0.h5']['observed_bytes'] == earlier['files']['0.h5']['expected']['bytes']})


if __name__ == '__main__':
    main()
