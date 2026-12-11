"""CL999G supplement 01: synthetic self-tests of ho7b_join_reader.py, restage_v0L.py, dev_control_compare.py and
classify_restage_01.py.  Synthetic inputs only, all under TEST_ROOT (which must not exist); never a real H5, label,
cache or seal package.  Prints case names, PASS/FAIL, counts and timings only.

Before each case it opens TEST_ROOT/markers/<case> (absent, so ENOENT): under strace that open marks where the case
begins; selftest_trace_check.py then counts, per case, the opens of each synthetic target file.
usage: python -I -B selftest_g1.py CODE_R3 CODE_G1 TEST_ROOT PAD_BYTES
exit: 0 when every case passes, 1 otherwise.
"""

import hashlib
import json
import os
import re
import subprocess
import sys
import time
import traceback
from pathlib import Path

CODE_R3, CODE_G1, ROOT, PAD = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), int(sys.argv[4])
sys.path[:0] = [str(CODE_R3), str(CODE_G1)]

import numpy as np  # noqa: E402
import h5py  # noqa: E402

import ho7b_join_reader as R  # noqa: E402
import restage_v0L as S  # noqa: E402
import dev_control_compare as DC  # noqa: E402
import classify_restage_01 as CR  # noqa: E402
from prejoin import write_package  # noqa: E402  (bound module, used to write synthetic packages in its own format)

N_WIN, FUT = 12, 60
RESULTS = []


def sha(path):
    return R.sha_file(path)


def marker(name):
    try:
        os.close(os.open(str(ROOT / 'markers' / name), os.O_RDONLY))
    except FileNotFoundError:
        pass


def case(name):
    def wrap(fn):
        marker(name)
        try:
            detail = fn()
            RESULTS.append((name, True))
            print('CASE %-34s PASS %s' % (name, detail or ''))
        except Exception as exc:
            RESULTS.append((name, False))
            print('CASE %-34s FAIL %s: %s' % (name, type(exc).__name__, str(exc)[:160]))
            traceback.print_exc(file=sys.stdout)
        return fn
    return wrap


def expect_refusal(fn, *types, contains=None):
    types = types or (R.Refused,)
    try:
        fn()
    except types as exc:
        if contains and contains not in str(exc):
            raise AssertionError('refused for another reason: %s' % exc)
        return 'refused (%s)' % str(exc)[:70]
    raise AssertionError('not refused')


def flip(hexdigest):
    return ('0' if hexdigest[0] != '0' else '1') + hexdigest[1:]


# ---- synthetic inputs ------------------------------------------------------------------------------------------------
ROOT.mkdir(mode=0o700)
for sub in ('markers', 'cache', 'cache/w', 'log', 'pkg', 'out', 'priv'):
    (ROOT / sub).mkdir(mode=0o700)
KEYS = ['synthetic_win_%03d' % i for i in range(N_WIN)]
TRAJ = {k: (np.arange(FUT * 4, dtype=np.float32).reshape(FUT, 4) + 1000 * i) for i, k in enumerate(KEYS)}
MASK = {k: (np.arange(FUT) % (i + 2) != 1) for i, k in enumerate(KEYS)}


def make_cache():
    rows = []
    for i, k in enumerate(KEYS):
        meta = {'window_id': k, 'status': 'cached', 'h5_group': 'grp_%03d' % i}
        rel = 'w/%03d.json' % i
        data = json.dumps(meta).encode()
        (ROOT / 'cache' / rel).write_bytes(data)
        rows.append({'window_id': k, 'status': 'cached', 'meta_file': rel,
                     'meta_sha256': hashlib.sha256(data).hexdigest()})
    (ROOT / 'cache' / 'HEADER.json').write_text(json.dumps({'synthetic': True}))
    (ROOT / 'cache' / 'WINDOWS.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in rows))


def make_h5(path, pad_bytes, tamper=False):
    with h5py.File(path, 'w') as f:
        for i, k in enumerate(KEYS):
            g = f.create_group('grp_%03d' % i)
            g['center_gt_trajs'] = TRAJ[k]
            g['center_gt_trajs_mask'] = MASK[k]
            g['obj_trajs'] = np.zeros((4, 21, 10), dtype=np.float32)
        if pad_bytes:
            ds = f.create_dataset('pad', shape=(pad_bytes,), dtype='u1')
            step = 1 << 26
            block = np.frombuffer(os.urandom(step), dtype=np.uint8)
            for a in range(0, pad_bytes, step):
                ds[a:min(a + step, pad_bytes)] = block[:min(step, pad_bytes - a)]
    if tamper:
        with open(path, 'r+b') as f:
            f.seek(-1, os.SEEK_END)
            last = f.read(1)
            f.seek(-1, os.SEEK_END)
            f.write(bytes([last[0] ^ 1]))


def evict(path):
    fd = os.open(str(path), os.O_RDONLY)
    try:
        os.fsync(fd)
        os.posix_fadvise(fd, 0, 0, os.POSIX_FADV_DONTNEED)
    finally:
        os.close(fd)


make_cache()
t0 = time.monotonic()
make_h5(ROOT / 'dev.h5', PAD)
make_h5(ROOT / 'heldout.h5', 0)
make_h5(ROOT / 'heldout_tampered.h5', 0, tamper=True)
make_h5(ROOT / 'devmode_target_standin.h5', 0)
print('setup: synthetic H5 files written in %.1f s; dev.h5 bytes %d' % (time.monotonic() - t0, (ROOT / 'dev.h5').stat().st_size))
(ROOT / 'approval.md').write_text('synthetic signed approval stand-in\n')
(ROOT / 'approval_tampered.md').write_text('synthetic signed approval stand-in.\n')
(ROOT / 'registration.md').write_text('synthetic registration stand-in for check_split\n')
A1_MANIFEST = hashlib.sha256(b'synthetic a1 seal manifest').hexdigest()
H_SHA = sha(ROOT / 'heldout.h5')


def release(path, manifest=A1_MANIFEST, h5=H_SHA, twice=False):
    text = 'synthetic release stand-in\nseal_manifest_sha256: %s\nheldout_h5_sha256: %s\n' % (manifest, h5)
    if twice:
        text += 'heldout_h5_sha256: %s\n' % h5
    Path(path).write_text(text)
    return sha(path)


REL = release(ROOT / 'release.md')
REL_BADMAN = release(ROOT / 'release_badmanifest.md', manifest=flip(A1_MANIFEST))
REL_TWICE = release(ROOT / 'release_twice.md', twice=True)
STANDIN = dict(approval_sha256=sha(ROOT / 'approval.md'), a1_manifest_sha256=A1_MANIFEST, heldout_h5_sha256=H_SHA,
               dev_h5_path=str(ROOT / 'dev.h5'), dev_h5_sha256=None, dev_cache_windows_sha256=sha(ROOT / 'cache' / 'WINDOWS.jsonl'),
               standin_root=str(ROOT))
PURPOSE = 'cl999g_selftest_dev_control'
REG_SHA = sha(ROOT / 'registration.md')
UNLOCK = {'purpose': PURPOSE, 'phrase': 'DEV-UNBLIND:%s:%s' % (PURPOSE, REG_SHA), 'registration_sha256': REG_SHA,
          'registration_path': str(ROOT / 'registration.md')}
CACHE = str(ROOT / 'cache')
LOG = ROOT / 'log' / 'HO7B_LABEL_ACCESS_LOG.md'
PC_TIME = '2026-12-08 20:00:00 +0800'
evict(ROOT / 'dev.h5')
t0 = time.monotonic()
DEV_SHA = sha(ROOT / 'dev.h5')
print('setup: dev.h5 digest by the test itself (cold after fadvise) %.2f s' % (time.monotonic() - t0))
STANDIN['dev_h5_sha256'] = DEV_SHA
(ROOT / 'standin_binding.json').write_text(json.dumps(STANDIN))
B = R.Binding(**STANDIN)


def heldout(**over):
    args = dict(h5_path=str(ROOT / 'heldout.h5'), cache_dir=CACHE,
                cache_windows_sha256=STANDIN['dev_cache_windows_sha256'], keys=KEYS,
                approval_path=str(ROOT / 'approval.md'), approval_sha256=STANDIN['approval_sha256'],
                release_path=str(ROOT / 'release.md'), release_sha256=REL, access_log=R.AccessLog(LOG),
                pc_time=PC_TIME, binding=B)
    args.update(over)
    return R.LabelReader.heldout(**args)


# ---- held-out mode ---------------------------------------------------------------------------------------------------
@case('R01_heldout_positive_and_log')
def _():
    reader = heldout()
    with reader:
        t, m = reader.read(KEYS[:5])
        t2, m2 = reader.read(KEYS[5:8])
    assert t.shape == (5, 30, 4) and m.shape == (5, 30) and t2.shape == (3, 30, 4)
    for j, k in enumerate(KEYS[:5]):
        assert t[j].tobytes() == TRAJ[k][:30].tobytes() and m[j].tobytes() == MASK[k][:30].tobytes()
    for j, k in enumerate(KEYS[5:8]):
        assert t2[j].tobytes() == TRAJ[k][:30].tobytes() and m2[j].tobytes() == MASK[k][:30].tobytes()
    assert reader.windows_read == 8
    reader.log.finish(reader.windows_read, 0)
    lines = LOG.read_text(encoding='utf-8').splitlines()
    assert lines[0] == R.AccessLog.HEAD and R.AccessLog.FIRST.match(lines[1]) and R.AccessLog.SECOND.match(lines[2])
    assert ' 8 ' in lines[2] and len(lines) == 3
    return 'windows_read 8; log lines 3; held-out digest %.3f s' % reader.timing['h5_digest_seconds']


@case('R02_heldout_reread_refused')
def _():
    reader = heldout()
    reader.open()
    reader.read(KEYS[:2])
    msg = expect_refusal(lambda: reader.read(KEYS[1:3]), contains='more than once')
    assert reader.windows_read == 2
    reader.close()
    reader.log.finish(reader.windows_read, 3)
    return msg


@case('R03_heldout_reopen_refused')
def _():
    reader = heldout()
    reader.open()
    reader.close()
    msg = expect_refusal(reader.open, contains='open is allowed once')
    reader.log.finish(0, 3)
    return msg


@case('R04_approval_digest_one_bit')
def _():
    before = LOG.read_bytes()
    msg = expect_refusal(lambda: heldout(approval_sha256=flip(STANDIN['approval_sha256'])), contains='signed 7b')
    assert LOG.read_bytes() == before
    return msg + '; log unchanged'


@case('R05_approval_file_differs')
def _():
    return expect_refusal(lambda: heldout(approval_path=str(ROOT / 'approval_tampered.md')), contains='approval record')


@case('R06_release_digest_differs')
def _():
    return expect_refusal(lambda: heldout(release_sha256=flip(REL)), contains='release on disk')


@case('R07_release_manifest_not_a1')
def _():
    return expect_refusal(lambda: heldout(release_path=str(ROOT / 'release_badmanifest.md'), release_sha256=REL_BADMAN),
                          contains='seal manifest')


@case('R08_release_h5_line_twice')
def _():
    return expect_refusal(lambda: heldout(release_path=str(ROOT / 'release_twice.md'), release_sha256=REL_TWICE),
                          contains='exactly once')


@case('R09_heldout_h5_digest_differs')
def _():
    return expect_refusal(lambda: heldout(h5_path=str(ROOT / 'heldout_tampered.h5')), contains='bound held-out digest')


@case('R10_standin_path_outside_root')
def _():
    return expect_refusal(lambda: heldout(h5_path=str(ROOT.parent / 'outside_dummy_g1.h5')), contains='outside')


@case('R11_unknown_window')
def _():
    return expect_refusal(lambda: heldout(keys=KEYS[:2] + ['synthetic_win_999']), contains='not in the cache')


@case('R12_log_foreign_line')
def _():
    bad = ROOT / 'log' / 'foreign' / 'HO7B_LABEL_ACCESS_LOG.md'
    bad.parent.mkdir(mode=0o700)
    bad.write_text(R.AccessLog.HEAD + '\nsomething else\n', encoding='utf-8')
    return expect_refusal(lambda: heldout(access_log=R.AccessLog(bad)), contains='another form')


@case('R13_log_numbering_after_cases')
def _():
    lines = LOG.read_text(encoding='utf-8').splitlines()
    firsts = [int(R.AccessLog.FIRST.match(x).group(1)) for x in lines[1:] if R.AccessLog.FIRST.match(x)]
    seconds = [int(R.AccessLog.SECOND.match(x).group(1)) for x in lines[1:] if R.AccessLog.SECOND.match(x)]
    assert firsts == list(range(1, len(firsts) + 1)) and len(firsts) + len(seconds) == len(lines) - 1
    return 'first halves %d, second halves %d (a first half with no second half = refused after the log was begun)' % (
        len(firsts), len(seconds))


# ---- dev mode ----------------------------------------------------------------------------------------------------------
@case('D01_real_binding_standin_path')
def _():
    return expect_refusal(lambda: R.LabelReader.dev(str(ROOT / 'devmode_target_standin.h5'), CACHE, KEYS, PURPOSE, UNLOCK),
                          contains='bound dev H5 path')


@case('D02_path_variant_refused')
def _():
    variant = str(ROOT) + '/./dev.h5'
    return expect_refusal(lambda: R.LabelReader.dev(variant, CACHE, KEYS, PURPOSE, UNLOCK, binding=B),
                          contains='bound dev H5 path')


@case('D03_no_unlock')
def _():
    from cl131.common import BlindRefused
    return expect_refusal(lambda: R.LabelReader.dev(str(ROOT / 'dev.h5'), CACHE, KEYS, PURPOSE, None, binding=B),
                          BlindRefused)


@case('D04_unlock_registration_differs')
def _():
    from cl131.common import BlindRefused
    bad = dict(UNLOCK, registration_sha256=flip(REG_SHA), phrase='DEV-UNBLIND:%s:%s' % (PURPOSE, flip(REG_SHA)))
    return expect_refusal(lambda: R.LabelReader.dev(str(ROOT / 'dev.h5'), CACHE, KEYS, PURPOSE, bad, binding=B),
                          BlindRefused)


@case('D05_dev_positive_timed_cold')
def _():
    evict(ROOT / 'dev.h5')
    reader = R.LabelReader.dev(str(ROOT / 'dev.h5'), CACHE, KEYS, PURPOSE, UNLOCK, binding=B)
    cold = reader.timing['h5_digest_seconds']
    with reader:
        t, m = reader.read(KEYS)
    for j, k in enumerate(KEYS):
        assert t[j].tobytes() == TRAJ[k][:30].tobytes() and m[j].tobytes() == MASK[k][:30].tobytes()
    size = (ROOT / 'dev.h5').stat().st_size
    warm_reader = R.LabelReader.dev(str(ROOT / 'dev.h5'), CACHE, KEYS[:1], PURPOSE, UNLOCK, binding=B)
    warm = warm_reader.timing['h5_digest_seconds']
    warm_reader.close()
    return ('windows %d; dev-mode digest of %d bytes: cold %.2f s (%.0f MB/s), warm %.2f s (%.0f MB/s)'
            % (reader.windows_read, size, cold, size / cold / 1e6, warm, size / warm / 1e6))


@case('D06_dev_digest_differs')
def _():
    bad = R.Binding(**dict(STANDIN, dev_h5_sha256=flip(DEV_SHA)))
    return expect_refusal(lambda: R.LabelReader.dev(str(ROOT / 'dev.h5'), CACHE, KEYS, PURPOSE, UNLOCK, binding=bad),
                          contains='bound dev digest')


@case('D07_dev_control_standin_same')
def _():
    out = ROOT / 'out'
    rc = DC.main(['dev_control_compare.py', str(CODE_R3), CACHE, PURPOSE, str(ROOT / 'registration.md'), REG_SHA,
                  str(out), '--standin-binding', str(ROOT / 'standin_binding.json')])
    body = json.loads((out / 'dev_control_counts.json').read_text())
    assert rc == 0 and body['selected'] == N_WIN and body['traj_same'] == N_WIN and body['mask_same'] == N_WIN
    return 'rc 0; selected %d; traj same %d diff %d; mask same %d diff %d' % (
        body['selected'], body['traj_same'], body['traj_diff'], body['mask_same'], body['mask_diff'])


@case('D08_dev_control_compare_detects')
def _():
    new_t = np.stack([TRAJ[k][:30] for k in KEYS])
    new_m = np.stack([MASK[k][:30] for k in KEYS])
    old = [(TRAJ[k].copy(), MASK[k].copy()) for k in KEYS]
    old[3][0][7, 1] += 1.0
    old[5] = (old[5][0], ~old[5][1])
    old[6] = (old[6][0].astype(np.float64), old[6][1])
    counts, _ = DC.compare(new_t, new_m, old, 30)
    assert counts == {'traj_same': N_WIN - 2, 'traj_diff': 2, 'mask_same': N_WIN - 1, 'mask_diff': 1}, counts
    return 'value, mask and dtype changes counted: %s' % counts


# ---- v0 / L recomputation -------------------------------------------------------------------------------------------
SIDS = ('20261006', '20261007', '20261008')
L_SYN = np.array([0, 1, 26, 27, 52, 53, 200, 3, 0, 40, 60, 12], dtype=np.int64)
V0_SYN = np.linspace(0.0, 17.5, N_WIN)


def make_a1(root, keys=KEYS, band_override=None):
    root.mkdir(mode=0o700)
    (root / 'displacement').mkdir(mode=0o700)
    shared = {'common.npz': write_package(root / 'common.npz', {'keys': tuple(keys)})}
    systems = {}
    for sid in SIDS:
        band = S.bands(L_SYN) if band_override is None else band_override(sid)
        npz = write_package(root / f'system_{sid}.npz', {'actions': {'cells': {'L_band': band}}, 'bindings': {},
                                                          'action_identity': {}})
        (root / 'displacement' / f'{sid}.json').write_text('{}')
        systems[sid] = {'system_npz': npz, 'displacement_json': sha(root / 'displacement' / f'{sid}.json')}
    for name in ('displacement/sha256.json', 'package.json', 'driver_evidence.json'):
        (root / name).write_text('{}')
        shared[name] = sha(root / name)
    data = json.dumps({'shared': shared, 'systems': systems}, sort_keys=True, separators=(',', ':')).encode()
    (root / 'seal_manifest.json').write_bytes(data)
    return hashlib.sha256(data).hexdigest()


def per_system(v0=V0_SYN, L=L_SYN, keys=KEYS, nudge=None):
    out = {}
    for sid in SIDS:
        a, b = v0.copy(), L.copy()
        if nudge and sid == SIDS[2]:
            a, b = nudge(a, b)
        out[sid] = (tuple(keys), a, b)
    return out


A1_SYN = ROOT / 'pkg' / 'a1'
A1_SYN_SHA = make_a1(A1_SYN)


@case('S01_bands_registered_cuts')
def _():
    got = S.bands(np.array([0, 1, 26, 27, 52, 53, 200]))
    assert got.tolist() == [-1, 0, 0, 1, 1, 2, 2], got.tolist()
    return 'L 0,1,26,27,52,53,200 -> %s' % got.tolist()


@case('S02_verify_a1_and_package_values')
def _():
    table, systems = S.verify_a1(A1_SYN, A1_SYN_SHA)
    keys = S.package_value(A1_SYN / 'common.npz', ('keys',))
    band = S.package_value(A1_SYN / 'system_20261007.npz', ('actions', 'cells', 'L_band'))
    assert len(table) == 10 and systems == list(SIDS) and keys == KEYS and band.tolist() == S.bands(L_SYN).tolist()
    return 'manifest files %d; keys and L_band read back' % len(table)


@case('S03_reconcile_pass')
def _():
    a1_bands = {sid: S.package_value(A1_SYN / f'system_{sid}.npz', ('actions', 'cells', 'L_band')) for sid in SIDS}
    keys, v0, L, mismatch = S.reconcile(per_system(), KEYS, a1_bands)
    assert mismatch == 0 and keys == tuple(KEYS)
    return 'mismatch 0'


@case('S04_one_window_band_differs')
def _():
    def override(sid):
        band = S.bands(L_SYN)
        if sid == '20261008':
            band = band.copy()
            band[2] = 1
        return band
    root = ROOT / 'pkg' / 'a1_band'
    msha = make_a1(root, band_override=override)
    S.verify_a1(root, msha)
    a1_bands = {sid: S.package_value(root / f'system_{sid}.npz', ('actions', 'cells', 'L_band')) for sid in SIDS}
    keys, v0, L, mismatch = S.reconcile(per_system(), KEYS, a1_bands)
    priv = ROOT / 'priv' / 's04'
    priv.mkdir(mode=0o700)
    status = S.write_outputs(priv, write_package, keys, v0, L, {'a1_seal_manifest_sha256': msha}, mismatch)
    public = json.loads((priv / 'PUBLIC.json').read_text())
    assert mismatch == 1 and status == 2 and not (priv / 'v0_L.npz').exists() and public['band_mismatch_windows'] == 1
    return 'mismatch 1; status 2; no v0_L.npz; PUBLIC fields %s' % sorted(public)


@case('S05_key_order_differs_from_a1')
def _():
    a1_bands = {sid: S.bands(L_SYN) for sid in SIDS}
    return expect_refusal(lambda: S.reconcile(per_system(), KEYS[1:] + KEYS[:1], a1_bands), S.Refused, contains='order')


@case('S06_v0_differs_between_systems')
def _():
    a1_bands = {sid: S.bands(L_SYN) for sid in SIDS}
    nudge = (lambda a, b: (np.nextafter(a, a + 1), b))
    return expect_refusal(lambda: S.reconcile(per_system(nudge=nudge), KEYS, a1_bands), S.Refused, contains='v0 differs')


@case('S07_L_differs_between_systems')
def _():
    a1_bands = {sid: S.bands(L_SYN) for sid in SIDS}
    def nudge(a, b):
        b = b.copy()
        b[0] += 1
        return a, b
    return expect_refusal(lambda: S.reconcile(per_system(nudge=nudge), KEYS, a1_bands), S.Refused, contains='L differs')


@case('S08_a1_manifest_one_bit')
def _():
    return expect_refusal(lambda: S.verify_a1(A1_SYN, flip(A1_SYN_SHA)), S.Refused, contains='manifest digest')


@case('S09_a1_listed_file_differs')
def _():
    root = ROOT / 'pkg' / 'a1_file'
    msha = make_a1(root)
    (root / 'package.json').write_text('{ }')
    return expect_refusal(lambda: S.verify_a1(root, msha), S.Refused, contains='differs from the manifest')


@case('S10_write_outputs_pass')
def _():
    priv = ROOT / 'priv' / 's10'
    priv.mkdir(mode=0o700)
    status = S.write_outputs(priv, write_package, tuple(KEYS), V0_SYN, L_SYN, {'a1_seal_manifest_sha256': A1_SYN_SHA}, 0)
    manifest = json.loads((priv / 'v0L_manifest.json').read_text())
    v0 = S.package_value(priv / 'v0_L.npz', ('v0_mps',))
    L = S.package_value(priv / 'v0_L.npz', ('L',))
    public = json.loads((priv / 'PUBLIC.json').read_text())
    assert status == 0 and sorted(manifest) == ['evidence.json', 'v0_L.npz'] and v0.tobytes() == V0_SYN.tobytes()
    assert L.tolist() == L_SYN.tolist() and public['exit_status'] == 0 and public['manifest_sha256'] == sha(priv / 'v0L_manifest.json')
    return 'status 0; v0 bytes and L read back equal; manifest digest in PUBLIC'


def run_restage(priv, config_sha, stdout_to_file):
    priv.mkdir(mode=0o700)
    cfg = ROOT / 'pkg' / 'config_standin.json'
    if not cfg.exists():
        cfg.write_text('{"schema": "synthetic"}')
    out = open(ROOT / 'priv' / (priv.name + '.stdout'), 'wb') if stdout_to_file else subprocess.DEVNULL
    try:
        rc = subprocess.run([sys.executable, '-I', '-B', str(CODE_G1 / 'restage_v0L.py'), str(CODE_R3), str(cfg),
                             config_sha, str(A1_SYN), str(priv)], stdin=subprocess.DEVNULL, stdout=out,
                            stderr=subprocess.DEVNULL, timeout=600).returncode
    finally:
        if stdout_to_file:
            out.close()
    return rc, json.loads((priv / 'PUBLIC.json').read_text()), (priv / 'restage_error.txt').read_text()


@case('S11_driver_streams_not_private')
def _():
    rc, public, err = run_restage(ROOT / 'priv' / 's11', '0' * 64, True)
    assert rc == 3 and public['exit_status'] == 3 and 'private standard streams' in err
    assert not (ROOT / 'priv' / 's11' / 'v0_L.npz').exists() and (ROOT / 'priv' / 's11.stdout').stat().st_size == 0
    return 'exit 3, refused before the driver loaded; stdout 0 bytes'


@case('S12_driver_config_digest_differs')
def _():
    rc, public, err = run_restage(ROOT / 'priv' / 's12', '0' * 64, False)
    assert rc == 3 and public['exit_status'] == 3 and 'configuration digest differs' in err
    return 'exit 3 at the bound configuration stage (bound code check passed first)'


# ---- trace classifier ---------------------------------------------------------------------------------------------------
@case('C01_classifier_outside_fails_inside_passes')
def _():
    code, here = '/x/code_r3', '/x/code_g1'
    ok = ['11 openat(AT_FDCWD, "%s/prelabel.py", O_RDONLY|O_CLOEXEC) = 3</x>' % code,
          '11 openat(AT_FDCWD, "%s", O_RDONLY|O_CLOEXEC) = 3</x>' % CR.SCENARIONET[0],
          '11 openat(AT_FDCWD, "%slib/python3.10/site-packages/scenario_x.py", O_RDONLY) = 3</x>' % CR.ENV,
          '11 openat(AT_FDCWD, "/home/thsxw/y/label_z.npy", O_RDONLY) = -1 ENOENT (No such file or directory)']
    bad = ok + ['11 openat(AT_FDCWD, "/home/thsxw/y/label_z.npy", O_RDONLY) = 4</x>']
    results = []
    for tag, lines in (('ok', ok), ('bad', bad)):
        path = ROOT / 'out' / ('trace_%s.txt' % tag)
        path.write_text('\n'.join(lines) + '\n')
        results.append(CR.main(['c', str(path), code, here]))
    assert results == [0, 1], results
    return 'inside-only trace exit 0, one outside hit exit 1'


passed = sum(1 for _, ok in RESULTS if ok)
print('SELFTEST %d/%d %s' % (passed, len(RESULTS), 'PASS' if passed == len(RESULTS) else 'FAIL'))
sys.exit(0 if passed == len(RESULTS) else 1)
