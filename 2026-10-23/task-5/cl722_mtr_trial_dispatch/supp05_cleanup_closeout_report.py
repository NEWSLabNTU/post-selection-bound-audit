"""Verify the single 241 cleanup and readback, then write a claims-bound closeout."""

import json

from supp05_verify_records import HERE, OUT, RAW, T5, audit, sha


APPLY_SHA = 'd8d346e735a2f19959f412cd1b8f55f40479493f5d284c5b9d7d095e398d1ad9'
POST_SHA = 'd8b7421389e1093784a6ddb2990883579c395b769805999895aa8906a16eb086'
HOME = '/home/thsxw/cl722_supp04_20261129'
TOSHIBA = '/mnt/toshiba/allen0814/cl722_supp04_20261129'
NAME = 'direct_io_random16g.bin'
MOUNTS = ('/mnt/toshiba', '/home')


def values(raw, name):
    prefix = name + ' '
    return [json.loads(line[len(prefix):]) for line in raw.splitlines() if line.startswith(prefix)]


def main():
    applied = audit(186, 'single approved cleanup', 0)
    post = audit(187, 'independent read-only filesystem check', 0)
    if applied[5] != APPLY_SHA or post[5] != POST_SHA or applied[3] > post[2]:
        raise ValueError('Wrong script bytes or receipt order')
    apply_path, post_path = (RAW / f'{n:04d}_10.4.42.241' / 'stdout.txt' for n in (186, 187))
    for path in (apply_path, post_path):
        if path.with_name('stderr.txt').read_bytes():
            raise ValueError(f'Unexpected remote stderr in {path.parent.name}')
    raw, readback = (path.read_text(encoding='utf-8') for path in (apply_path, post_path))
    removed = [row['path'] for row in values(raw, 'SUPP05_UNLINKED')]
    folders = values(raw, 'SUPP05_FOLDER_AFTER')
    [home] = values(readback, 'SUPP05_POSTCHECK_HOME')
    [preserved] = values(raw, 'SUPP05_PRESERVED')
    prior_home = [p for p in values(raw, 'SUPP05_PATH') if p['path'] == HOME][0]
    assert removed == [f'{TOSHIBA}/{NAME}', f'{HOME}/{NAME}']
    assert folders == [{'path': TOSHIBA, 'state': 'absent'}, {'path': HOME, 'state': 'directory', 'entries': home['entries']}]
    assert values(readback, 'SUPP05_POSTCHECK_ABSENT') == [TOSHIBA, f'{HOME}/{NAME}']
    assert (home['device'], home['inode']) == (prior_home['device'], prior_home['inode'])
    initial_entries = next(r['observed_entries'] for r in values(raw, 'SUPP05_EXPECTED') if r['folder'] == HOME)
    assert home['entries'] == [name for name in initial_entries if name != NAME]
    assert len(preserved) == 8 and values(readback, 'SUPP05_POSTCHECK_PRESERVED') == [preserved]
    assert values(raw, 'SUPP05_CLEANUP_COMPLETE') == [{'mode': 'apply'}]
    assert 'SUPP05_POSTCHECK_COMPLETE' in readback.splitlines()
    free = {(row['mount'], row['point']): row['available_bytes'] for row in values(raw, 'SUPP05_FREE')}
    final = {row['mount']: row['available_bytes'] for row in values(readback, 'SUPP05_POSTCHECK_FREE')}
    assert set(free) == {(m, phase) for m in MOUNTS for phase in ('before', 'after')} and set(final) == set(MOUNTS)

    paths = [HERE / 'RELEASE_CL722_SUPP05_CLEANUP_SCRIPT_r2.md', OUT / 'cleanup_apply_241.sh', apply_path, post_path,
             HERE / 'supp05_cleanup_postcheck_241.sh', OUT / 'applied_receipts.tsv', OUT / 'applied_scan.txt',
             HERE / 'DELIVERY_CL722_SUPPLEMENT_05_20261129.md', HERE / 'supp05_cleanup_closeout_report.py',
             apply_path.with_name('meta.json'), post_path.with_name('meta.json'),
             HERE / 'CLAIMS_RELEASE_CL722_SUPP05_CLEANUP_SCRIPT_r2_2.txt']
    table = '\n'.join(f"| `{m}` | {free[(m, 'before')]:,} | {free[(m, 'after')]:,} | {final[m]:,} |" for m in MOUNTS)
    entries = ', '.join(f'`{name}`' for name in home['entries'])
    target = HERE / 'DELIVERY_CL722_SUPPLEMENT_05_CLEANUP_CLOSEOUT_20261129.md'
    body = f'''# CL722 Supplement 05 cleanup closeout

Tier 1 - incorrect closeout evidence could misstate which files were removed or retained. The original wrapper receipts and this readback can be checked again.
Action: none

This closeout completes the cleanup that was pending in the partial delivery. The release and its adjoining PASS receipt bound the exact apply request. The existing pinned 241 wrapper ran it once from 23:16:21 to 23:16:22 Taipei time and returned 0 with empty stderr. Receipt 0186 records both file removals and the subsequent removal of the emptied Toshiba task directory. [C01][C02][C03][C06][C08][C10][C12]

The read-only recheck at 23:16:56 verified that `{TOSHIBA}` and `{HOME}/{NAME}` were absent. The `/home` task directory retained the same device and inode. Its entry list differs from the preflight by the test filename. The eight staged artifacts have matching device, inode, size and modification time. [C03][C04][C05][C09][C11]

Remaining `/home` task entries are {entries}. [C04]

| Mount | Before cleanup, available B | Immediately after, available B | Read-only recheck, available B |
| --- | ---: | ---: | ---: |
{table}

The immediate available-byte change on each mount was {free[(MOUNTS[0], 'after')] - free[(MOUNTS[0], 'before')]:,} B and {free[(MOUNTS[1], 'after')] - free[(MOUNTS[1], 'before')]:,} B, respectively. The later `/home` observation was {free[('/home', 'after')] - final['/home']:,} B lower on the shared filesystem. [C03][C04][C09]

The earlier GPU 1 findings stand as accepted in the release. No further process investigation was ordered. [C01][C08]

## Full cleanup stdout, receipt 0186 [C03][C10]

```text
{raw.rstrip()}
```

## Independent postcheck stdout, receipt 0187 [C04][C11]

```text
{readback.rstrip()}
```

```claims
'''
    lines = [f'C{idx:02} | sha | T5\\' + str(path.relative_to(T5)) + ' | ' + sha(path.read_bytes())
             for idx, path in enumerate(paths, 1)]
    with target.open('x', encoding='utf-8', newline='\n') as out:
        out.write(body + '\n'.join(lines) + '\n```\n')
    print('SUPP05_CLOSEOUT_PASS', sha(target.read_bytes()), target)


if __name__ == '__main__':
    main()
