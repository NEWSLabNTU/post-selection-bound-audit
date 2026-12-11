# CL536 package evidence: would the batches already on 142 pass what comes after the release?  Read-only (note 02 A.1); nothing is hashed
# that is large, nothing is written, no signal.  Reads training file lists (keys and h5_path only; no value is printed), markers and named files.
# Real entry functions are used where they need no torch: check_read_layout, map_h5_paths, build_manifest, check_membership.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo "NOW $(date -Iseconds)"
cd /home/thsxw/wf_train/entry || exit 4
nice -n 19 timeout 900 /home/thsxw/cl464/venv310/bin/python -B - <<'PREFREEZE'
import collections
import hashlib
import json
import os
import pickle
import re
import sys


def hook(event, args):
    if event == 'open':
        path, mode, flags = args
        if isinstance(path, int) or str(path) == '/dev/null':
            return
        write = (set(mode) & set('wax+')) if isinstance(mode, str) else (flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC))
        if write:
            raise PermissionError('read-only probe: open for writing %s' % path)
    elif event in ('os.mkdir', 'os.rename', 'os.remove', 'os.rmdir', 'os.symlink', 'os.link', 'os.truncate', 'subprocess.Popen', 'os.system'):
        raise PermissionError('read-only probe: %s' % event)


sys.addaudithook(hook)
W, T = '/home/thsxw/wf_train', '/tmp3/thsxw_wf'
L, MK, XM = T + '/repack/lzf', T + '/repack/markers', T + '/xfer/markers'
sys.path.insert(0, W + '/entry')
import entry_samples  # noqa: E402
import train_entry  # noqa: E402

TOTAL, bad = 705832, []


def item(name, ok, seen=''):
    print('%s %s | observed %s' % ('OK  ' if ok else 'DIFF', name, seen), flush=True)
    if not ok:
        bad.append(name)


data = open(W + '/refs/autobot_formal-s20261007-v1.json', 'rb').read()
item('AutoBot reference pinned', hashlib.sha256(data).hexdigest() == '4e2cc2363f3483132830b1ac4e94c13fe574d757d9beec197b04af2106160a3f', len(data))
auto = {re.search(r'batch-(\d{4})', r['root_id']).group(1): r['h_count'] for r in json.loads(data.decode())['fields']['train_roots']['value']}
gate = {k: v['value'] for k, v in json.load(open(W + '/configs/gate2b_s1_pin.json'))['fields'].items()}

marks = sorted(os.listdir(MK))
prods = sorted((n[:-3] for n in marks if n.endswith('.ok')), key=lambda p: p.split('-batch-')[1][:4])
running = {n[:-8] for n in marks if n.endswith('.running')} - {'HOLD_CL522'}
batches = [re.match(r'^train-s02-batch-(\d{4})-wayformer-full(?:-a\d+)?$', p) for p in prods]
item('product names', all(batches), prods)
batches = [m.group(1) for m in batches if m]
item('each batch once', len(set(batches)) == len(prods) == len(batches), batches)
dirs = {n for n in os.listdir(L) if n.startswith('train-s02-batch-') and os.path.isdir(os.path.join(L, n))}
item('lzf directories are the products', set(prods) <= dirs <= set(prods) | running, sorted(dirs ^ set(prods)))


class Built:
    pass


ds = Built()
ds.data_loaded, ds.data_loaded_keys = {}, []
roots, expected_rows = [], []
for p, b in zip(prods, batches):
    d = os.path.join(L, p)
    ok_lines = dict(x.split(' ', 1) for x in open(os.path.join(MK, p + '.ok')).read().splitlines() if x.startswith(('REPACK ', 'VERIFY ')))
    v, k = json.loads(ok_lines.get('VERIFY', '{}')), json.loads(ok_lines.get('REPACK', '{}'))
    raw = open(os.path.join(MK, p + '.ok')).read()
    xm = os.path.join(XM, p + '.verified')
    receipt = open(xm).read().strip() if os.path.isfile(xm) else ''
    listing = pickle.load(open(os.path.join(d, 'file_list.pkl'), 'rb'))
    n = len(listing)
    item(b + ' records equal AutoBot', n == auto[b] == v.get('groups_compared'), (n, auto[b], v.get('groups_compared')))
    item(b + ' verification 0 differences', v.get('differences') == 0 and '"differences": 0' in raw, v.get('differences'))
    item(b + ' ok line as a shell can read it', re.search(r'"groups_compared": %d[,}]' % auto[b], raw) is not None
         and '"dst": "%s/0.h5"' % d in raw, len(raw))
    item(b + ' repack destination', k.get('dst') == os.path.join(d, '0.h5'), k.get('dst'))
    size = os.path.getsize(os.path.join(d, '0.h5'))
    item(b + ' h5 size as repacked', k.get('dst_bytes') == size, (k.get('dst_bytes'), size))
    item(b + ' receipt marker', re.match(r'^[0-9a-f]{64}$', receipt) is not None, receipt[:16])
    prefix = 'train-s02-batch-%s_sample-' % b
    wrong = sum(1 for key in listing if not key.startswith(prefix))
    item(b + ' key prefix', wrong == 0, wrong)
    for key, info in listing.items():
        if key not in ds.data_loaded:
            ds.data_loaded_keys.append(key)
        ds.data_loaded[key] = {'h5_path': info['h5_path']}
        expected_rows.append({'root_id': p, 'artifact_sha256': '0' * 64, 'h5_name': '0.h5', 'record_key': key})
    roots.append({'root_id': p, 'artifact_sha256': '0' * 64, 'train_data_path': '%s/lzf' % p, 'h5_dir': d, 'h_count': n})
    del listing
item('keys distinct across batches', len(ds.data_loaded_keys) == len(expected_rows), (len(ds.data_loaded_keys), len(expected_rows)))
try:
    train_entry.check_read_layout({'train_roots': roots, 'cache_path': os.path.dirname(L)})
    item('entry check_read_layout', True, 'no refusal')
except Exception as exc:
    item('entry check_read_layout', False, repr(exc))
mapped = entry_samples.map_h5_paths(ds, roots, gate['h5_path_map'])
item('entry map_h5_paths', not mapped['problems'], mapped['problems'][:3])
try:
    rows = entry_samples.build_manifest(ds, roots)
    problems = entry_samples.check_membership(rows, expected_rows, roots)
    item('entry build_manifest and check_membership', not problems, problems[:3])
    item('manifest bytes per record', True, '%.2f' % (len(entry_samples.manifest_bytes(rows)) / max(len(rows), 1)))
except Exception as exc:
    item('entry build_manifest and check_membership', False, repr(exc)[:300])
print('PREFREEZE products=%d records=%d of %d differences=%d %s' % (len(prods), len(expected_rows), TOTAL, len(bad), bad), flush=True)
raise SystemExit(1 if bad else 0)
PREFREEZE
echo "PREFREEZE_EXIT rc=$?"
