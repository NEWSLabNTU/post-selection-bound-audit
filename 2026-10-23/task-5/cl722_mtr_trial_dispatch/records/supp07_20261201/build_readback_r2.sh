nvidia-smi -L
set -euo pipefail
date -Ins
export LC_ALL=C
case $(hostname) in
    *241*) cd /home/thsxw/cl722_supp06_20261129 ;;
    *243*) cd /mnt/disk1/thsxw/cl722_supp06_20261129 ;;
    *) exit 20 ;;
esac
df -B1 --output=source,size,used,avail,target .
if [[ "$PWD" == /home/thsxw/* ]]; then
    df -B1 --output=source,size,used,avail,target /mnt/evo /mnt/toshiba
fi
/usr/bin/python3 -I -S -B - <<'PY'
import hashlib
import json
import os
import re
import subprocess
from collections import Counter
from datetime import datetime
from pathlib import Path


def output(marker, value):
    print(marker, json.dumps(value, sort_keys=True), flush=True)


def stamp(p):
    return datetime.fromtimestamp(p.stat().st_mtime).astimezone().isoformat(timespec='seconds')


def sizes(folder, files):
    result = {}
    for name in files:
        path = folder / name
        assert path.resolve(strict=True) == path and path.is_file()
        result[name] = path.stat().st_size
    return result


root = Path.cwd()
assert root.resolve(strict=True) == root
womd = root == Path('/home/thsxw/cl722_supp06_20261129')
expected = ('9c12bbdbb28e006afd42755215b92f2ec3dc4f346a4a6ad904674fef1f24a90f' if womd else
            '12070f48c2f491a09eca143988b9e982b89838c9b5dd3839a78854098158f036')
raw = (root / 'build_bindings.json').read_bytes()
sha = hashlib.sha256(raw).hexdigest()
work = json.loads(raw)['work']
output('SUPP07_BINDING', {'expected_sha256': expected, 'observed_sha256': sha,
       'expected_products': 100 if womd else 19, 'observed_products': len(work), 'uid': os.getuid(), 'root': str(root)})
assert sha == expected and len(work) == (100 if womd else 19)
mode = 'womd' if womd else 'nuplan'
if not womd:
    batch1 = Path('/mnt/disk1/thsxw/cl722_supp04_20261129')
    prior = batch1 / 'repack_result.json'
    info = json.loads(prior.read_bytes())
    files = dict(info['files']['lzf768'])
    files['record_digests.jsonl'] = {'bytes': (batch1 / 'record_digests.jsonl').stat().st_size,
                                    'sha256': info['digest_manifest_sha256']}
    assert sizes(batch1 / 'lzf768', ('0.h5', 'file_list.pkl')) == {k: files[k]['bytes'] for k in ('0.h5', 'file_list.pkl')}
    output('SUPP07_BATCH_ONE', {'label': 'train-s02-batch-0001', 'records': info['records'], 'files': files,
           'certificate': str(prior), 'certificate_mtime': stamp(prior), 'status': 'reused_verified'})

totals = Counter()
pending = []
for spec in work:
    label = spec['shard' if womd else 'batch']
    product = root / 'products' / label
    cert = product / 'complete.json'
    if not cert.is_file():
        pending.append(label)
        output('SUPP07_PRODUCT', {'label': label, 'status': 'pending', 'directory_present': product.is_dir()})
        continue
    content = cert.read_bytes()
    item = json.loads(content)
    build, pack = item['build'], item['pack']
    ref = spec['identity_rows' if womd else 'reference_rows']
    assert item['scope_sha256'] == sha and item['label'] == label and pack['records'] == build['mtr_count']
    assert (build['identity_rows' if womd else 'wayformer_count'] == ref and
            (womd or build['mtr_count'] == ref))
    pre = sizes(product / 'raw', ('0.h5', 'file_list.pkl'))
    post = sizes(product / 'lzf', ('0.h5', 'file_list.pkl', 'record_digests.jsonl'))
    assert pre['0.h5'] == build['raw_h5_bytes'] == pack['raw_h5_bytes']
    assert post == {k: v['bytes'] for k, v in pack['files'].items()}
    totals.update(complete=1, records=pack['records'], reference_rows=ref, raw_h5=pre['0.h5'], lzf_h5=post['0.h5'],
                  raw_products=sum(pre.values()), lzf_products=sum(post.values()))
    output('SUPP07_PRODUCT', {'label': label, 'status': 'verified', 'records': pack['records'],
           'reference_rows': ref, 'raw': pre, 'files': pack['files'], 'certificate_sha256': hashlib.sha256(content).hexdigest(),
           'certificate_mtime': stamp(cert), 'build_seconds': build['build_wall_seconds'], 'pack_seconds': pack['verified_wall_seconds']})

log = root / 'build.log'
lines = log.read_text(encoding='utf-8', errors='replace').splitlines()
start = [json.loads(l.split(' ', 1)[1]) for l in lines if l.startswith('SUPP06_BUILD_START ')]
terminal = [json.loads(l.split(' ', 1)[1]) for l in lines if l.startswith('SUPP06_BUILD_COMPLETE ')]
launcher = int((root / 'build.pid').read_text().strip())
assert len(start) >= 1 and all(s['mode'] == mode and s['manifest_sha256'] == sha for s in start)
if terminal:
    prior_count = 0 if womd else info['records']
    expected_terminal = {'mode': mode, 'records': totals['records'] + prior_count}
    output('SUPP07_TERMINAL_COMPARE', {'pending': pending, 'reused_records': prior_count,
           'expected': expected_terminal, 'observed': terminal[-1]})
    assert not pending and terminal[-1] == expected_terminal
seen = []
proc = subprocess.check_output(['ps', '-u', str(os.getuid()), '-o', 'pid=,ppid=,stat=,etime=,args='], text=True)
for line in proc.splitlines():
    pid, parent, state, elapsed, args = line.split(None, 4)
    if int(pid) == os.getpid() or int(parent) == os.getpid():
        continue
    if re.search(r'\b(?:supp06_build_train|supp06_womd_eval_history_241|supp06_womd_train_extra_keys_241)\.py\b', args) or (
            str(root) + '/products/' in args and re.search(r'\b(?:dd|mtr_build\.py|run_measured\.py)\b', args)):
        seen.append({'pid': int(pid), 'ppid': int(parent), 'state': state, 'elapsed': elapsed, 'command': args})
output('SUPP07_BUILD_SUMMARY', {'mode': mode, 'products': len(work), 'pending': pending, **totals,
       'launch_pid': launcher, 'worker_pids_seen_at_start': [r['pid'] for r in start], 'terminal': terminal,
       'log_last': lines[-1], 'log_mtime': stamp(log), 'own_related_processes': seen})
PY
date -Ins
