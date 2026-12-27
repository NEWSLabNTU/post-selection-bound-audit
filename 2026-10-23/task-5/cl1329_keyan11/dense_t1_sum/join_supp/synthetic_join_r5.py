"""Synthetic only (research 11, 2026-12-22). Cases for joinx.py / validate_join.py / receive_join.py.
Version 2 of synthetic_join.py (run01 stopped at the ok case: its return was refused only because the stand-in SUPP
path reached record.folder; the PC checks now run with validate_join.SUPP set to the case's stand-in folder).
Version 5 (owner 2026-12-22 22:0x: synthetic seed.json written by the registered private(); the first program
must stop on it and the second must reach complete): layout gen05 from syn_join_gen_r4.py; case r1_program runs the
r1 request (receive_join.render of joinx.py 2cbc8fd3) on it and must hold at schema with the code copy and
NOTE.json only, as the live r1 call did; every r2 case as in version 4.
Version 4: for joinx_r2 / validate_join_r2 / receive_join_r2 on gen03 (seed.json as the registered writer leaves
it: no scenes, census); new cases census_flag, census_excluded, no_donor; generic errors now name their step.
Version 3 (r2 run01: roster, ordered_ids and bootstrap held with the right field but after the copy, because those
list checks use the registered digest function of the copy; the expectation for them and for imports is now exact:
the new folder holds the code copy, the addendum and NOTE.json only, no result and no RECORD).
The request is rendered once by the real receive_join.render (real joinx.py bytes, real addendum bytes, synthetic
main-table fingerprints and configuration of synthetic_sum2.py). Each case runs in its own fresh interpreter on a fresh
copy of the synthetic layout made by syn_join_gen_r2.py (gen03: three projection products from the deployed
projected.seed(), the exact deployed code bytes, canary files). The exact here-document Python is executed; stand-ins,
and nothing else:
  * ROOT and SUPP point into the case folder; UID is the PC's st_uid (0) and the 0700/0600 mode rules are dropped
    (Windows has no POSIX modes); host() is a no-op and interpreter() returns the PC numpy version (both are checked
    for real in two cases, which must hold); disk_free() returns 10 TB (1 byte in the disk case);
  * ctypes.CDLL returns the numpy stand-in of menu28.so (a Linux ELF), as in syn_join_gen.py.
Every open of a file under the case folder is logged.
usage (from T5): python -I -B cl1329_keyan11/dense_t1_sum/join_supp/synthetic_join.py <new work folder>
   internal:     ... synthetic_join.py case <name> <case folder> <script file>"""
import builtins
import ctypes
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
T = HERE.parents[2]
GEN = HERE / 'gen05/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1'
CODE241 = HERE / 'code241'
PY = sys.executable
SEEDS = ('20261006', '20261007', '20261008')
CANARY = 'OUTSIDE_APPROVED_SCOPE'
NEG = {'first_read': 'first_read', 'receipt': '20261007.seed_sha256', 'roster': 'roster',
       'ordered_ids': 'ordered_ids', 'bootstrap': 'bootstrap', 'summary_cell': '20261006.summary.alignment',
       'summary_small': '20261008.summary.R2', 'fingerprint': '20261007.W2', 'gate_false': '20261006.identity',
       'missing_seed': 'schema.read', 'code_extra': 'code', 'code_byte': 'code', 'code_add_present': 'code',
       'code_files_json': 'code', 'supp_exists': 'supp', 'disk': 'disk', 'addendum_wrong': 'addendum',
       'imports': 'imports', 'interpreter_real': 'interpreter', 'host_real': 'schema.start', 'census_flag': 'roster', 'census_excluded': 'roster',
       'no_donor': 'schema.inputs'}
AFTER_PLACE = {'roster', 'ordered_ids', 'bootstrap', 'imports', 'census_flag', 'census_excluded', 'no_donor'}
BEFORE_PLACE = set(NEG) - AFTER_PLACE
ACCEPTED_FAILED = {'identity_projection': 'projection_identity', 'donor_mismatch': 'donor_sequence_mismatch'}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def digests(base):
    return {p.relative_to(base).as_posix(): sha(p.read_bytes()) for p in sorted(base.rglob('*')) if p.is_file()}


# ------------------------------------------------------------------------------------------- case process
def mutate(root, name, f):
    J = root / 'restricted/joint.json'

    def seed(s, fn):
        p = root / 'restricted' / s / 'seed.json'
        v = json.loads(p.read_bytes())
        fn(v)
        p.write_bytes(f.canon(v))
        j = json.loads(J.read_bytes())
        j['receipts'][s] = sha(p.read_bytes())
        J.write_bytes(f.canon(j))

    def joint(fn):
        j = json.loads(J.read_bytes())
        fn(j)
        J.write_bytes(f.canon(j))

    code = root / 'code'
    if name == 'first_read':
        joint(lambda j: j['extension']['projection'].update(status='complete'))
    elif name == 'receipt':
        joint(lambda j: j['receipts'].update({'20261007': '1' * 64}))
    elif name == 'roster':
        seed('20261007', lambda v: v['census'].insert(0, v['census'].pop(1)))
    elif name == 'census_flag':
        seed('20261008', lambda v: v['census'][0].__setitem__(1, 1))
    elif name == 'census_excluded':
        seed('20261007', lambda v: v['census'][3].__setitem__(0, 'syn_x99'))
    elif name == 'no_donor':
        seed('20261006', lambda v: v.pop('donor_sha'))
    elif name == 'ordered_ids':
        seed('20261008', lambda v: v.update(ordered_ids_sha256='2' * 64))
    elif name == 'bootstrap':
        seed('20261007', lambda v: v['bootstrap'].update(sha='3' * 64))
    elif name == 'summary_cell':
        seed('20261006', lambda v: v['summary']['alignment_raw_main'].pop('q75'))
    elif name == 'summary_small':
        seed('20261008', lambda v: v['summary'].update(R2={'n': 3, 'mean': 1.0}))
    elif name == 'fingerprint':
        def bump(j):
            c = j['per_seed']['20261007']['views']['F0-29']['W2']
            c['point'] = c['point'] + 1e-12
        joint(bump)
    elif name == 'gate_false':
        seed('20261006', lambda v: v['gate'].update(**{'pass': False}))
    elif name == 'missing_seed':
        (root / 'restricted/20261008/seed.json').unlink()
    elif name == 'code_extra':
        (code / 'extra.txt').write_bytes(b'x')
    elif name == 'code_byte':
        p = code / f.PROJ / 'projected.py'
        b = bytearray(p.read_bytes())
        b[-2] ^= 1
        p.write_bytes(bytes(b))
    elif name == 'code_add_present':
        p = code / f.ADD
        p.parent.mkdir(parents=True)
        p.write_bytes((T / ('cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/' +
                            f.ADD[len('cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/'
                                      'candidate/'):])).read_bytes())
    elif name == 'code_files_json':
        p = code / 'FILES.json'
        p.write_bytes(p.read_bytes() + b' ')
    elif name == 'identity_projection':
        seed('20261007', lambda v: v['projection']['bindings'].update(k31_adapter_sha256='4' * 64))
    elif name == 'donor_mismatch':
        seed('20261008', lambda v: v['projection']['donor_sequence'].update(equal=False))


class Stub:
    def __init__(self, path):
        assert Path(path).name == 'menu28.so'
        import numpy as np

        def ade(a, b, c, n, m, threads):
            A = np.frombuffer((ctypes.c_double * (60 * n)).from_address(a), dtype=np.float64).reshape(n, 30, 2)
            B = np.frombuffer((ctypes.c_double * (60 * m)).from_address(b), dtype=np.float64).reshape(m, 30, 2)
            C = np.frombuffer((ctypes.c_double * (n * m)).from_address(c), dtype=np.float64)
            C[:] = (1000.0 * np.linalg.norm(A[None] - B[:, None], axis=-1).sum(-1) / 30.0).ravel()
        self.ade = ade


def case(name, folder, script_file):
    import stat
    folder = Path(folder)
    sys.path.insert(0, str(HERE))
    import joinx_r2 as f
    base = folder / 'home/thsxw/womd_recv_v1'
    root = base / 'DenseTNT_CL1330_T1'
    shutil.copytree(GEN, root)
    mutate(root, name, f)
    if name == 'supp_exists':
        (base / 'DenseTNT_CL1330_T1_joinx_r2').mkdir()
    before = digests(root)
    script = Path(script_file).read_bytes()
    head, rest = script.split(b"<<'PY'\n", 1)
    code = rest.rsplit(b'\nPY\n', 1)[0]
    defs, last = code.rsplit(b'\n', 1)
    assert last.startswith(b'raise SystemExit(run(') and b'unitraj_cu128/bin/python -IB -' in head
    if name == 'addendum_wrong':
        h = last.split(b',')[-1].split(b"'")[1]
        last = last.replace(h, (bytes.fromhex(h.decode()) + b' ').hex().encode())
    env = {'__name__': 'synthetic_only'}
    exec(compile(defs, 'synthetic_only', 'exec'), env)
    import numpy
    env.update(ROOT=str(root), SUPP=str(base / 'DenseTNT_CL1330_T1_joinx_r2'), UID=os.stat(root).st_uid,
               disk_free=(lambda p: 1) if name == 'disk' else (lambda p: 10 ** 13))
    if name != 'host_real':
        env['host'] = lambda: None
    if name != 'interpreter_real':
        env['interpreter'] = lambda: numpy.__version__
    need, UID = env['need'], env['UID']

    def directory(st, field='directory'):
        need(stat.S_ISDIR(st.st_mode) and st.st_uid == UID, field)

    def regular(st, field='file'):
        need(stat.S_ISREG(st.st_mode) and st.st_uid == UID and st.st_nlink == 1 and st.st_size > 0, field)
        return st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns
    env.update(directory=directory, regular=regular)
    opened = []
    real_open = io.open

    def logged(file, *a, **k):
        try:
            p = Path(os.fspath(file)).resolve()
            if folder.resolve() in p.parents:
                mode = a[0] if a else k.get('mode', 'r')
                opened.append((p.relative_to(folder.resolve()).as_posix(), mode))
        except TypeError:
            pass
        return real_open(file, *a, **k)
    stream = io.BytesIO()

    class Out:
        buffer = stream
    with patch.object(ctypes, 'CDLL', Stub), patch.object(builtins, 'open', logged), \
            patch.object(io, 'open', logged), patch.object(sys, 'stdout', Out):
        if name == 'imports':
            sys.path.insert(0, str(root / 'code' / f.PROJ))
            import projected  # noqa: F401  (a module of the deployment already loaded: load() must refuse it)
            sys.path.pop(0)
        try:
            exec(compile(last, 'synthetic_only', 'exec'), env)
        except SystemExit as e:
            rc = e.code
    supp = base / 'DenseTNT_CL1330_T1_joinx_r2'
    out = dict(case=name, rc=rc, stdout=stream.getvalue().decode('ascii'), opened=opened,
               root_unchanged=digests(root) == before, supp=supp.exists() and name != 'supp_exists',
               supp_files=sorted(digests(supp)) if supp.exists() else [])
    print('CASE ' + json.dumps(out))


# ------------------------------------------------------------------------------------------- parent
def run_case(name, work, script_file):
    folder = work / name
    folder.mkdir()
    p = subprocess.run([PY, '-I', '-B', str(Path(__file__).resolve()), 'case', name, str(folder), str(script_file)],
                       capture_output=True, timeout=600, cwd=str(T))
    lines = [ln for ln in p.stdout.decode('utf8', 'backslashreplace').splitlines() if ln.startswith('CASE ')]
    assert p.returncode == 0 and len(lines) == 1, (name, p.returncode, p.stderr[-2000:])
    return json.loads(lines[0][5:]), folder


def stand_in(validate, folder):
    # The case's stand-in SUPP, as the case process set it; the validator compares record.folder with it.
    return patch.object(validate, 'SUPP', str(folder / 'home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1_joinx_r2'))


def verified(pc, f, validate, so, bind, folder):
    with stand_in(validate, folder):
        return pc.verify(f, validate, so, bind)


def expected_summary(f):
    out = {}
    for s in SEEDS:
        st = json.loads((GEN / 'restricted' / s / 'seed.json').read_bytes())['summary']
        row = {}
        for k, c in st.items():
            if not (k in f.STATS or f.ALIGN.fullmatch(k)):
                continue
            row[k] = {'n': c['n']} if set(c) == {'n'} else {x: c[x] for x in ('n', 'mean', 'ci95', 'median', 'q25',
                                                                               'q75')}
        for k in f.STATS:
            row.setdefault(k, None)
        out[s] = row
    return out


def main():
    os.chdir(T)
    sys.path.insert(0, str(HERE))
    sys.path.insert(0, str(HERE.parent))
    import synthetic_sum2 as syn
    import joinx_r2 as f
    import receive_join_r2 as pc
    import validate_join_r2 as validate
    work = Path(sys.argv[1]).resolve()
    work.mkdir()
    add = pc.checked(pc.ADDENDUM, pc.ADD)
    script, bind = pc.render(f, (HERE / 'joinx_r2.py').read_bytes(), syn.RAW, syn.FP, syn.CFG, syn.RECEIPT, add)
    script_file = work / 'request.sh'
    script_file.write_bytes(script)
    rows, bad = [], []

    def check(ok, what):
        if not ok:
            bad.append(what)

    # the accepted run
    r, folder = run_case('ok', work, script_file)
    check(r['rc'] == 0 and r['stdout'].startswith('JOIN ') and r['stdout'].endswith('\n'), 'ok rc')
    raw = r['stdout'][5:-1].encode('ascii')
    g = json.loads(verified(pc, f, validate, r['stdout'].encode('ascii'), bind, folder))['groups']
    check(CANARY not in r['stdout'], 'ok canary')
    restricted = [p for p, m in r['opened'] if '/restricted/' in p and 'DenseTNT_CL1330_T1/' in p]
    allowed = ['home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/' + x for x in f.ALLOWED]
    check(restricted == allowed, 'ok opened %s' % restricted)
    check(not any(x in p for p, m in r['opened'] for x in ('actions.jsonl', 'components.npz', 'restricted_summary')),
          'ok never-open')
    check(r['root_unchanged'], 'ok root unchanged')
    supp = folder / 'home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1_joinx_r2'
    want = sorted(['code/' + n for n in digests(CODE241)] + ['code/' + f.ADD] +
                  ['restricted/NOTE.json', 'restricted/RECORD.json', 'restricted/joint_projection_supp.json'])
    check(r['supp_files'] == want, 'ok supp files')
    for n, h in digests(CODE241).items():
        check(sha((supp / 'code' / n).read_bytes()) == h, 'ok copy ' + n)
    check(sha((supp / 'code' / f.ADD).read_bytes()) == f.ADD_SHA, 'ok addendum copy')
    res_b = (supp / 'restricted/joint_projection_supp.json').read_bytes()
    res = json.loads(res_b)
    rec = json.loads((supp / 'restricted/RECORD.json').read_bytes())
    note = json.loads((supp / 'restricted/NOTE.json').read_bytes())
    check(rec['state'] == 'finished' and note['state'] == 'started' and rec['result']['sha256'] == sha(res_b) and
          rec['first_read']['left_unchanged'] is True and rec['windows'] == 40 and
          rec['previous']['folder'].endswith('_joinx_r1') and rec['extraction'].endswith('-joinx-r2') and
          rec['passing'] == [20261006, 20261007, 20261008] and rec['binding'] == bind, 'ok record')
    check(g['record'] == dict(folder=str(supp), result_sha256=sha(res_b), record_sha256=sha(
        (supp / 'restricted/RECORD.json').read_bytes()), first_read_sha256=sha(
        (GEN / 'restricted/joint.json').read_bytes()), code_files=f.CODE_FILES, added_sha256=f.ADD_SHA), 'ok record out')
    # independent reading of the saved result: status, L and K, support, sentences
    site = res['site']
    p = g['projection']
    check(res['status'] == 'complete' and p['status'] == 'complete', 'ok status')
    for m in ('L', 'K'):
        iv = site['intervals'][m]
        exp_band = {'suppressed': True} if iv.get('suppressed_small_cell') else dict(
            band=iv['interval'], valid=iv['valid'], na=iv['na'])
        check(p[m] == dict(point=site['mean']['primary'][m], band=exp_band), 'ok ' + m)
    check(p['support'] == {s: dict(L=res['seeds'][s]['support']['primary_L'], K=res['seeds'][s]['support'][
        'primary_Kp']) for s in SEEDS}, 'ok support')
    check(p['sentence_B_clause'] == site['sentence_B_clause'] and p['reading_text'] == site['reading_text'] and
          p['reason'] == site['reason'], 'ok sentence')
    check(res['analysis_status'] == {s: {'status': 'complete', 'category': None} for s in SEEDS}, 'ok analysis')
    check(g['summary'] == expected_summary(f), 'ok summary')
    rows.append('ok: rc 0, JOIN accepted by validate_join; status %s; tier %s; L point %s; K point %s; '
                'support L/K %s; reading_text %s' % (p['status'], site['tier'], 'set' if p['L']['point'] is not None
                                                     else None, 'set' if p['K']['point'] is not None else None,
                                                     [(x['L'], x['K']) for x in p['support'].values()],
                                                     'set' if p['reading_text'] else None))
    rows.append('ok: restricted files opened: joint.json and three seed.json, once each, in that order; '
                'actions.jsonl, components.npz, restricted_summary.json never opened; no canary in the output')
    rows.append('ok: deployment and joint.json unchanged (all digests); copy = %d deployed files + the addendum, '
                'byte equal; NOTE (started), result, RECORD (finished, result digest, windows 40, passers 3)'
                % len(digests(CODE241)))
    # the first program (r1) on the same data: must stop as the live r1 call did
    import joinx as f1
    import receive_join as pc1
    script1, _ = pc1.render(f1, (HERE / 'joinx.py').read_bytes(), syn.RAW, syn.FP, syn.CFG, syn.RECEIPT, add)
    script1_file = work / 'request_r1.sh'
    script1_file.write_bytes(script1)
    after = sorted(['code/' + n for n in digests(CODE241)] + ['code/' + f.ADD] + ['restricted/NOTE.json'])
    r, _ = run_case('r1_program', work, script1_file)
    good = (r['rc'] == 1 and r['stdout'] == 'HOLD schema\n' and r['root_unchanged'] is True and r['supp'] and
            r['supp_files'] == after)
    check(good, 'r1 program -> %s' % r['stdout'].strip())
    rows.append('r1 program (joinx.py %s) on the same data -> %s; new folder holds the code copy, the addendum and '
                'NOTE.json only: %s' % (pc1.CODE[:8], r['stdout'].strip(), r['supp_files'] == after))
    # holds
    after = sorted(['code/' + n for n in digests(CODE241)] + ['code/' + f.ADD] + ['restricted/NOTE.json'])
    for name, field in NEG.items():
        r, _ = run_case(name, work, script_file)
        good = (r['rc'] == 1 and r['stdout'] == 'HOLD ' + field + '\n' and field in f.holds() and
                r['root_unchanged'] is True and
                (not r['supp'] if name in BEFORE_PLACE else (r['supp'] and r['supp_files'] == after)))
        check(good, 'hold %s -> %s' % (name, r['stdout'].strip()))
        rows.append('hold %-18s -> %-26s supp created: %s' % (name, r['stdout'].strip(), r['supp']))
    for name, category in ACCEPTED_FAILED.items():
        r, fold2 = run_case(name, work, script_file)
        good = r['rc'] == 0
        if good:
            g2 = json.loads(verified(pc, f, validate, r['stdout'].encode('ascii'), bind, fold2))['groups']
            s = '20261007' if name == 'identity_projection' else '20261008'
            good = (g2['projection']['status'] == 'failed' and g2['projection']['failure'] is None and
                    g2['projection']['analysis_status'][s] == {'status': 'failed', 'category': category} and
                    g2['summary'] == expected_summary(f))
        check(good, 'accepted-failed ' + name)
        rows.append('accepted, failed state %-20s -> analysis_status %s' % (name, category))
    # PC return checks refuse anything outside the contract (with the ok case's stand-in folder; unmutated passes)
    rejects = 0
    guard = stand_in(validate, folder)
    guard.start()
    check(validate.accepted(json.loads(json.dumps(g))) is True, 'validator accepts the ok return')
    for mut in (lambda x: x['projection'].update(status='interpreted'),
                lambda x: x['projection']['L'].update(point='0.5'),
                lambda x: x['projection'].update(extra=1),
                lambda x: x['projection'].update(reading_text='x' * 2001),
                lambda x: x['summary']['20261006'].update(label_x={'n': 1}),
                lambda x: x['summary']['20261006'].update(alignment_raw_main={'n': 3, 'mean': 1.0}),
                lambda x: x['summary']['20261007'].pop('W'),
                lambda x: x['record'].update(folder='/tmp'),
                lambda x: x['record'].update(added_sha256='0' * 64)):
        x = json.loads(json.dumps(g))
        mut(x)
        rejects += int(validate.accepted(x) is False)
    check(rejects == 9, 'validator rejects')
    for so in (b'SUMX ' + raw + b'\n', b'JOIN ' + raw, b'JOIN {}\n'):
        try:
            pc.verify(f, validate, so, bind)
            check(False, 'verify accepted a bad frame')
        except Exception:
            rejects += 1
    try:
        pc.verify(f, validate, b'JOIN ' + raw + b'\n', '0' * 64)
        check(False, 'verify accepted a wrong binding')
    except Exception:
        rejects += 1
    guard.stop()
    rows.append('PC return checks: %d of 13 malformed returns refused' % rejects)
    print('SYNTHETIC ONLY | joinx %s | validate %s | receive %s | request %s' % (
        pc.CODE, pc.CHECK, sha((HERE / 'receive_join.py').read_bytes()), sha(script)))
    print('\n'.join(rows))
    print('failures: %s' % (bad or 'none'))
    print('RESULT: ' + ('PASS' if not bad and rejects == 13 else 'FAIL'))
    return 0 if not bad and rejects == 13 else 1


if __name__ == '__main__':
    if sys.argv[1:2] == ['case']:
        case(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        sys.exit(main())
