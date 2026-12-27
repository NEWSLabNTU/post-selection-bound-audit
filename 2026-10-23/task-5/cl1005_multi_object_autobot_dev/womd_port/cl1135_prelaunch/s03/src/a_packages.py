"""Item A of approval CL1158 (read only): were any files of the two packages outside the six identities changed since the
registered read first started?  Whole tree: digest over (path, content or link target), newest ctime, and every file or
folder whose ctime or mtime is not before the start.  A folder is listed too, because a removed file leaves only that trace.
usage: /usr/bin/python3 -I -S -B a_packages.py OWN_EMPTY_FOLDER OUT_JSON"""
import datetime
import hashlib
import json
import os
import sys

OWN, OUT = sys.argv[1:]
F = '/home/thsxw/cl436_womd_reader/formal_dev35_evo20/history/'
TREES = ['/home/thsxw/cl133/src/MetaDrive/metadrive', '/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/lib/python3.9/site-packages/scenarionet']
TZ = datetime.timezone(datetime.timedelta(hours=8))


def when(t):
    return datetime.datetime.fromtimestamp(t, TZ).isoformat(timespec='seconds')


def first_start():
    t = []
    for s in ('20261006', '20261007', '20261008'):
        with open(F + s + '.jsonl', encoding='utf-8') as f:
            t.append(datetime.datetime.fromisoformat(json.loads(f.readline())['time']).timestamp())
    return min(t)


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def tree(d, start):
    d = os.path.realpath(d)
    h, n, size, newest, name, late, late_dirs, out = hashlib.sha256(), 0, 0, 0.0, '', [], [], []

    def stop(e):
        raise e
    for top, dirs, files in os.walk(d, onerror=stop):
        dirs.sort()
        s = os.lstat(top)
        if max(s.st_ctime, s.st_mtime) >= start:
            late_dirs.append([os.path.relpath(top, d), when(s.st_ctime), when(s.st_mtime)])
        for x in sorted(files + [y for y in dirs if os.path.islink(os.path.join(top, y))]):
            p = os.path.join(top, x)
            s, rel = os.lstat(p), os.path.relpath(p, d)
            if os.path.islink(p):
                what = 'link ' + os.readlink(p)
                if not os.path.realpath(p).startswith(d + os.sep):
                    out.append([rel, os.path.realpath(p)])
            else:
                what, size = sha(p), size + s.st_size
            h.update(('%s\0%s\n' % (rel, what)).encode('utf-8', 'surrogateescape'))
            n += 1
            if s.st_ctime > newest:
                newest, name = s.st_ctime, rel
            if max(s.st_ctime, s.st_mtime) >= start:
                late.append([rel, when(s.st_ctime), when(s.st_mtime)])
    return {'real_path': d, 'sha256': h.hexdigest(), 'files': n, 'bytes': size, 'newest_ctime': when(newest) if n else None, 'newest_file': name,
            'late_files': late, 'late_folders': late_dirs, 'links_out_of_the_tree': out}


def good(r):
    return r['files'] > 0 and not r['late_files'] and not r['late_folders'] and not r['links_out_of_the_tree']


START = first_start()
print('first start of the registered read | expected 2026-12-06T00:07:31+08:00 | observed', when(START))
res = {t: tree(t, START) for t in TREES}
for t, r in res.items():
    print('\n' + t)
    for k, v in r.items():
        print('   %-22s %s' % (k, json.dumps(v if not isinstance(v, list) else {'count': len(v), 'first': v[:40]}, ensure_ascii=False)))
    print('   late files, late folders, links out of the tree | expected 0 0 0 | observed', len(r['late_files']), len(r['late_folders']), len(r['links_out_of_the_tree']), '|', 'OK' if good(r) else 'DIFFERENT')
with open(os.path.join(OWN, 'fresh.py'), 'x') as f:
    f.write('# made now\n')
neg = tree(OWN, START)
print('\nmust fail: own folder with one file made just now | expected late file fresh.py | observed', [x[0] for x in neg['late_files']], 'judged good:', good(neg))
ok = when(START) == '2026-12-06T00:07:31+08:00' and all(good(r) for r in res.values()) and [x[0] for x in neg['late_files']] == ['fresh.py'] and not good(neg)
with open(OUT, 'x', encoding='utf-8') as f:
    json.dump({'start': when(START), 'trees': res, 'negative': neg, 'good': ok}, f, indent=1)
print('A', 'PASS' if ok else 'STOP AND REPORT')
sys.exit(0 if ok else 1)
