"""Section 2 of note 7d7475b5 (research 11, 2026-12-25), step 2: read-only, on 241.  (a) the DenseTNT first read's
control files (top level, journal/, reader-journal/): JSON key paths with digest/path/identifier strings only;
(b) the kit folder the first read bound (worker24.py line 103: ROOT.parent/'DenseTNT_CL1312_AB'): one-level listing,
its code/ folder listing with file digests, and the full text of code/dense_drive.py (the module whose real_stream
main_candidate_CL1318.py line 93 calls for DenseTNT); (c) in that kit folder (two levels), JSON key paths that name
ledger/payload/manifest/stream/prediction with their digests.  Never a number; no truth-word names opened.
usage: python -I -B - < this file   (run by sec2_survey_02.sh)"""
import hashlib
import json
import os
import re
import stat

DT_ROOT = '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1'
KIT = '/home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB'
TRUTH = ('truth', 'converted', 'heldout', 'held_out', 'groundtruth', 'ground_truth', 'label', 'annotation')
HEX = re.compile(r'^[0-9a-f]{64}$')
IDENT = re.compile(r'^[A-Za-z_][A-Za-z0-9_.:/\-]{0,200}$')
WANT = re.compile(r'(?i)ledger|payload|manifest|stream|prediction|first30|checkpoint|source|readback|S0_F0')
MAXB = 4 << 20


def bad(p):
    return any(w in p.lower() for w in TRUTH)


def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def walk(o, path, out):
    if isinstance(o, dict):
        for k, v in o.items():
            walk(v, path + '.' + str(k), out)
    elif isinstance(o, list):
        if o and all(isinstance(x, (int, float)) for x in o):
            out.append((path + '[]', 'numbers', len(o)))
        else:
            for i, v in enumerate(o[:64]):
                walk(v, '%s[%d]' % (path, i), out)
            if len(o) > 64:
                out.append((path + '[...]', 'more', len(o)))
    elif isinstance(o, str):
        s = o.strip()
        if s.startswith('{') or s.startswith('['):
            try:
                walk(json.loads(s), path + '<json>', out)
                return
            except ValueError:
                pass
        if HEX.match(o):
            out.append((path, 'hex', o))
        elif IDENT.match(o):
            out.append((path, 'str', o))
        else:
            out.append((path, 'str-hidden', len(o)))
    else:
        out.append((path, type(o).__name__, '-'))


def show(p, only_want=False, cap=300):
    st = os.lstat(p)
    if not stat.S_ISREG(st.st_mode) or st.st_size > MAXB or bad(p):
        return
    with open(p, 'rb') as f:
        b = f.read()
    try:
        o = json.loads(b)
    except ValueError:
        print('FILE', p, 'not-json bytes', len(b), 'sha256', hashlib.sha256(b).hexdigest())
        return
    out = []
    walk(o, '$', out)
    if only_want:
        out = [x for x in out if WANT.search(x[0]) and x[1] in ('hex', 'str')]
        if not out:
            return
    print('FILE', p, 'json bytes', len(b), 'sha256', hashlib.sha256(b).hexdigest())
    for path, kind, v in out[:cap]:
        if kind in ('hex', 'str', 'more', 'numbers') or not only_want:
            print('  K', path, kind, v)
    if len(out) > cap:
        print('  K ... more', len(out) - cap)


def files(d, depth):
    try:
        names = sorted(os.listdir(d))
    except OSError:
        return
    for n in names:
        p = os.path.join(d, n)
        if bad(n):
            continue
        if os.path.isdir(p) and not os.path.islink(p):
            if depth > 1:
                yield from files(p, depth - 1)
        else:
            yield p


def main():
    print('== a first-read control files')
    for sub in ('', 'journal', 'reader-journal'):
        d = os.path.join(DT_ROOT, sub) if sub else DT_ROOT
        for p in files(d, 1):
            show(p)
    print('== b kit folder')
    for n in sorted(os.listdir(KIT)):
        p = os.path.join(KIT, n)
        st = os.lstat(p)
        print('LS', p, 'dir' if stat.S_ISDIR(st.st_mode) else 'file', st.st_size, 'TRUTHWORD' if bad(n) else '')
    code = os.path.join(KIT, 'code')
    for dp, dn, fn in os.walk(code):
        dn[:] = sorted(x for x in dn if not bad(x))
        for n in sorted(fn):
            p = os.path.join(dp, n)
            if os.path.isfile(p) and not os.path.islink(p):
                print('CODE', p, os.path.getsize(p), sha_file(p))
    dd = os.path.join(code, 'dense_drive.py')
    if os.path.isfile(dd):
        with open(dd, 'rb') as f:
            b = f.read()
        print('TEXT_BEGIN', dd, hashlib.sha256(b).hexdigest(), len(b))
        print(b.decode('utf-8'))
        print('TEXT_END')
    print('== c kit JSON fields naming ledgers/streams')
    for p in files(KIT, 2):
        if '/code/' not in p:
            show(p, only_want=True)
    print('SURVEY_END')


main()
