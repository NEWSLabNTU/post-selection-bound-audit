"""Observe the existing Task B cap call and check the development order."""

import contextlib
import hashlib
import io
import json
import os
import subprocess
import sys
from pathlib import Path


BASE = Path('/mnt/disk1/thsxw/unitraj_av2_v1')
STAGE = BASE / 'cl965_stage2'
REHEARSAL = BASE / 'cl968_rehearsal'
ORIGINAL = STAGE / 'a1'
TASK_B = BASE / 'code/task_B_dev_manifest_2026-10-23_v3'
CBOUND = BASE / 'runtime/task_D_dev_conversion_2026-10-23_v1/lists/dev2915.cbound.json'
CBOUND_SHA = '7ac982fa92afaf9b44642db754195a5a588f55d3080c478a6ba029c729e24e9d'
EXTRACT = REHEARSAL / 'inputs/s05_extract.py'
EXTRACT_SHA = 'bccb7117cb1b5b5fdb2f3434f30645b7cec2368a7eb987fc862336159a4c0213'
ORIGINAL_MEMBERS_SHA = 'a9eb7c32f883747e72d742fab5438aeba01b5e7cfd72e0994cd3a05bc699452f'
MODULE_HASHES = {
    'enumerate_recordings_v1.py': '35e213f754dc977eeac5f8536681b22de6b202104e276e996992f7b12fff462c',
    'coverage_v1.py': '926efa8a247f4395c522d3b5ae8d1f7aa9c345eabbf9cee62812a6078143f156',
    'anchor_keys_v1.py': '4f8ba77c4cf30c066eadf61521e67a4c8163e0f5a51079e4363d0a6efac9b42e',
    'anchor_grid_v1.json': 'abf3d93a7320a41f5b184f4ca9a0fd65dfada2c6473c6b21912bab5a592563ab',
}


def read_bound(path, expected):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError('bound-source digest mismatch')
    return raw


def line(record):
    print(json.dumps(record, sort_keys=True), flush=True)


def covered(before, limit, counts):
    return (before > limit and counts['ordered_equal']
            and counts['expected_rows'] == counts['observed_rows'] == limit)


def main():
    code = ORIGINAL / 'code'
    for name, expected in MODULE_HASHES.items():
        read_bound(code / name, expected)
    sys.path.insert(0, str(code))
    import coverage_v1 as coverage
    import enumerate_recordings_v1 as entry

    grid = json.loads((code / 'anchor_grid_v1.json').read_bytes())
    limit = grid['cap_per_recording']
    source = TASK_B / 'enumerate_dev_anchors.py'
    entry.checked(source, grid['task_b_source_sha256'])
    entry.checked(TASK_B / 'task_B_config.json', grid['task_b_config_sha256'])
    producer = entry.producer_module(source)
    cap_indices = producer.cap_indices

    original = json.loads((ORIGINAL / 'recordings.json').read_bytes())
    catalog = {}
    for row in json.loads(read_bound(CBOUND, CBOUND_SHA))['rows']:
        catalog.setdefault(row['recording_id'], []).append(row)
    indexed = {rec: i for i, rec in enumerate(catalog, 1)}
    s05 = read_bound(REHEARSAL / 'inputs/s05_members.txt', ORIGINAL_MEMBERS_SHA)
    expected_members = {(int(index), member) for index, member in
                        (raw.split(maxsplit=1) for raw in s05.decode('utf-8').splitlines() if raw.strip())}
    observed_members = {(indexed[rec], member) for rec, members in original.items() for member in members}
    if len(original) != 3 or observed_members != expected_members:
        raise ValueError('Stage 2 input differs from the original three recordings')
    control = {'ordered_equal': True, 'expected_rows': limit, 'observed_rows': limit}
    if covered(limit, limit, control):
        raise ValueError('an exactly-at-cap control was accepted')
    line({'control_before_cap': limit, 'observed_coverage': False, 'expected_coverage': False})

    def enumerate_one(rec, members, dbroot):
        sizes = []

        def observe(n):
            sizes.append(n)
            return cap_indices(n)

        producer.cap_indices = observe
        try:
            rows = entry.enumerate_batch(dbroot.resolve(), {rec: members}, grid, producer)
        finally:
            producer.cap_indices = cap_indices
        if len(sizes) != 1 or len(rows) != min(sizes[0], limit):
            raise ValueError('cap invocation or selected count differs')
        counts = {'recording_index': indexed[rec], 'before_cap': sizes[0], 'selected': len(rows),
                  'expected_selected': len(catalog[rec])}
        line(counts)
        return sizes[0], rows

    def compare_one(rec, before, rows):
        counts = coverage.cbound_control(CBOUND, CBOUND_SHA, (rec,), rows, grid['converted_sdc_identity'])
        passed = coverage.complete(counts) and covered(before, limit, counts)
        line({'recording_index': indexed[rec], **counts, 'cap_coverage': passed})
        if not passed:
            raise ValueError('over-cap ordered positive control failed')

    results = [(rec, *enumerate_one(rec, original[rec], REHEARSAL / 'dbroot'))
               for rec in sorted(original, key=indexed.__getitem__)]
    if any(len(rows) != len(catalog[rec]) for rec, count, rows in results):
        raise ValueError('original selected-row count differs from Stage 2')
    activated = [(rec, count, rows) for rec, count, rows in results if count > limit]
    if activated:
        for rec, count, rows in activated:
            compare_one(rec, count, rows)
        line({'original_recordings': len(results), 'extra_recordings': 0, 'over_cap_controls': len(activated)})
        return

    read_bound(EXTRACT, EXTRACT_SHA)
    fallback = [rec for rec, rows in catalog.items() if rec not in original and len(rows) == limit][:5]
    for trial, rec in enumerate(fallback, 1):
        members = list(dict.fromkeys(row['member_path'] for row in catalog[rec]))
        job = STAGE / 'cap_check' / f'recording_{indexed[rec]:03d}'
        job.mkdir(parents=True)
        manifest = job / 'members.txt'
        manifest.write_text(''.join(f'{indexed[rec]} {member}\n' for member in members), encoding='utf-8')
        execution = subprocess.run([sys.executable, '-I', '-B', str(EXTRACT), str(BASE / 'data/raw/nuplan/zips'),
                                    str(manifest), str(job / 'dbroot')], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if execution.returncode:
            line({'recording_index': indexed[rec], 'extraction_exit': execution.returncode})
            raise ValueError('exact-member extraction failed')
        count, rows = enumerate_one(rec, members, job / 'dbroot')
        if count > limit:
            compare_one(rec, count, rows)
            line({'original_recordings': len(results), 'extra_recordings': trial, 'over_cap_controls': 1})
            return
    line({'original_recordings': len(results), 'extra_recordings': len(fallback), 'over_cap_controls': 0})


if __name__ == '__main__':
    os.umask(0o077)
    try:
        with contextlib.redirect_stderr(io.StringIO()):
            main()
    except Exception as error:
        # Keep DB paths and recording IDs out of operator output, including on failure.
        line({'stopped': True, 'error_type': type(error).__name__})
        raise SystemExit(1)
