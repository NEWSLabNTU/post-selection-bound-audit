"""F_statistics opening, step 2 (research 11, 2026-12-26; owner agreed 10:45, order via the coordinator, note cd49a828...
section 3 item 2, conditions 1-5).  Step 1 (#12647, #12649) found no record named F_statistics in the NDPNet or DenseTNT
first-read roots: the journal folders hold event files; the stored records per seed are restricted/<seed>/actions.jsonl,
components.npz and seed.json (DenseTNT also restricted/joint.json and restricted_summary.json).

This program prints KEY NAMES ONLY, never a value, so that the place of the per-arm, per-outer-fold chosen parameters and
inner utility can be found or shown absent:
  - key tree of seed.json, joint.json, restricted_summary.json (dicts over 40 keys: one sample key; lists: first item);
  - member names, shapes and dtypes of components.npz;
  - every key path (list positions folded to []) whose last name is a selection word, over the whole structure;
  - row census of actions.jsonl, seed 20261006: which keys the per-window rows carry, by replaceable or not, with counts.
SHA-256 of each record file before opening and after reading; a difference stops.  Open guard: only the listed files.
DenseTNT: all of the above goes only to <out>/densetnt/fstat_keys_densetnt.txt (mode 0600); stdout gets, per word, yes or
no, whether its row-key signatures equal NDPNet's, and the restricted file's size and SHA-256.
usage: python -I -B fstat_keys_01.py run <out>"""
import collections
import hashlib
import json
import os
import re
import sys

import numpy as np

ROOTS = {'NDPNet': '/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01',
         'DenseTNT': '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1'}
SEEDS = ('20261006', '20261007', '20261008')
CENSUS_SEED = '20261006'
TRUTH_WORDS = ('truth', 'converted', 'heldout', 'held_out', 'groundtruth', 'ground_truth', 'label', 'annotation')
WORD = re.compile(r'^(chosen|choices?|inner_U|U|U_star|per_fold|outer_fold|lam|alpha|tau|tau_star|rate|grid|p|'
                  r'selections?|selected|candidates|ridge|util\w*|\w*_chosen|chosen_\w*)$')
WORDS_REPORTED = ('chosen', 'choices', 'inner_U', 'per_fold', 'outer_fold', 'U', 'lam', 'alpha', 'tau')


class Stop(Exception):
    pass


def need(v, msg):
    if not v:
        raise Stop(msg)


def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def kind(x):
    if isinstance(x, dict):
        return 'dict[%d]' % len(x)
    if isinstance(x, (list, tuple)):
        return 'list[%d]' % len(x)
    return type(x).__name__


def tree(x, path, depth, out, maxdepth=6):
    out.append('%s %s' % (path, kind(x)))
    if depth >= maxdepth:
        return
    if isinstance(x, dict):
        if len(x) > 40:
            k = next(iter(x))
            out[-1] += ' (more than 40 keys: one sample key)'
            tree(x[k], path + '.<one of %d keys>' % len(x), depth + 1, out, maxdepth)
        else:
            for k, v in x.items():
                tree(v, path + '.' + str(k), depth + 1, out, maxdepth)
    elif isinstance(x, (list, tuple)) and x:
        tree(x[0], path + '[]', depth + 1, out, maxdepth)


def find_words(x, path, found, depth=0):
    """Every key path whose last name is a selection word; lists up to 50 items are walked whole, longer ones by item 0."""
    if depth > 12:
        return
    if isinstance(x, dict):
        for k, v in x.items():
            p = path + '.' + str(k)
            if WORD.match(str(k)):
                found[p] += 1
            find_words(v, p, found, depth + 1)
    elif isinstance(x, (list, tuple)):
        for v in (x if len(x) <= 50 else x[:1]):
            find_words(v, path + '[]', found, depth + 1)


def words_present(found):
    last = {p.rsplit('.', 1)[-1] for p in found}
    return {w: ('yes' if w in last else 'no') for w in WORDS_REPORTED}


def read_json(p, out, tag, found):
    a = sha_file(p)
    with open(p, encoding='utf-8') as f:
        x = json.load(f)
    b = sha_file(p)
    need(a == b, 'digest changed while reading ' + tag)
    out.append('FILE %s bytes %d sha256 %s (before = after)' % (tag, os.path.getsize(p), a))
    t = []
    tree(x, tag, 0, t)
    out.extend('KEY ' + s for s in t)
    f2 = collections.Counter()
    find_words(x, tag, f2)
    for p2, n in sorted(f2.items()):
        out.append('WORDPATH %s count %d' % (p2, n))
    found.update(f2)


def read_npz(p, out, tag, found):
    a = sha_file(p)
    with np.load(p, allow_pickle=False) as z:
        names = list(z.files)
        for k in names:
            arr = z[k]
            out.append('NPZ %s.%s shape %s dtype %s' % (tag, k, 'x'.join(map(str, arr.shape)) or 'scalar', arr.dtype))
            if WORD.match(k.rsplit('/', 1)[-1].rsplit('.', 1)[-1]):
                found[tag + '.' + k] += 1
            del arr
    b = sha_file(p)
    need(a == b, 'digest changed while reading ' + tag)
    out.append('FILE %s bytes %d sha256 %s (before = after) members %d' % (tag, os.path.getsize(p), a, len(names)))


def census(p, out, tag):
    a = sha_file(p)
    sig = collections.Counter()
    top = collections.Counter()
    with open(p, 'rb') as f:
        for line in f:
            if not line.strip():
                continue
            d = json.loads(line)
            repl = len(d['outside']) >= 1
            f29 = d.get('F0-29')
            k29 = tuple(sorted(f29)) if isinstance(f29, dict) else ('<' + kind(f29) + '>',)
            ot = f29.get('other_totals') if isinstance(f29, dict) else None
            kot = tuple(sorted(ot)) if isinstance(ot, dict) else ('<' + kind(ot) + '>',)
            f36 = d.get('F0-36-weight6')
            k36 = tuple(sorted(f36)) if isinstance(f36, dict) else ('<' + kind(f36) + '>',)
            sig[(repl, k29, kot, k36)] += 1
            top[(repl, tuple(sorted(d)))] += 1
            del d
    b = sha_file(p)
    need(a == b, 'digest changed while reading ' + tag)
    out.append('FILE %s bytes %d sha256 %s (before = after)' % (tag, os.path.getsize(p), a))
    u29 = sorted({k for s in sig for k in s[1]})
    uot = sorted({k for s in sig for k in s[2]})
    u36 = sorted({k for s in sig for k in s[3]})
    utop = sorted({k for s in top for k in s[1]})
    out.append('ROWKEYS %s top-level union %s' % (tag, ','.join(utop)))
    out.append('ROWKEYS %s F0-29 union %s' % (tag, ','.join(u29)))
    out.append('ROWKEYS %s other_totals union %s' % (tag, ','.join(uot)))
    out.append('ROWKEYS %s F0-36-weight6 union %s' % (tag, ','.join(u36)))
    for (repl, kt), n in sorted(top.items(), key=lambda t: (not t[0][0], -t[1])):
        miss = [k for k in utop if k not in kt]
        out.append('ROWSIG %s top replaceable=%s rows %d missing %s' % (tag, repl, n, ','.join(miss) or '-'))
    for (repl, k29, kot, k36), n in sorted(sig.items(), key=lambda t: (not t[0][0], -t[1])):
        out.append('ROWSIG %s replaceable=%s rows %d F0-29 missing %s other_totals missing %s F0-36 missing %s' % (
            tag, repl, n, ','.join(k for k in u29 if k not in k29) or '-', ','.join(k for k in uot if k not in kot) or '-',
            ','.join(k for k in u36 if k not in k36) or '-'))
    return {(r, k29, kot, k36) for (r, k29, kot, k36) in sig}, {k for k in top}


def files_of(m):
    r = ROOTS[m]
    fs = []
    for s in SEEDS:
        fs += [os.path.join(r, 'restricted', s, x) for x in ('seed.json', 'components.npz')]
    fs.append(os.path.join(r, 'restricted', CENSUS_SEED, 'actions.jsonl'))
    if m == 'DenseTNT':
        fs += [os.path.join(r, 'restricted', x) for x in ('joint.json', 'restricted_summary.json')]
    return fs


def guard(out):
    sep = os.sep
    pre = [os.path.abspath(out) + sep] + [os.path.abspath(p) + sep for p in {sys.prefix, sys.base_prefix, sys.exec_prefix}]
    pre += [sep + 'proc' + sep, sep + 'dev' + sep, sep + 'sys' + sep]
    files = {os.path.abspath(p) for m in ROOTS for p in files_of(m)}
    pre = tuple(pre)
    opened = set()

    def hook(event, args):
        if event != 'open' or not args or isinstance(args[0], int):
            return
        ap = os.path.abspath(os.fsdecode(args[0]))
        if any(w in ap.lower() for w in TRUTH_WORDS):
            raise PermissionError('guard refused a truth-word path')
        if ap in files or ap.startswith(pre):
            opened.add(ap)
            return
        raise PermissionError('guard refused an open')
    sys.addaudithook(hook)
    return opened


def run(out):
    res = {}
    for m in ('NDPNet', 'DenseTNT'):
        r, lines, found = ROOTS[m], [], collections.Counter()
        for s in SEEDS:
            read_json(os.path.join(r, 'restricted', s, 'seed.json'), lines, '%s.%s.seed.json' % (m, s), found)
            read_npz(os.path.join(r, 'restricted', s, 'components.npz'), lines, '%s.%s.components.npz' % (m, s), found)
        if m == 'DenseTNT':
            for x in ('joint.json', 'restricted_summary.json'):
                read_json(os.path.join(r, 'restricted', x), lines, '%s.%s' % (m, x), found)
        sigs = census(os.path.join(r, 'restricted', CENSUS_SEED, 'actions.jsonl'), lines,
                      '%s.%s.actions.jsonl' % (m, CENSUS_SEED))
        res[m] = (lines, found, sigs)
    nl, nf, ns = res['NDPNet']
    for s in nl:
        print(s, flush=True)
    for w, yn in words_present(nf).items():
        print('NDP_WORD %s %s' % (w, yn), flush=True)
    dl, df, ds = res['DenseTNT']
    for w, yn in words_present(df).items():
        print('DT_WORD %s %s' % (w, yn), flush=True)
    print('DT_ROW_SIGNATURES_EQUAL_NDP %s' % ('yes' if ds == ns else 'no'), flush=True)
    d = os.path.join(out, 'densetnt')
    os.makedirs(d, mode=0o700, exist_ok=True)
    p = os.path.join(d, 'fstat_keys_densetnt.txt')
    b = ('\n'.join(dl) + '\n').encode('utf-8')
    fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, 'wb') as f:
        f.write(b)
    print('DT_FILE fstat_keys_densetnt.txt bytes', len(b), 'sha256', hashlib.sha256(b).hexdigest(), flush=True)
    return 0


def selftest():
    res = []
    found = collections.Counter()
    find_words({'a': [{'outer_fold': 0, 'chosen': {'inner_U': 1.0, 'lam': 2}}] * 5, 'rows': [{'x': 1}] * 60}, 'T', found)
    want = {'T.a[].outer_fold', 'T.a[].chosen', 'T.a[].chosen.inner_U', 'T.a[].chosen.lam'}
    res.append(('selection words found at every depth', set(found) == want))
    wp = words_present(found)
    res.append(('word presence yes and no', wp['inner_U'] == 'yes' and wp['per_fold'] == 'no'))
    found2 = collections.Counter()
    find_words({'gains': [1.0, 2.0], 'meta': {'seed': 6}}, 'T', found2)
    res.append(('no selection word in a plain record (must be empty)', not found2))
    t = []
    tree({'k%d' % i: {'v': [1.5]} for i in range(45)}, 'T', 0, t)
    res.append(('more than 40 keys gives one sample key, no value printed',
                len(t) == 4 and 'one sample key' in t[0] and all('1.5' not in s for s in t)))
    return res


def main(argv):
    with open(os.path.abspath(__file__), 'rb') as f:
        me = hashlib.sha256(f.read()).hexdigest()
    print('PROGRAM', os.path.basename(__file__), me, 'numpy', np.__version__, 'python', sys.version.split()[0], flush=True)
    res = selftest()
    for name, ok in res:
        print('SELFTEST', 'PASS' if ok else 'FAIL', name, flush=True)
    if not all(ok for _, ok in res):
        print('STOP selftest')
        return 3
    print('SELFTEST %d/%d PASS' % (len(res), len(res)), flush=True)
    if argv[0] == 'selftest':
        return 0
    need(argv[0] == 'run', 'mode')
    out = os.path.abspath(argv[1])
    need(os.path.isdir(out) and not os.listdir(out), 'out folder empty')
    opened = guard(out)
    for probe in ('/mnt/evo/thsxw/womd_eval/__probe_truth_not_named__',
                  os.path.join(ROOTS['NDPNet'], 'journal', '__probe__'),
                  os.path.join(ROOTS['DenseTNT'], 'reader-journal', '__probe__'),
                  os.path.join(ROOTS['DenseTNT'], 'journal', '__probe__'),
                  os.path.join(ROOTS['NDPNet'], 'restricted', CENSUS_SEED, 'actions.jsonl.__probe__')):
        try:
            open(probe, 'rb')
            print('STOP probe accepted')
            return 6
        except PermissionError:
            print('PROBE refused', probe, flush=True)
        except OSError as e:
            print('STOP probe reached the file system', type(e).__name__)
            return 6
    rc = run(out)
    print('OPEN_CHECK opened=%d truth_word_paths=%d journal_paths=%d' % (
        len(opened), sum(1 for p in opened if any(w in p.lower() for w in TRUTH_WORDS)),
        sum(1 for p in opened if '/journal/' in p or '/reader-journal/' in p)), flush=True)
    return rc


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except Stop as e:
        print('STOP', e, flush=True)
        sys.exit(2)
    except Exception as e:
        tb = e.__traceback__
        where = []
        while tb is not None:
            where.append('%s:%d %s' % (os.path.basename(tb.tb_frame.f_code.co_filename), tb.tb_lineno, tb.tb_frame.f_code.co_name))
            tb = tb.tb_next
        print('ERROR', type(e).__name__, ' < '.join(reversed(where)), flush=True)
        sys.exit(1)
