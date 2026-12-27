"""Accept and reject trials of rowx.py on invented products, PC only (research 11, 2026-12-23).
The invented joint result is the projection record of my own NDPNet T1 walk on invented data
(ndp_t1/r5/out_r11q_good01/joint.json, extension.projection: the same registered projected.site() return, written by
the same K31 code), serialized as joinx_r2.py writes joint_projection_supp.json; RECORD.json is written with the
fields rowx checks; the core modules are the byte copies of the deployed code folder (dense_t1_sum/join_supp/code241),
at their registered digests.  Each case runs the exact here-document Python of a rendered request in a fresh
interpreter with: SUPP pointing into the case folder, the two result pins set to the invented files' digests, host()
a no-op, interpreter() returning the PC numpy version, the 0700/0600 mode rules and the uid dropped (Windows), and
ctypes.CDLL of menu28.so stubbed (cl240_core loads it on import; no function of it is called by rowx).
usage: synthetic_row.py <work folder, must not exist> <rendered request file>
       synthetic_row.py case <name> <case folder> <rendered request file>        (one case; used by the parent)"""
import builtins
import copy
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
T = HERE.parents[1]
SRC = T / 'cl1329_keyan11/ndp_t1/r5/out_r11q_good01/joint.json'
CODE241 = T / 'cl1329_keyan11/dense_t1_sum/join_supp/code241'
DEV = 'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35'
CORE = ('frozen/cl485_core.py', 'frozen/cl474_core.py', 'cl298/cl240_core.py')
SUPP_REL = 'home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1_joinx_r2'
# case -> expected outcome: 'ROW' or the hold field
CASES = {'ok': 'ROW', 'ok_small': 'ROW', 'result_byte': 'result', 'record_changed': 'record', 'core_changed': 'core',
         'pooled_tier': 'site.tier', 'seed_absent': 'result', 'not_interpreted': 'seeds.20261006',
         'third_file': 'ROW'}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def body(result):
    return json.dumps(result, sort_keys=True, ensure_ascii=False, allow_nan=False, separators=(',', ':')).encode('utf8')


def canon(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=True, allow_nan=False, separators=(',', ':')).encode('ascii')


def build(folder, name):
    """Invented SUPP folder for one case; returns (result pin, record pin)."""
    supp = folder / SUPP_REL
    (supp / 'restricted').mkdir(parents=True)
    for rel in CORE:
        p = supp / 'code' / DEV / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes((CODE241 / DEV / rel).read_bytes())
    result = copy.deepcopy(json.loads(SRC.read_bytes())['extension']['projection'])
    if name == 'ok_small':
        s = result['seeds']['20261007']
        for k in ('L', 'loss_hits', 'losses'):
            s['point']['primary'][k] = None
        s['suppressed']['point/primary/L'] = 3
    if name == 'pooled_tier':
        tiers = ['L>=0.80', '0.50<=L<0.80', 'L<0.50']
        result['site']['tier'] = tiers[(tiers.index(result['site']['tier']) + 1) % 3]
    if name == 'seed_absent':
        del result['seeds']['20261008']
    if name == 'not_interpreted':
        result['seeds']['20261006']['status'] = 'failed'
    b = body(result)
    res_pin = sha(b)
    (supp / 'restricted/joint_projection_supp.json').write_bytes(b)
    rec = dict(extraction='DenseTNT-CL1330-T1-a01-joinx-r2', attempt='DenseTNT-CL1330-T1-a01', state='finished',
               result=dict(file='/' + SUPP_REL + '/restricted/joint_projection_supp.json', sha256=res_pin,
                           status='complete'))
    r = canon(rec)
    rec_pin = sha(r)
    (supp / 'restricted/RECORD.json').write_bytes(r)
    if name == 'result_byte':
        raw = bytearray(b)
        raw[len(raw) // 2] ^= 1
        (supp / 'restricted/joint_projection_supp.json').write_bytes(bytes(raw))
    if name == 'record_changed':
        (supp / 'restricted/RECORD.json').write_bytes(canon(dict(rec, state='started')))
    if name == 'core_changed':
        p = supp / 'code' / DEV / 'frozen/cl485_core.py'
        p.write_bytes(p.read_bytes() + b'\n')
    if name == 'third_file':
        (supp / 'restricted/NOTE.json').write_bytes(b'{"note":"not read"}')
    return res_pin, rec_pin, supp


class Stub:
    def __init__(self, path):
        assert Path(path).name == 'menu28.so'

        def ade(*a):
            raise AssertionError('menu28 ade called')
        self.ade = ade


def case(name, folder, script_file):
    import stat
    folder = Path(folder).resolve()
    res_pin, rec_pin, supp = build(folder, name)
    before = {p.relative_to(folder).as_posix(): sha(p.read_bytes()) for p in folder.rglob('*') if p.is_file()}
    script = Path(script_file).read_bytes()
    head, rest = script.split(b"<<'PY'\n", 1)
    code = rest.rsplit(b'\nPY\n', 1)[0]
    defs, last = code.rsplit(b'\n', 1)
    assert last.startswith(b'raise SystemExit(run(') and b'unitraj_cu128/bin/python -IB -' in head
    env = {'__name__': 'synthetic_only'}
    exec(compile(defs, 'synthetic_only', 'exec'), env)
    import numpy
    real_supp = env['SUPP']
    env.update(SUPP=str(supp), RESULT_SHA=res_pin, RECORD_SHA=rec_pin, UID=os.stat(supp).st_uid,
               host=lambda: None, interpreter=lambda: numpy.__version__)
    need, UID = env['need'], env['UID']

    def directory(st, field='directory'):
        need(stat.S_ISDIR(st.st_mode) and st.st_uid == UID, field)

    def regular(st, field='file'):
        need(stat.S_ISREG(st.st_mode) and st.st_uid == UID and st.st_nlink == 1 and st.st_size > 0, field)
        return st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns
    env.update(directory=directory, regular=regular)
    # the record check compares the record's result path with SUPP: keep the stored path of the real folder
    real_extract = env['extract']

    def extract(read, binding, version):
        env['SUPP'] = '/' + SUPP_REL
        try:
            return real_extract(read, binding, version)
        finally:
            env['SUPP'] = str(supp)
    env['extract'] = extract
    real_core = env['core']

    def core():
        env['SUPP'] = str(supp)
        try:
            return real_core()
        finally:
            env['SUPP'] = '/' + SUPP_REL
    env['core'] = core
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
    rc = None
    with patch.object(ctypes, 'CDLL', Stub), patch.object(builtins, 'open', logged), \
            patch.object(io, 'open', logged), patch.object(sys, 'stdout', Out):
        try:
            exec(compile(last, 'synthetic_only', 'exec'), env)
        except SystemExit as e:
            rc = e.code
    after = {p.relative_to(folder).as_posix(): sha(p.read_bytes()) for p in folder.rglob('*') if p.is_file()}
    out = dict(case=name, rc=rc, stdout=stream.getvalue().decode('ascii'), opened=opened,
               unchanged=after == before, real_supp=real_supp, result_pin=res_pin, record_pin=rec_pin)
    print('CASE ' + json.dumps(out))


def run_case(name, work, script_file):
    folder = work / name
    folder.mkdir()
    p = subprocess.run([sys.executable, '-I', '-B', str(Path(__file__).resolve()), 'case', name, str(folder),
                        str(script_file)], capture_output=True, timeout=600)
    line = [ln for ln in p.stdout.decode('utf8').splitlines() if ln.startswith('CASE ')]
    if p.returncode != 0 or len(line) != 1:
        return dict(case=name, rc='runner', stderr=p.stderr.decode('utf8', 'replace')[-1500:])
    return json.loads(line[0][5:])


def check_ok(r, name):
    """Values of the accepted return against direct reads of the invented products (my own invented data)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location('validate_row_syn', HERE / 'validate_row.py')
    v = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(v)
    doc = json.loads(r['stdout'][4:])
    v.SOURCE = dict(v.SOURCE, result_sha256=r['result_pin'], record_sha256=r['record_pin'])
    g = doc['groups']
    res = json.loads(SRC.read_bytes())['extension']['projection']
    rows = []
    rows.append(('validator accepts', v.accepted(g)))
    eq = True
    for s in ('20261006', '20261007', '20261008'):
        pt = res['seeds'][s]['point']
        for c in ('primary', 'switch', 'stay', 'top1'):
            src = pt['primary'] if c == 'primary' else pt['variants'][c]
            got = g['seeds'][s]['cells'][c]
            for k in got:
                if name == 'ok_small' and s == '20261007' and c == 'primary' and k in ('L', 'loss_hits', 'losses'):
                    eq &= got[k] is None
                else:
                    eq &= got[k] == src[k]
        for side in ('own', 'donor'):
            for k, val in g['seeds'][s]['donor'][side].items():
                eq &= val == pt['donor'][side][k]
        eq &= g['seeds'][s]['scalars']['empty_pool_windows'] == pt['empty_pool_windows']
    for c in ('primary', 'switch', 'stay', 'top1'):
        src = res['site']['mean']['primary'] if c == 'primary' else res['site']['mean']['variants'][c]
        eq &= all(g['pooled']['cells'][c][k] == src[k] for k in g['pooled']['cells'][c])
    eq &= g['pooled']['tier'] == res['site']['tier']
    rows.append(('values equal the invented products', eq))
    if name == 'ok_small':
        s7 = g['seeds']['20261007']
        rows.append(('hidden cell stays hidden; tier and share None',
                     s7['tier'] is None and s7['switch_share']['value'] is None and
                     s7['switch_share']['denominator'] is None and 'point/primary/L' in s7['suppressed']))
    else:
        tiers = [g['seeds'][s]['tier'] for s in ('20261006', '20261007', '20261008')]
        rows.append(('per-seed tiers present', all(t is not None for t in tiers)))
    rows.append(('only the two files opened, read only',
                 sorted(set(p for p, m in r['opened'] if 'restricted' in p)) ==
                 [SUPP_REL + '/restricted/RECORD.json', SUPP_REL + '/restricted/joint_projection_supp.json']
                 and all(m in ('rb', 'r') for p, m in r['opened'])))
    return rows


def main():
    work = Path(sys.argv[1]).resolve()
    script_file = Path(sys.argv[2]).resolve()
    work.mkdir()
    fails = []
    for name, expect in CASES.items():
        r = run_case(name, work, script_file)
        out = r.get('stdout', '')
        if expect == 'ROW':
            good = r.get('rc') == 0 and out.startswith('ROW ') and r.get('unchanged') is True
            print('case %-16s expect ROW   got rc=%s %s unchanged=%s' % (name, r.get('rc'), out[:4].strip() or out,
                                                                         r.get('unchanged')))
            if good:
                for label, ok in check_ok(r, name):
                    print('   %-44s %s' % (label, 'ok' if ok else 'FAIL'))
                    good &= bool(ok)
        else:
            good = r.get('rc') == 1 and out == 'HOLD ' + expect + '\n' and r.get('unchanged') is True
            print('case %-16s expect HOLD %-15s got rc=%s %s' % (name, expect, r.get('rc'), out.strip() or r))
        if not good:
            fails.append(name)
    print('RESULT: ' + ('FAIL ' + ' '.join(fails) if fails else 'PASS'))
    return 1 if fails else 0


if __name__ == '__main__':
    if sys.argv[1:2] == ['case']:
        case(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        sys.exit(main())
