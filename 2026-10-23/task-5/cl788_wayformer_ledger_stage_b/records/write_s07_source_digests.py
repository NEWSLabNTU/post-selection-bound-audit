"""List the exact original 241 cache and ledger identity files in the verified archive."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import tarfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('receipt', type=Path)
    args = parser.parse_args()
    receipt = json.loads(args.receipt.read_bytes())
    path = args.receipt.with_name('autobot_anchor_history.tar.gz')
    digest = sha256(path.read_bytes()).hexdigest()
    if digest != receipt['sha256']:
        raise ValueError(f'archive SHA observed={digest} expected={receipt["sha256"]}')
    with tarfile.open(path, 'r:gz') as archive:
        header = archive.extractfile('CACHE_HEADER.json').read()
        window_index = archive.extractfile('CACHE_WINDOWS.jsonl').read()
        manifest = json.load(archive.extractfile('INDEX.json'))
    source = receipt['source_identity']
    cache = manifest['cache']
    if (cache, sha256(header).hexdigest(), sha256(window_index).hexdigest(), manifest['ledgers']) != (
            source['cache'], source['header_file_sha256'], source['index_file_sha256'], source['ledgers']):
        raise ValueError('241 raw receipt and transferred source binding differ')
    rows = [(source['header_file_sha256'], cache + '/HEADER.json'),
            (source['index_file_sha256'], cache + '/WINDOWS.jsonl')]
    for seed, ledger in sorted(source['ledgers'].items()):
        rows.extend(((ledger['header_file_sha256'], ledger['path'] + '/HEADER.json'),
                     (ledger['index_file_sha256'], ledger['path'] + '/LEDGER.jsonl')))
    n_root = len(rows)
    cache_rows = (json.loads(line) for line in window_index.splitlines() if line.strip())
    by_window = {row['window_id']: row for row in cache_rows}
    for window in manifest['windows']:
        row = by_window[window['window_id']]
        if (row['meta_sha256'], row['npz_sha256']) != (window['original_meta_sha256'], window['original_npz_sha256']):
            raise ValueError('projected window binding differs from original index: ' + row['window_id'])
        rows.extend(((row['meta_sha256'], cache + '/' + row['meta_file']),
                     (row['npz_sha256'], cache + '/' + row['npz_file'])))
    path = args.receipt.with_name('AUTOBOT_SOURCE_SHA256_241.txt')
    with path.open('x', encoding='utf-8', newline='\n') as output:
        for digest, name in rows:
            output.write(digest + '  ' + name + '\n')
    print(f'S07_SOURCE_DIGESTS_PASS root_files={n_root} window_files={len(rows)-n_root} windows={len(by_window)}', flush=True)


if __name__ == '__main__':
    main()
