"""Q-2 of ruling CL1145 (read only, no GPU): is everything the native branch depends on the same now as in the registered
read of 12-06?  Six items, path and digest on both sides.  "then" comes from files the registered read itself bound or that
were written just before it; "now" comes from this formal config and from the bytes on disk today.  For source trees whose
files were not all digested then, the extra fact used is the time of the last change of any file in the tree (ctime), which
must lie before the read started.  The six comparisons are then repeated six times, each with one digit of one item changed.
usage: python -I -B q2_identity.py CONFIG_REAL CONFIG_REAL_SHA SCAN_RELEASE_PATH SCAN_RELEASE_SHA READBACK_1205_JSON OUT_JSON"""
import copy
import datetime
import glob
import hashlib
import importlib.metadata as im
import json
import os
import sys

CFG, CFG_SHA, REL, REL_SHA, BACK, OUT = sys.argv[1:]
F = '/home/thsxw/cl436_womd_reader/formal_dev35_evo20'


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def load(p, want=None):
    if want and sha(p) != want:
        raise SystemExit('digest of %s differs from the one that binds it' % p)
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def lines(p):
    with open(p, encoding='utf-8') as f:
        return [json.loads(x) for x in f if x.strip()]


def when(t):
    return datetime.datetime.fromtimestamp(t, datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec='seconds')


def tree(d):
    """digest over (relative path, kind, content digest or link target) of every file; newest ctime"""
    h, n, newest, name = hashlib.sha256(), 0, 0.0, ''
    for top, dirs, files in os.walk(d):
        dirs.sort()
        for x in sorted(files + [y for y in dirs if os.path.islink(os.path.join(top, y))]):
            p = os.path.join(top, x)
            s = os.lstat(p)
            what = 'link ' + os.readlink(p) if os.path.islink(p) else sha(p)
            h.update(('%s\0%s\n' % (os.path.relpath(p, d), what)).encode('utf-8', 'surrogateescape'))
            n += 1
            if s.st_ctime > newest:
                newest, name = s.st_ctime, os.path.relpath(p, d)
    return {'sha256': h.hexdigest(), 'files': n, 'newest_ctime': newest, 'newest_file': name}


ours = load(CFG, CFG_SHA)
launch = load(F + '/bindings/FORMAL_LAUNCH.json')                        # what the registered controller was started with
reg = load(launch['config']['path'], launch['config']['sha256'])
manifest = load(launch['code_manifest']['path'], launch['code_manifest']['sha256'])
pre = load(F + '/audit/FORMAL_PRELAUNCH.json')
back = load(BACK)
hist = {s: lines('%s/history/%s.jsonl' % (F, s)) for s in ('20261006', '20261007', '20261008')}
START = min(datetime.datetime.fromisoformat(h[0]['time']).timestamp() for h in hist.values())
src = back['source_bytes']
now_tree = {'unitraj': tree(ours['real']['unitraj_root']), 'stage0': tree(ours['real']['stage0_code'])}
env_sh = '/home/thsxw/cl131/cl1005_multiobj/womd/v4/env.sh'                  # the formal caller loads it and then says "python"
first = [x for x in open(env_sh, encoding='utf-8').read().split() if x.startswith('PATH=')][0][5:].split(':')[0]
py = os.path.join(first, 'python')
env_dir = os.path.dirname(os.path.dirname(py))
env_tree = tree(env_dir)
rr = reg['formal_root']


def files_then(root):
    return {v['path']: v['sha256'] for v in src.values() if v['path'].startswith(root + '/')}


def unchanged(t):
    return 'no file changed since ' + when(t['newest_ctime']) if t['newest_ctime'] < START else 'CHANGED after the read: ' + t['newest_file']


sys.path.insert(0, ours['reader_pkg'])
from womdr import release as RL  # noqa: E402
now_code = RL.code_tree(ours['reader_pkg'])
ut, st = files_then(reg['real']['unitraj_root']), files_then(reg['real']['stage0_code'])
items = {
    '1 cache and its index': (
        {'dir': reg['cache']['dir'], 'windows': reg['cache']['expected_n'], 'index_sha256': reg['cache']['index_sha256']},
        {'dir': ours['cache']['dir'], 'windows': ours['cache']['expected_n'], 'index_sha256': sha(ours['cache']['dir'] + '/WINDOWS.jsonl')}),
    '2 list to scan': (
        {'release': launch['release']['path'], 'release_sha256': launch['release']['sha256'], 'windows': os.path.realpath(os.path.join(rr, reg['stage0'][0])), 'windows_sha256': reg['stage0'][1],
         'excluded': os.path.realpath(os.path.join(rr, reg['excluded'][0])), 'excluded_sha256': reg['excluded'][1]},
        {'release': REL, 'release_sha256': sha(REL), 'windows': os.path.realpath(ours['stage0'][0]), 'windows_sha256': sha(ours['stage0'][0]), 'excluded': os.path.realpath(ours['excluded'][0]), 'excluded_sha256': sha(ours['excluded'][0])}),
    '3 UniTraj source tree': (
        {'path': reg['real']['unitraj_root'], 'digested_on_1205': ut, 'since_the_read': 'no file changed since ' + when(now_tree['unitraj']['newest_ctime'])},
        {'path': ours['real']['unitraj_root'], 'digested_on_1205': {p: sha(p) for p in ut}, 'since_the_read': unchanged(now_tree['unitraj'])}),
    '4 Stage0 code': (
        {'path': reg['real']['stage0_code'], 'digested_on_1205': st, 'since_the_read': 'no file changed since ' + when(now_tree['stage0']['newest_ctime'])},
        {'path': ours['real']['stage0_code'], 'digested_on_1205': {p: sha(p) for p in st}, 'since_the_read': unchanged(now_tree['stage0'])}),
    '5 interpreter environment': (
        {'python': os.path.realpath(back['python']), 'python_sha256': pre['interpreter_sha256'], 'version': manifest['versions']['python'], 'packages': back['versions'], 'since_the_read': 'no file changed since ' + when(env_tree['newest_ctime'])},
        {'python': os.path.realpath(py), 'python_sha256': sha(py), 'version': sys.version.split()[0], 'packages': {k: im.version(k) for k in back['versions']}, 'since_the_read': unchanged(env_tree)}),
    '6 reader package': (
        {'path': os.path.dirname(reg['frozen_dir']), 'files': {k: v for k, v in manifest['files'].items() if not k.startswith('/')}},
        {'path': ours['reader_pkg'], 'files': {k: sha(os.path.join(ours['reader_pkg'], k)) if os.path.isfile(os.path.join(ours['reader_pkg'], k)) else 'absent' for k in manifest['files'] if not k.startswith('/')}}),
}
outside = {k: v for k, v in manifest['files'].items() if k.startswith('/')}
extra = {'code_outside_the_package_equal': {k: sha(k) == v for k, v in outside.items()},
         'tree_digest_of_our_config_equals_disk': hashlib.sha256(json.dumps(now_code, sort_keys=True).encode()).hexdigest() == ours['reader_tree_sha256'],
         'scan_release_argument_equals_disk': sha(REL) == REL_SHA,
         'our_config_digests_equal_registered': [ours['cache']['index_sha256'] == reg['cache']['index_sha256'], ours['stage0'][1] == reg['stage0'][1], ours['excluded'][1] == reg['excluded'][1]],
         'child_uses_the_same': [ours['child']['unitraj_root'] == reg['real']['unitraj_root'], ours['child']['cache'] == reg['cache']['dir'], ours['child']['cache_index_sha256'] == reg['cache']['index_sha256']]}


def differences(table):
    return [k for k, (then, now) in table.items() if then != now]


def mutate(x):
    """change one hex digit of the first 64-digit digest found on the "now" side"""
    for k, v in x.items():
        if isinstance(v, dict) and mutate(v):
            return True
        if isinstance(v, str) and len(v) == 64 and all(c in '0123456789abcdef' for c in v):
            x[k] = v[:-1] + ('0' if v[-1] != '0' else '1')
            return True
    return False


print('registered read: first start', when(START), '| registered config', launch['config']['sha256'], '| ours', CFG_SHA)
for k, (then, now) in items.items():
    print('\n' + k, 'SAME' if then == now else 'DIFFERENT')
    for f in then:
        a, b = then[f], now[f]
        if isinstance(a, dict) and len(a) > 6:
            print('   %-18s %d entries then, %d now, equal %s' % (f, len(a), len(b), a == b))
        else:
            print('   %-18s then %s' % (f, json.dumps(a)))
            print('   %-18s now  %s' % ('', json.dumps(b)))
for k, t in dict(now_tree, environment=env_tree).items():
    print('\ntree digest today', k, t['sha256'], 'files', t['files'], '| newest ctime', when(t['newest_ctime']), t['newest_file'], '| before the read', t['newest_ctime'] < START)
print('\nextra', json.dumps(extra))
neg = {}
for k in items:
    t = copy.deepcopy(items)
    if not mutate(t[k][1]):
        raise SystemExit('nothing to change in ' + k)
    neg[k] = differences(t)
    print('must fail, one digit of one digest changed in "%s" -> reported as different: %s' % (k, neg[k]))
res = {'differences': differences(items), 'negatives_right': all(neg[k] == sorted(set([k] + differences(items))) for k in items),
       'extra_all_true': all(extra['code_outside_the_package_equal'].values()) and extra['tree_digest_of_our_config_equals_disk'] and extra['scan_release_argument_equals_disk'] and all(extra['our_config_digests_equal_registered'] + extra['child_uses_the_same'])}

# what the registered read left behind about its native branch; identities and counts only, no result is read
print('\nregistered read, per seed')
rec, status = {}, load(F + '/run-root/run/STATUS.json')['seeds']
pre_ids = None
for s, h in hist.items():
    d = '%s/run-root/seed/%s' % (F, s)
    c = lines(d + '/CENSUS.jsonl')
    st_ = load(d + '/INPUT_STATUS.json')
    acc = lines('%s/run-root/run/ACCESS_%s.jsonl' % (F, s))
    native = [r['scenario_id'] for r in c if r['cached'] and r['eligible']]
    rec[s] = {'scenes_looked_up': st_['boundary']['real_lookups'], 'scenes_in_census': len(c), 'cached_and_all_30_frames_valid': len(native), 'not_cached': sum(not r['cached'] for r in c), 'cached_not_valid': sum(r['cached'] and not r['eligible'] for r in c),
              'state': status[s]['state'], 'access_lines': len(acc), 'attempt': [a['attempt'] for a in acc], 'process_exit_code': h[-1]['exit_code'], 'process_category': h[-1]['category'], 'starts_of_this_process': sum(x['event'] == 'entry' for x in h),
              'stderr_bytes': os.path.getsize('%s/capture/%s.err' % (F, s)), 'ended': h[-1]['time'], 'native_ids_sha256': hashlib.sha256('\n'.join(native).encode()).hexdigest()}
    print('  ', s, json.dumps(rec[s]))
    pre_ids = native
cached_now = [r['scenario_id'] for r in lines(ours['cache']['dir'] + '/WINDOWS.jsonl')]
res['cached_windows_of_our_config_equal_the_native_scenes_then'] = sorted(cached_now) == sorted(pre_ids) and len(cached_now) == ours['cache']['expected_n']
res['never_interrupted'] = all(v['state'] == 'complete' and v['access_lines'] == 1 and v['attempt'] == [1] and v['process_exit_code'] == 0 and v['starts_of_this_process'] == 1 and v['stderr_bytes'] == 0 for v in rec.values())
print('\nRESULT', json.dumps(res))
with open(OUT, 'x', encoding='utf-8') as f:
    json.dump({'items': items, 'trees': dict(now_tree, environment=env_tree), 'extra': extra, 'negatives': neg, 'registered_read': rec, 'result': res}, f, indent=1)
good = not res.pop('differences') and all(res.values())
print('Q-2', 'SAME' if good else 'DIFFERENT, STOP')
sys.exit(0 if good else 1)
