"""CL999A supplement 04, read-only on 241: the loader-spec fields of the CL999D cache and ledger headers.

Reads only W/cache/HEADER.json and W/ledger_s<system>/HEADER.json (never WINDOWS.jsonl, LEDGER.jsonl or any shard)
and the frozen cl131 package (for its sha256_json and tools_sha256). Prints selected fields only: split, store,
version, batch size, tool digests, cache-header bindings and the checkpoint identity (file digest and base name).
usage: python -I -B header_fields_01.py W FIT
"""
import hashlib
import json
import os
import sys

W, FIT = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(FIT, 'frozen/cl131'))
from cl131 import common  # noqa: E402  (frozen v5 copy, read only)


def file_sha(path):
    with open(path, 'rb') as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def main():
    out = {'frozen_cl131_tools_sha256': common.tools_sha256()}
    cache_header_path = os.path.join(W, 'cache', 'HEADER.json')
    cheader = common.load_json(cache_header_path)
    out['cache'] = {'header_file_sha256': file_sha(cache_header_path),
                    'header_canonical_sha256': common.sha256_json(cheader),
                    'split': cheader.get('split'), 'tools_sha256': cheader.get('tools_sha256'),
                    'version': cheader.get('version'), 'header_keys': sorted(cheader)}
    for system in ('20261006', '20261007', '20261008'):
        path = os.path.join(W, 'ledger_s' + system, 'HEADER.json')
        lh = common.load_json(path)
        model = lh.get('model', {})
        out['ledger_' + system] = {
            'header_file_sha256': file_sha(path), 'split': lh.get('split'), 'store': lh.get('store'),
            'version': lh.get('version'), 'batch_size': lh.get('batch_size'), 'tools_sha256': lh.get('tools_sha256'),
            'cache_header_sha256': lh.get('cache_header_sha256'),
            'checkpoint_sha256': model.get('checkpoint_sha256'),
            'checkpoint_filename': os.path.basename(model.get('checkpoint_path', '')),
            'matmul_precision': model.get('matmul_precision'), 'deterministic': model.get('deterministic'),
            'header_keys': sorted(lh), 'model_keys': sorted(model)}
    print(json.dumps(out, indent=1, sort_keys=True))


if __name__ == '__main__':
    main()
