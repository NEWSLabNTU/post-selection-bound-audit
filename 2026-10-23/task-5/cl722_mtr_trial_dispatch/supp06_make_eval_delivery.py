"""Create the evaluation-build delivery from the verified, appended access record."""

import argparse
import json
from datetime import datetime

from supp06_append_eval_access_log import HERE, OUT, PUBLISHED, PREFIX_SHA, REMOTE, T5, audit, sha, value


def remote(n, name='stdout.txt'):
    return REMOTE / f'{n:04d}_10.4.42.241' / name


def main():
    p = argparse.ArgumentParser()
    p.add_argument('last_status', type=int)
    p.add_argument('training_status', type=int)
    args = p.parse_args()
    evidence = OUT / 'womd_eval_published_access_append_receipt_20261130.json'
    excerpt = OUT / 'womd_eval_published_access_append_20261130.md'
    entry = json.loads(evidence.read_bytes())
    appended = excerpt.read_bytes()
    logged = PUBLISHED.read_bytes()
    assert logged[entry['prefix_bytes']:] == appended and sha(logged[:entry['prefix_bytes']]) == PREFIX_SHA
    assert sha(logged) == entry['published_sha256'] and sha(appended) == entry['appended_sha256']
    status, latest = audit(args.last_status)
    assert 'SUPP06_WOMD_EVAL_COMPLETE ' in latest and 'SUPP06_EVAL_RESULT_PRESENT' in latest
    v = entry['observed']
    b = v['receipt']
    start, end = entry['access']
    post = entry['postcheck_receipt']
    fs = b['files']
    training_meta, training_stdout = audit(args.training_status)
    training = json.loads(value(training_stdout, 'SUPP06_CERTIFICATE_TOTAL'))
    training_time = datetime.fromisoformat(training_meta['end']).strftime('%H:%M')
    assert training['launcher_present'] and not training['terminal_marker'] and training['complete'] < training['scheduled']
    start_time = start['time'].split('T')[1].split('+')[0]
    end_time = end['time'].split('T')[1].split('+')[0]
    data_paths = [HERE / 'RELEASE_CL722_SUPP06_WOMD_EVAL_BUILD_r2.md',
                  HERE / 'CLAIMS_RELEASE_CL722_SUPP06_WOMD_EVAL_BUILD_r2_2.txt',
                  OUT / 'womd_eval_history_candidate_241.sh', remote(196), remote(197), remote(198),
                  remote(args.last_status), remote(post), evidence, excerpt, HERE / 'supp06_womd_eval_postcheck_r2_241.sh',
                  HERE / 'DELIVERY_CL722_SUPPLEMENT_06_PROGRESS_20261130.md', remote(200),
                  HERE / 'supp06_womd_train_extra_keys_241.py', HERE / 'supp06_append_eval_access_log.py',
                  remote(args.training_status), remote(204, 'meta.json')]
    body = f'''# CL722 Supplement 06. WOMD evaluation input on 241

Tier 1 - the per-window keys, recorded history-only storage and build-access accounting determine whether the result is ready for later evaluation checks. The receipts retain the evidence for this determination.
Action: none

The released script ran once on 241. Its Python child PID was {start['pid']}, with CPU nice 19, idle I/O and an empty CUDA visibility setting. The synthetic rehearsal first checked one generated record through write and readback and refused a deliberately mismatched center key. The production build completed and reported its result in receipt {args.last_status:04d}. [C01][C02][C03][C04][C05][C06][C07]

## 1 Evaluation output

The verified output at `{v['root']}` matches the registered set of **{v['group_keys']:,} MTR windows**. It stores the 14 released history, map and identity fields and **0 future fields**. All {v['record_proofs']:,} stored record digests matched the in-memory payload digests on builder readback. The independent check compared the keys, full field inventory, sizes, file SHA-256 values and observed dtype/shape counts. The history and map tensors are `(32, 21, 39)` and `(768, 20, 29)`, respectively. Array fields use one LZF chunk per field. [C01][C07][C08][C09][C11]

| Quantity | Observed |
| --- | ---: |
| Native input build and write | {b['build_seconds']:.3f} s |
| Elapsed through LZF readback and file digest receipts | {b['verified_wall_seconds']:.3f} s |
| HDF5 after LZF | {fs['0.h5']['bytes']:,} B |
| Logical uncompressed field bytes | {b['logical_uncompressed_field_bytes']:,} B |
| Logical field bytes / stored HDF5 | {b['logical_to_lzf_h5_ratio']:.4f}× |
| Manifest | {fs['file_list.pkl']['bytes']:,} B |
| Per-window digest proof | {fs['record_digests.jsonl']['bytes']:,} B |

The byte ratio uses the logical fields before packing. The build wrote LZF directly. The evaluation shards, HDF5, manifest and per-window proof remain on 241. The PC holds the receipt with the file digests and the access-event metadata. The first independent read-only check reached its six-minute limit. The retry hashed the files before inspecting HDF5 metadata and passed in about 97 seconds. [C01][C07][C08][C09][C11][C17]

## 2 Published WOMD evaluation access log

The entries appended to `cl250_womd_eval_ledger_forward/WOMD_EVAL_TRUTH_ACCESS_LOG.md` reproduce the continuation log's start and end events, with the requested accounting label **build, not a read**. The start was {start_time} and end was {end_time} Taipei time on 2026-11-30. The end event records {end['deserialized_scenarios']:,} scene deserializations, {end['stored_scenarios']:,} stored records, and {end['output_future_field_count']} stored future fields. The continuation-log SHA-256 appears in the appended section. The append check preserved the exact earlier log bytes and verified the new suffix and resulting log SHA-256. [C01][C09][C10][C15]

The published start and end events are on lines 35 and 36. The exact appended section is in `records/supp06_20261129/womd_eval_published_access_append_20261130.md`. The four output file digests and the published-log prefix, suffix and final digests are in `records/supp06_20261129/womd_eval_published_access_append_receipt_20261130.json`. [C09][C10]

## 3 Carry-forward

The five synthetic decoder inputs are a later predictions-only release check. At {training_time} Taipei time, {training['complete']} of {training['scheduled']} WOMD training shards were certified, with {training['records']:,} MTR records and {training['expected_identity_rows']:,} CL211 identity rows. The per-key CL211 skip disclosure is due after all 100 shards are built. A source check found named legacy preprocess warnings and corresponding accepted skip counts for two sample shards, including the resumed console for 00953. The prepared comparison joins on scenario and center identity and records the CL211 skip disposition for each extra MTR key. [C01][C12][C13][C14][C16]
'''
    claims = '\n'.join(f'C{i:02d} | sha | T5\\{path.relative_to(T5)} | {sha(path.read_bytes())}'
                       for i, path in enumerate(data_paths, 1))
    delivery = HERE / 'DELIVERY_CL722_SUPPLEMENT_06_WOMD_EVAL_BUILD_20261130.md'
    with delivery.open('x', encoding='utf-8', newline='\n') as stream:
        stream.write(body + '\n```claims\n' + claims + '\n```\n')
    print('SUPP06_EVAL_DELIVERY_WRITTEN', status['end'], sha(delivery.read_bytes()), delivery)


if __name__ == '__main__':
    main()
