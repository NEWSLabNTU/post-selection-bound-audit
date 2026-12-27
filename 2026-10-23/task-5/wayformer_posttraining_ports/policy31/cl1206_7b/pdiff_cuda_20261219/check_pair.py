"""PC only, read-only. Independent checks of the cuda:0 drafts: every key, the AutoBot runtime, and what the launchers accept.
Does not import build_pair.py. Prints every differing key, every expected and observed result. Writes nothing.
"""
import ast, copy, difflib, hashlib, importlib.util, json, sys
from pathlib import Path as P

Z = P(__file__).resolve().parent
W = Z.parent
T = Z.parents[3]
SEEDS = (20261006, 20261007, 20261008)
AUTOBOT = {20261006: '531d979e3bd1db1237e79e8848a20e32d92047a7c80892a423b2a2e5f0c0cf41',
           20261007: '491c64b7bec57b2ee2738d686bdc6ece71544fa0b3d58ebfc06f43b1735c1bc0',
           20261008: '1dba6297a08bbdf20d8c292bb363e640a3a8b6359c2a8e8c7f01dcd960a145ca'}
BASE_A = {20261006: '1b6c94b946bd3d4dca8c6778cc99cea77307d8d0d6e9c1e84874176d0b2c5885',
          20261007: '564eb44ef6a63c6dd992a5153e1111f436d0ca3c37000b0afc1407b530e42e96',
          20261008: 'ab8a2aae36134db0ca52f9457b4a469e4202cf62f8620b7abdd8b9faa86e9338'}
REAL = 'code/cl449/realbind.py'
DEVICE_KEYS = ['runtime/cuda_visible_devices', 'runtime/device', 'runtime/device_name']
bad = []


def sha(b):
    return hashlib.sha256(b).hexdigest()


def row(name, expected, observed):
    ok = expected == observed and type(expected) is type(observed)
    print('%s | %s | expected %s | observed %s' % ('PASS' if ok else 'FAIL', name, expected, observed))
    if not ok:
        bad.append(name)


def flat(o, at=''):
    """key path -> typed JSON text; code and file tables keep their own path names."""
    if isinstance(o, dict):
        out = {}
        for k in o:
            out.update(flat(o[k], at + '/' + str(k) if at else str(k)))
        return out
    return {at: json.dumps(o, sort_keys=True)}


def diff(a, b):
    a, b = flat(a), flat(b)
    return sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))


def device_only(old, new, new_realbind_sha):
    """The property of the dispatch: only device fields differ. The one derived entry is the digest of realbind.py."""
    return (sorted(flat(old)) == sorted(flat(new)) and diff(old, new) == sorted(DEVICE_KEYS + [REAL])
            and flat(new)[REAL] == json.dumps(new_realbind_sha))


def table(path):
    raw = path.read_bytes()
    line, rest = raw.split(b'\n', 1)
    return ast.literal_eval(line.decode()[len('EXPECTED = '):]), rest, sha(raw)


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, str(path))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def accepts(mod, b, seed):
    """launch241.check() with release and unlock records that fit this binding; only the binding content can refuse it."""
    d = dict(plan='p' * 64, binding=sha(json.dumps(b, sort_keys=True).encode()), manifest='m' * 64)
    release = dict(schema='cl449-release-v1', system=seed, binding_sha256=d['binding'], code_manifest_sha256=d['manifest'],
                   phrase='RELEASE-CL449-BLIND-FIT:%d:%s' % (seed, d['binding']))
    unlock = dict(seed=seed, purpose='scoring', registration_sha256=d['plan'])
    try:
        mod.check(b, release, unlock, d, seed)
        return 'accepted'
    except ValueError as e:
        return 'refused' if str(e) == 'refused' else 'error'
    except Exception as e:
        return 'error ' + type(e).__name__


def edit(b, path, value):
    c = copy.deepcopy(b)
    at = c
    for k in path[:-1]:
        at = at[k]
    if value is None:
        del at[path[-1]]
    else:
        at[path[-1]] = value
    return c


def textdiff(name, a, b, expect_removed, expect_added):
    lines = [l for l in difflib.unified_diff(a.read_text(encoding='utf-8').split('\n'), b.read_text(encoding='utf-8').split('\n'), lineterm='', n=0)
             if l[:3] not in ('---', '+++') and l[:2] != '@@']
    print('--- text difference of %s' % name)
    for l in lines:
        print('    ' + l[:420])
    row(name + ' removed and added lines', [expect_removed, expect_added], [sum(l[0] == '-' for l in lines), sum(l[0] == '+' for l in lines)])


def main():
    auto = {}
    for s in SEEDS:
        raw = (T/('cl977_heldout7b_blindfit_w0_w2/exec/cl977_s%d.json' % s)).read_bytes()
        row('AutoBot signed binding %d digest' % s, AUTOBOT[s], sha(raw))
        auto[s] = json.loads(raw)['runtime']
        print('    runtime %d %s' % (s, json.dumps(auto[s], sort_keys=True)))
    kb = T/'cl1302_keyan10_preparation/site/b'
    sets = {'A': (W/'fit241', W/'fit241/code/cl449/realbind.py', W/'fit241/launch241.py'),
            'B': (Z/'setB/cpu_projection', kb/'cl449/realbind.py', kb/'launch241.py')}
    for tag, (old_dir, old_rb, old_l) in sets.items():
        new_dir = Z/('set' + tag)
        print('================ set %s' % tag)
        t0, rest0, _ = table(old_rb)
        t1, rest1, h1 = table(new_dir/'cl449/realbind.py')
        row(tag + ' realbind differing keys', sorted('%d/%s' % (s, k) for s in SEEDS for k in DEVICE_KEYS), diff(t0, t1))
        row(tag + ' realbind lines after the table identical', True, rest0 == rest1)
        textdiff(tag + ' launch241.py', old_l, new_dir/'launch241.py', 1, 2)
        m0, m1 = load(old_l, 'old' + tag), load(new_dir/'launch241.py', 'new' + tag)
        r0, r1 = load(old_rb, 'rold' + tag), load(new_dir/'cl449/realbind.py', 'rnew' + tag)
        for s in SEEDS:
            raw0 = (old_dir/('%d.json' % s)).read_bytes()
            raw1 = (new_dir/('%d.json' % s)).read_bytes()
            old, new = json.loads(raw0), json.loads(raw1)
            n = '%s %d ' % (tag, s)
            if tag == 'A':
                row(n + 'base digest named by the dispatch', BASE_A[s], sha(raw0))
            f0, f1 = flat(old), flat(new)
            print('    %s keys %d / %d; differing keys:' % (n, len(f0), len(f1)))
            for k in diff(old, new):
                print('      %s: %s -> %s' % (k, f0.get(k), f1.get(k)))
            # property 1
            row(n + 'differences are the device fields plus the realbind digest', True, device_only(old, new, h1))
            row(n + 'negative: threads 4 -> 8', False, device_only(old, edit(new, ['runtime', 'threads'], 8), h1))
            x = new['inputs']['folds_csv_sha256']
            row(n + 'negative: one input digest', False, device_only(old, edit(new, ['inputs', 'folds_csv_sha256'], ('0' if x[0] != '0' else '1') + x[1:]), h1))
            # property 2
            row(n + 'runtime equals AutoBot runtime', json.dumps(auto[s], sort_keys=True), json.dumps(new['runtime'], sort_keys=True))
            c1 = edit(new, ['runtime', 'device'], 'cuda:1')
            c2 = edit(new, ['runtime', 'cublas_workspace_config'], None)
            row(n + 'negative: cuda:1 differs from AutoBot', False, c1['runtime'] == auto[s])
            row(n + 'negative: missing cublas setting differs from AutoBot', False, c2['runtime'] == auto[s])
            # property 3
            row(n + 'control: old launcher, old cpu binding', 'accepted', accepts(m0, old, s))
            row(n + 'new launcher, new binding', 'accepted', accepts(m1, new, s))
            row(n + 'new launcher, old cpu binding', 'refused', accepts(m1, old, s))
            row(n + 'new launcher, cuda:1', 'refused', accepts(m1, c1, s))
            row(n + 'new launcher, missing cublas setting', 'refused', accepts(m1, c2, s))
            row(n + 'new launcher, card number 1', 'refused', accepts(m1, edit(new, ['runtime', 'cuda_visible_devices'], '1'), s))
            row(n + 'old launcher, new binding', 'refused', accepts(m0, new, s))
            root = new['run_root']
            row(n + 'new realbind, new binding', True, r1.real_binding_ok(new, root))
            row(n + 'new realbind, old cpu binding', False, r1.real_binding_ok(old, root))
            row(n + 'control: old realbind, old cpu binding', True, r0.real_binding_ok(old, root))
    print('================ set B against set A: what else the newer base carries')
    for s in SEEDS:
        a = json.loads((W/('fit241/%d.json' % s)).read_bytes())
        b = json.loads((Z/('setB/cpu_projection/%d.json' % s)).read_bytes())
        row('B cpu projection against the dispatch base %d' % s,
            sorted(['run_root', 'labels/release_path', 'labels/unlock_path', 'labels/unlock_sha256', REAL,
                    'code/cl449/supervisor.py', 'code/launch/blindfit_launch.sh']), diff(a, b))
    textdiff('B verify_binding.py', T/'cl1307_keyan10/nuplan/verify_binding.py', Z/'setB/verify_binding.py', 2, 3)
    textdiff('B caller241.py', W/'cl1308_local/caller241.py', Z/'setB/caller241.py', 2, 3)
    v, c, l = (load(p, n) for p, n in ((Z/'setB/verify_binding.py', 'v'), (Z/'setB/caller241.py', 'c'), (Z/'setB/launch241.py', 'l')))
    row('B RUNTIME constants identical in launcher, verifier, caller', True, v.RUNTIME == c.RUNTIME == l.RUNTIME == auto[SEEDS[0]])
    row('B caller names the new realbind', sha((Z/'setB/cl449/realbind.py').read_bytes()), c.REAL)
    row('B verifier names the new launcher', True, sha((Z/'setB/launch241.py').read_bytes()) in (Z/'setB/verify_binding.py').read_text())
    print('RESULT: %s (%d failed)' % ('FAIL' if bad else 'PASS', len(bad)))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
