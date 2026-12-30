"""Build the reviewed ordinary AutoBot runtime listing, without following data locators."""

import csv
import hashlib
import io
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[6]
COMMON = 'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next'
TABLE = f'{COMMON}/supervisor/records/runtime_open.tsv'
TABLE_SHA = 'bf3f4c1e7d95d035240cabd4998026e9c778f14c0bf745070f7510ca14e5af33'
EXTRA = {
    f'{COMMON}/records/deps_next.tsv': '4c7e7ada176354f2fd2a99a6c589f794feda57b57f5c7cada7dbaa9c5bd99d01',
    (HERE.parent / 'next/autobot_c436_owner_r2.py').relative_to(ROOT).as_posix():
        '3ccc6ddeeadb747d71d5ba6b535a7b470cb40fac82cd10ec8280fa43f99e26c3',
}
REFERENCES = {'autobot_source_29i_r2.py', 'rebuild_s0_29i.py', 'adapters.py', 'features.py'}


def read_checked(relative, digest):
    path = ROOT / relative
    if not (path.is_file() and path.resolve() == path):
        raise ValueError('not an ordinary named source')
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError('not the reviewed source bytes')
    return data


def main():
    roster = read_checked(TABLE, TABLE_SHA).decode('utf-8-sig')
    rows = {}
    for row in csv.DictReader(io.StringIO(roster), delimiter='\t'):
        name = row['source']
        if row['cell'] not in ('both', 'AutoBot'):
            continue
        if row['role'] == 'ab_owner_reference' and Path(name).name not in REFERENCES:
            continue
        if not name.endswith('.py') or name in rows:
            raise ValueError('unexpected common runtime row')
        rows[name] = row['sha256']
    rows.update(EXTRA)
    for name, digest in rows.items():
        read_checked(name, digest)
    worker = (HERE / 'worker_ab_29j.py').relative_to(ROOT).as_posix()
    rows[worker] = hashlib.sha256((ROOT / worker).read_bytes()).hexdigest()
    with (HERE / 'AB_29J_STAGE.tsv').open('x', newline='', encoding='utf-8') as out:
        table = csv.writer(out, delimiter='\t', lineterminator='\n')
        table.writerow(('path', 'sha256'))
        table.writerows(sorted(rows.items()))
    print(f'approved ordinary runtime entries={len(rows)}')


if __name__ == '__main__':
    main()
