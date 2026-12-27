"""Section 2 of note 7d7475b5 (research 11, 2026-12-25), step 1: read-only layout survey on 241 for the DenseTNT first
read, its code and its stream.  Prints names, types, sizes, SHA-256 of code and small JSON files, and from JSON files
only key paths plus string values that are 64-hex digests, paths or identifiers (never a number, never a value string
that starts with a digit).  Opens no file under a name holding a truth word; reads no actions.jsonl, no stream body.
usage: python -I -B - < this file   (run by sec2_survey_01.sh)"""
import hashlib
import json
import os
import re
import stat

DT_ROOT = '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1'
NDP_ROOT = '/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01'
STREAMS = '/home/thsxw/womd_recv_v1/densetnt'
TRUTH = ('truth', 'converted', 'heldout', 'held_out', 'groundtruth', 'ground_truth', 'label', 'annotation')
HEX = re.compile(r'^[0-9a-f]{64}$')
IDENT = re.compile(r'^[A-Za-z_][A-Za-z0-9_.:/\-]{0,200}$')
JSON_MAX = 4 << 20


def bad(p):
    return any(w in p.lower() for w in TRUTH)


def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def ls(d, depth, pre='LS'):
    try:
        names = sorted(os.listdir(d))
    except OSError as e:
        print(pre, d, 'ERR', type(e).__name__)
        return
    for n in names:
        p = os.path.join(d, n)
        st = os.lstat(p)
        kind = 'dir' if stat.S_ISDIR(st.st_mode) else 'link' if stat.S_ISLNK(st.st_mode) else 'file'
        print(pre, p, kind, st.st_size, oct(st.st_mode & 0o777), 'TRUTHWORD' if bad(n) else '')
        if kind == 'dir' and depth > 1 and not bad(n):
            ls(p, depth - 1, pre)


def walk_json(o, path, out):
    if isinstance(o, dict):
        for k, v in o.items():
            walk_json(v, path + '.' + str(k), out)
    elif isinstance(o, list):
        if o and all(isinstance(x, (int, float)) for x in o):
            out.append((path + '[]', 'numbers', len(o)))
        else:
            for i, v in enumerate(o[:64]):
                walk_json(v, '%s[%d]' % (path, i), out)
            if len(o) > 64:
                out.append((path + '[...]', 'more', len(o)))
    elif isinstance(o, str):
        s = o.strip()
        if s.startswith('{') or s.startswith('['):
            try:
                walk_json(json.loads(s), path + '<json>', out)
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


def show_json(p):
    st = os.stat(p)
    if st.st_size > JSON_MAX or bad(p):
        print('JSON', p, 'skipped size', st.st_size)
        return
    with open(p, 'rb') as f:
        b = f.read()
    print('JSON', p, 'sha256', hashlib.sha256(b).hexdigest(), 'bytes', len(b))
    try:
        o = json.loads(b)
    except ValueError:
        print('JSON', p, 'not json')
        return
    out = []
    walk_json(o, '$', out)
    for path, kind, v in out[:400]:
        print('  K', path, kind, v)
    if len(out) > 400:
        print('  K ... more', len(out) - 400)


def json_files(d, depth):
    for n in sorted(os.listdir(d)):
        p = os.path.join(d, n)
        if bad(n):
            continue
        if os.path.isdir(p) and not os.path.islink(p) and depth > 1:
            yield from json_files(p, depth - 1)
        elif n.endswith('.json') and os.path.isfile(p):
            yield p


def code_dirs(root):
    for dp, dn, fn in os.walk(root):
        dn[:] = sorted(x for x in dn if not bad(x))
        if os.path.basename(dp) == 'cl1257_main':
            yield dp


def main():
    print('== A first-read folder, two levels')
    ls(DT_ROOT, 2)
    print('== B JSON files in the first-read folder (three levels), digests/paths/identifiers only')
    for p in json_files(DT_ROOT, 3):
        show_json(p)
    print('== C code folders named cl1257_main, file digests')
    for root in (os.path.join(DT_ROOT, 'code'), os.path.join(NDP_ROOT, 'code')):
        if not os.path.isdir(root):
            print('CODE', root, 'absent')
            continue
        for d in code_dirs(root):
            for n in sorted(os.listdir(d)):
                p = os.path.join(d, n)
                if os.path.isfile(p):
                    print('CODE', p, os.path.getsize(p), sha_file(p))
    print('== D stream folder, one level; its JSON files')
    ls(STREAMS, 1)
    for p in json_files(STREAMS, 1):
        show_json(p)
    print('SURVEY_END')


main()
