"""CL999D thin 7b entry for the CL131 label-free cache (dispatch CL999D 74e125e6..., section 0 item 2).

The bound CL131 command line accepts only dev, train and synthetic. The spec (6.2 item 2) requires the held-out cache
to go through an explicitly authorized 7b entry, never a renamed open split. This entry does the following:

1. Checks the signed approval record and its signed draft by digest. The digests are embedded below and must also
   equal the digests given on the command line.
2. Checks the window set against the protected-build safe keys (qualified keys only, the bound stage-2 serializer).
   The set must be equal: none missing, none extra.
3. Calls cache_build.build_cache unchanged with split 'ho7b'. Its per-window log, which names windows, is discarded.

split 'dev' takes the same route without the approval check. It serves the dev positive and negative controls. The
header is built exactly as cache_build.main builds it, so a dev run reproduces the formal dev cache bytes.

Every check runs before the output directory is created. A refusal writes nothing and exits 3.
Printed output: digests, counts and verdicts only, no window or recording names.

usage: python -B ho7b_cache_entry.py --split {dev,ho7b} ...   (run from any cwd; imports come from this file's dir)
"""
import argparse
import csv
import hashlib
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from cl131 import cache_build as CB          # noqa: E402  bound module, unchanged
from cl131 import native_rows as NR          # noqa: E402
from cl131.common import guard_path, sha256_file, tools_sha256  # noqa: E402

APPROVAL_SHA256 = {'draft': '816d8a181895559d414bc02c273c9560529da8ec8d71855f975a89e69a49e11f',
                   'signed': '14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a'}
AUTHORIZED_SPLIT = 'ho7b'
OPEN_SPLITS = ('dev', 'train', 'synthetic')
ANCHOR_KEYS_SHA256 = '4f8ba77c4cf30c066eadf61521e67a4c8163e0f5a51079e4363d0a6efac9b42e'   # stage-2 serializer
TOOLS_SHA256 = '914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26'         # CL131 package, formal runs


class Refused(Exception):
    pass


def load_anchor_keys():
    path = os.path.join(HERE, 'anchor_keys_v1.py')
    if sha256_file(path) != ANCHOR_KEYS_SHA256:
        raise Refused('anchor_keys_v1.py digest is not the bound stage-2 serializer')
    spec = importlib.util.spec_from_file_location('anchor_keys_v1', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.key


def check_approval(a):
    for k in ('draft', 'signed'):
        given = getattr(a, 'approval_%s_sha256' % k)
        if given != APPROVAL_SHA256[k]:
            raise Refused('approval %s digest given on the command line is not the signed %s' % (k, APPROVAL_SHA256[k][:8]))
        path = getattr(a, 'approval_%s' % k)
        if not path or not os.path.isfile(path) or sha256_file(path) != APPROVAL_SHA256[k]:
            raise Refused('approval %s file missing or its digest is not the signed %s' % (k, APPROVAL_SHA256[k][:8]))


def check_window_set(windows, safe_keys_path, safe_keys_sha256, key):
    if sha256_file(safe_keys_path) != safe_keys_sha256:
        raise Refused('safe keys file digest differs from the given value')
    with open(guard_path(safe_keys_path), encoding='utf-8') as f:
        rows = json.load(f)
    qualified = {r['key'] for r in rows if r.get('qualified') is True}
    if len(qualified) != sum(1 for r in rows if r.get('qualified') is True):
        raise Refused('safe keys hold duplicate qualified keys')
    mine = [key(w['recording_id'], w['anchor_us'], w['window_id'].rsplit('|', 1)[1]) for w in windows]
    if len(set(mine)) != len(mine):
        raise Refused('window set holds duplicate keys')
    extra, missing = len(set(mine) - qualified), len(qualified - set(mine))
    if extra or missing:
        raise Refused('window set differs from the qualified safe keys: %d not in safe keys, %d safe keys not in the set'
                      % (extra, missing))
    return {'windows': len(mine), 'safe_keys_rows': len(rows), 'qualified': len(qualified)}


def main(argv=None):
    ap = argparse.ArgumentParser(description='CL999D thin 7b entry for the CL131 cache')
    ap.add_argument('--split', required=True, choices=('dev', AUTHORIZED_SPLIT))
    ap.add_argument('--out', required=True)
    ap.add_argument('--window-list', required=True)
    ap.add_argument('--scene-manifest', required=True)
    ap.add_argument('--scene-root')
    ap.add_argument('--provenance', required=True)
    ap.add_argument('--h5', required=True)
    ap.add_argument('--h5-sha256', required=True)
    ap.add_argument('--read-config', required=True)
    ap.add_argument('--unitraj-root', required=True)
    ap.add_argument('--provenance-base-dataset', required=True)
    ap.add_argument('--provenance-base-dataset-sha256', required=True)
    ap.add_argument('--windows', help='file with one window id per line (subset, in this order)')
    ap.add_argument('--first', type=int)
    ap.add_argument('--safe-keys', help='required for ho7b; for dev optional (controls)')
    ap.add_argument('--safe-keys-sha256')
    ap.add_argument('--approval-draft')
    ap.add_argument('--approval-signed')
    ap.add_argument('--approval-draft-sha256')
    ap.add_argument('--approval-signed-sha256')
    a = ap.parse_args(argv)
    report = {'split': a.split, 'out_existed_before': os.path.exists(a.out)}
    try:
        if a.split in OPEN_SPLITS and a.split != 'dev':
            raise Refused('only dev and the authorized split are accepted')
        if a.split == AUTHORIZED_SPLIT:
            check_approval(a)
            if not a.safe_keys or not a.safe_keys_sha256:
                raise Refused('ho7b needs the safe keys and their digest')
        elif any((a.approval_draft, a.approval_signed, a.approval_draft_sha256, a.approval_signed_sha256)):
            raise Refused('approval arguments belong to the authorized split only')
        if tools_sha256() != TOOLS_SHA256:
            raise Refused('CL131 package digest is not the formal one')
        for p in (a.out, a.window_list, a.scene_manifest, a.provenance, a.h5, a.read_config):
            guard_path(p)
        if report['out_existed_before']:
            raise Refused('output directory exists; use a new one')
        if sha256_file(a.read_config) != NR.READ_CONFIG_SHA256:
            raise Refused('read config digest is not the bound one')
        windows = CB.read_window_list(a.window_list)
        if a.windows:
            want = [l.strip() for l in open(a.windows, encoding='utf-8') if l.strip()]
            by = {w['window_id']: w for w in windows}
            if any(x not in by for x in want):
                raise Refused('the window subset names a window that is not in the window list')
            windows = [by[x] for x in want]
        if a.first:
            windows = windows[:a.first]
        if a.safe_keys:
            report['window_set'] = check_window_set(windows, a.safe_keys, a.safe_keys_sha256, load_anchor_keys())
        manifest = CB.read_manifest(a.scene_manifest)
        if any((w['recording_id'], w['anchor_us']) not in manifest for w in windows):
            raise Refused('a window has no scene in the manifest')
        h5_sha = sha256_file(a.h5)
        if h5_sha != a.h5_sha256:
            raise Refused('H5 digest differs')
        native_cls, native_sha = NR.load_native_class(a.unitraj_root, a.provenance_base_dataset,
                                                      a.provenance_base_dataset_sha256)
    except Refused as exc:
        report.update(verdict='REFUSED', reason=str(exc), out_exists_after=os.path.exists(a.out))
        print(json.dumps(report, sort_keys=True))
        return 3
    header = {'split': a.split, 'window_list_sha256': sha256_file(a.window_list),
              'scene_manifest_sha256': sha256_file(a.scene_manifest), 'provenance_sha256': sha256_file(a.provenance),
              'h5_path': a.h5, 'h5_sha256': h5_sha, 'read_config_sha256': NR.READ_CONFIG_SHA256,
              'native_base_dataset_sha256': native_sha}
    source = CB.H5InputSource(a.h5)
    try:
        stats = CB.build_cache(a.out, windows, manifest, CB.read_provenance(a.provenance), source, native_cls,
                               CB.load_json(a.read_config), header, a.scene_root, log=lambda _line: None)
    finally:
        source.close()
    report.update(verdict='BUILT', stats=stats, windows=len(windows),
                  h5_fields_opened=sorted({f for _, f in source.opened}),
                  header_sha256=sha256_file(os.path.join(a.out, 'HEADER.json')),
                  windows_index_sha256=sha256_file(os.path.join(a.out, 'WINDOWS.jsonl')))
    print(json.dumps(report, sort_keys=True))
    return 0


if __name__ == '__main__':
    sys.exit(main())
