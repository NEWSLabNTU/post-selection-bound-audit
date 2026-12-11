"""CL471: frozen sample manifest and frozen root record for a list of lzf roots (label-free: record keys from file_list.pkl only).
Rows follow entry_samples.ROW_KEYS / canonical_row; membership is checked root by root as a multiset, so row order carries no meaning.
Each root gets an acceptance basis file stating why it is training input: CL447 PASS receipt manifest, the 142 manifest recomputed equal to it,
and the lzf repack verified element-wise with 0 differences.
usage: python make_frozen.py ENTRY_DIR OUT_DIR TAG PRODUCT [PRODUCT ...]
"""
import hashlib, json, os, pickle, sys

entry_dir, out_dir, tag, products = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
sys.path.insert(0, entry_dir)
import entry_samples  # noqa: E402

L = '/tmp3/thsxw_wf/repack/lzf'
XM = '/tmp3/thsxw_wf/xfer/markers'
RM = '/tmp3/thsxw_wf/repack/markers'


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


os.makedirs(out_dir, exist_ok=True)
rows, roots, train_roots = [], [], []
for p in products:
    d = os.path.join(L, p)
    h5, fl = os.path.join(d, '0.h5'), os.path.join(d, 'file_list.pkl')
    art, fls = sha(h5), sha(fl)
    with open(fl, 'rb') as f:
        listing = pickle.load(f)
    keys = list(listing.keys())
    assert len(set(keys)) == len(keys)
    for k in keys:
        rows.append({'root_id': p, 'artifact_sha256': art, 'h5_name': '0.h5', 'record_key': k})
    basis = {'schema': 'cl471-root-acceptance-v1', 'root_id': p, 'lzf_h5_sha256': art, 'file_list_sha256': fls, 'records': len(keys),
             'receipt_manifest_sha256_matched_on_142': open(os.path.join(XM, p + '.verified')).read().strip(),
             'repack_verification': open(os.path.join(RM, p + '.ok')).read().strip().splitlines(),
             'statement': 'CL447 PASS receipt; whole product dir manifest recomputed on 142 equal to the receipt; lzf repack element-wise equal (0 differences)'}
    bpath = os.path.join(out_dir, 'acceptance_%s.json' % p)
    with open(bpath, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(basis, f, ensure_ascii=False, indent=1, sort_keys=True)
    roots.append({'root_id': p, 'artifact_sha256': art, 'file_list_sha256': fls, 'h5_name': '0.h5',
                  'acceptance': {'state': 'ACCEPTED', 'basis': {'path': bpath, 'sha256': sha(bpath)}}})
    train_roots.append({'root_id': p, 'artifact_sha256': art, 'train_data_path': '%s/lzf' % p, 'h5_dir': d,
                        'h_count': len(keys), 'max_data_num': None, 'starting_frame': 0})
mpath = os.path.join(out_dir, 'frozen_h_manifest_%s.jsonl' % tag)
with open(mpath, 'wb') as f:
    f.write(entry_samples.manifest_bytes(rows))
rpath = os.path.join(out_dir, 'frozen_roots_%s.json' % tag)
with open(rpath, 'w', encoding='utf-8', newline='\n') as f:
    json.dump({'schema': 'cl471-frozen-roots-v1', 'roots': roots}, f, ensure_ascii=False, indent=1, sort_keys=True)
tpath = os.path.join(out_dir, 'train_roots_%s.json' % tag)
with open(tpath, 'w', encoding='utf-8', newline='\n') as f:
    json.dump(train_roots, f, ensure_ascii=False, indent=1, sort_keys=True)
print(json.dumps({'manifest': mpath, 'manifest_sha256': sha(mpath), 'rows': len(rows), 'roots_record': rpath, 'roots_sha256': sha(rpath),
                  'train_roots': tpath, 'per_root': {r['root_id']: r['h_count'] for r in train_roots}}))
