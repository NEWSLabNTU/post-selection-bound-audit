"""CL968 supplement 07 acceptance check P2: the writer file imported at run time is the bound one (651d3030).
usage: python -I -B s07_p2check.py snap PATH OUT.json
         record sha256, inode, size, mtime_ns of PATH (OUT must not exist)
       python -I -B s07_p2check.py check RECEIPT.json PRE.json POST.json EXPECTED_SHA PLAN.json
PASS iff all hold:
  the build receipt (run_cl133_b1.py) has status BUILT and its modules['unitraj.datasets.base_dataset'] (the __file__ of
  the module object the writer subclassed, taken in the build process after import) equals PRE.path and the plan's
  provenance_base_dataset.path;
  the file at that receipt path, hashed now, has EXPECTED_SHA; PRE.sha == POST.sha == EXPECTED_SHA; inode, size and
  mtime_ns unchanged between PRE (before the build) and POST (after it);
  receipt provenance_base_sha256 == EXPECTED_SHA.
Must fail when another copy is imported (the receipt path differs, or the file there has another digest).
Prints the facts and the verdict.
"""
import hashlib, json, os, sys


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def snap(p):
    st = os.stat(p)
    return {'path': p, 'sha256': sha(p), 'ino': st.st_ino, 'size': st.st_size, 'mtime_ns': st.st_mtime_ns}


if sys.argv[1] == 'snap':
    path, out = sys.argv[2], sys.argv[3]
    if os.path.lexists(out):
        print('STOP: output exists'); sys.exit(2)
    s = snap(path)
    with open(out, 'x', encoding='utf-8') as f:
        json.dump(s, f, sort_keys=True)
    print('snap %s' % json.dumps(s, sort_keys=True))
    sys.exit(0)
rc_p, pre_p, post_p, want, plan_p = sys.argv[2:7]
rc = json.load(open(rc_p, encoding='utf-8'))
pre, post = json.load(open(pre_p, encoding='utf-8')), json.load(open(post_p, encoding='utf-8'))
plan = json.load(open(plan_p, encoding='utf-8'))
imp = (rc.get('modules') or {}).get('unitraj.datasets.base_dataset')
now = sha(imp) if imp and os.path.isfile(imp) else None
chk = {
    'receipt_status_BUILT': rc.get('status') == 'BUILT',
    'imported_path_equals_pre_path': imp == pre['path'],
    'imported_path_equals_plan_path': imp == plan['provenance_base_dataset']['path'],
    'imported_file_sha_now_expected': now == want,
    'pre_sha_expected': pre['sha256'] == want,
    'post_sha_expected': post['sha256'] == want,
    'stat_unchanged_pre_post': all(pre[k] == post[k] for k in ('path', 'ino', 'size', 'mtime_ns')),
    'receipt_provenance_base_sha_expected': rc.get('provenance_base_sha256') == want,
}
print('imported writer file (receipt): %s' % imp)
print('sha256 of that file now: %s' % now)
for k, v in chk.items():
    print('%-40s %s' % (k, v))
ok = all(chk.values())
print('P2 VERDICT: %s' % ('PASS' if ok else 'FAIL'))
sys.exit(0 if ok else 1)
