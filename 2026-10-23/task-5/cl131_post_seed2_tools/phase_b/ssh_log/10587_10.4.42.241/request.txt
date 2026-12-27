set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IB - <<'PY'
"""Supplementary joint reading of the projection-sign item, plus summary fields, for DenseTNT-CL1330-T1-a01
(owner order ORDER_OWNER_DENSE_T1_JOIN_20261222.md, research 11). No execution on import.
Version r2 of joinx.py (2cbc8fd3, sent once as ssh_log #10572: HOLD schema after the code copy and NOTE.json, before
the registered function; the window list was read from seed.json 'scenes', which the registered writer
main_candidate_CL1318.private() moves to actions.jsonl; seed.json keeps it as census, [window, ok] in order, and
align() checked [s['id'] for s in scenes] == [w for w, ok in census if ok] in the original run). r2 reads the list
from census, writes to a new folder _joinx_r2 and names the r1 folder in its record (r1 left as it is).
Derived from statx.py (373f438c, run once as ssh_log #10505): the same pinned identity checks of joint.json and the
three seed.json (F0-29 fingerprints of the accepted main table, receipts, model/scope/seed/binding/gate). Reads
exactly those four files of the run; never actions.jsonl, components.npz, private tables or labels.
Part one, the joint reading, in this order:
  1. the deployed code folder is checked as the worker checked it (worker24.verify_tree): code/FILES.json at the
     staged digest, the files exactly its members, each at its digest;
  2. the first read's record (joint.json extension.projection) must be the failed record exported at 20:41;
  3. a new sibling folder receives a byte copy of that code folder plus, and only, the registered addendum
     (3c21d155...) at the path projection_sign_joint.wording() opens; the original deployment and joint.json are not
     touched (adding a file inside the deployment would break its own file-set check);
  4. from the copy, the registered function projected.site() runs once, as projected.joint() calls it, with inputs
     taken only from the three seed.json: each seed's projection product (seed, donor_sha, projection), the window
     list (census windows with ok true, in census order, checked equal across seeds and against
     ordered_ids_sha256) and the passers (gate.pass); no matrix is rebuilt, nothing is drawn, fitted or tuned;
  5. its result is saved beside a record saying that this is a step added after the first read, and why.
Part two: from each seed.json summary, the alignment_raw_* and alignment_abstain_* items, R2, R2_above_09,
holdout_R2, interaction_rms and W (n, mean, 95% band, median, quartiles; a small cell stays {n}).
Any identity, digest or list mismatch stops with the field name only."""
import hashlib
import json
import math
import os
import re
import stat
import sys
import time
from pathlib import Path

ATTEMPT = 'DenseTNT-CL1330-T1-a01'
ID = ATTEMPT + '-joinx-r2'
ROOT = '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1'
SUPP = '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1_joinx_r2'
PREVIOUS = dict(folder='/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1_joinx_r1', extraction=ATTEMPT + '-joinx-r1',
                program_sha256='2cbc8fd3c73cc8816e87ecdb826becee0b2785ae429520e936b3473ecbe58c9c',
                outcome='held (schema) after the code copy and NOTE.json, before the registered function: the '
                        'window list was read from seed.json scenes, which the registered writer moves to '
                        'actions.jsonl; left as it is')
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
PY_SHA = '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
NUMPY = {'__init__.py': '6ae17b070c0f70a8e3cad89a510a256942e5a1f37ea5feb120cec167ed2a6236',
         '_core/_multiarray_umath.cpython-310-x86_64-linux-gnu.so':
             'c634eaf05367af02b815cf3d2020fbeee9b47426af1fe26cf3189e4798932dc5'}
CODE_FILES = '6ebf28f63d4a0e39feee51aa4b9a6c37669e80647fda60bff4c185432ffb3aa2'
PROJ = 'cl436_womd_reader_implementation/k31_cl1027/cl1114_h/projection'
DEV = 'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35'
ADD = DEV + '/governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md'
ADD_SHA = '3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b'
READER = '78866555db3ed03a274c9d764f8568fbc6a3ae27151df719868270f8ea91d658'
SCOPE = 'T1 original input only. A04 noise and curves separated under T1-T4. No such reads here.'
SEEDS = ('20261006', '20261007', '20261008')
GROUPS = SEEDS + ('joint',)
FIELDS = ('C_eval', 'N6', 'S', 'W1', 'W2', 'W4')
FIRST = {'analysis': 'projection_sign_S6', 'site_index': 6, 'status': 'failed',
         'failure': {'stage': 'reading', 'category': 'unexpected_FileNotFoundError'}}
STATS = ('R2', 'R2_above_09', 'holdout_R2', 'interaction_rms', 'W')
ALIGN = re.compile(r'alignment_(raw|abstain)_[A-Za-z0-9_]{1,48}')
METRICS = ('L', 'K')
STATUS = ('complete', 'failed')
LABEL = re.compile(r'[a-z][a-z0-9_:]{0,63}|unexpected_[A-Za-z][A-Za-z0-9_]{0,39}')
STAGE = re.compile(r'[a-z][a-z0-9_]{0,31}')
REL = re.compile(r'[A-Za-z0-9_.\-]+(/[A-Za-z0-9_.\-]+)*')
UID = 1000090
DISK = 4 * 2 ** 30
ALLOWED = ('restricted/joint.json',) + tuple('restricted/' + s + '/seed.json' for s in SEEDS)
REASON = ('first read of 2026-12-22: joint.json extension.projection failed at stage reading with '
          'unexpected_FileNotFoundError; the registered addendum ' + ADD + ' (' + ADD_SHA + ') was not in the '
          'deployed code folder (code/FILES.json ' + CODE_FILES + '), and projection_sign_joint.wording() opens it')


class Hold(Exception):
    pass


STEPS = ('start', 'read', 'summary', 'code', 'copy', 'note', 'load', 'inputs', 'site', 'result', 'record', 'output')
STEP = ['start']


def step(name):
    STEP[0] = name


def need(ok, field):
    if not ok:
        raise Hold(field)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def canon(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=True, allow_nan=False,
                      separators=(',', ':')).encode('ascii')


def pin(x, field):
    need(type(x) is str and re.fullmatch('[a-f0-9]{64}', x) and int(x, 16) > 0, field)
    return x


def parse(b, field):
    def unique(pairs):
        obj = dict(pairs)
        need(len(obj) == len(pairs), field)
        return obj

    def stop(_):
        raise Hold(field)
    try:
        obj = json.loads(b.decode('utf8'), object_pairs_hook=unique, parse_constant=stop)
    except Exception:
        raise Hold(field) from None
    need(type(obj) is dict, field)
    return obj


def number(x, k):
    need(type(x) in (float, int) and -sys.float_info.max <= x <= sys.float_info.max and math.isfinite(x), k)
    return x


def count(x, k, limit=5858):
    need(type(x) is int and 0 <= x <= limit, k)
    return x


def optional(x, k):
    return None if x is None else number(x, k)


def band(x, k):
    if x is None:
        return None
    need(type(x) is list and len(x) == 2 and number(x[0], k) <= number(x[1], k), k)
    return [x[0], x[1]]


def text(x, k):
    if x is None:
        return None
    need(type(x) is str and 0 < len(x) <= 2000, k)
    return x


def label(x, k):
    need(type(x) is str and LABEL.fullmatch(x), k)
    return x


def failure(x, k):
    if x is None:
        return None
    need(type(x) is dict and set(x) == {'stage', 'category'}, k)
    need(type(x['stage']) is str and STAGE.fullmatch(x['stage']), k)
    return dict(stage=x['stage'], category=label(x['category'], k))


# ------------------------------------------------------------------------------------- identity (as statx.py)
def points(raw, expected):
    need(len(raw) == 1939 and sha(raw) == pin(expected, 'points24'), 'points24')
    p = parse(raw, 'points24')
    need(canon(p) == raw and set(p) == {s + '.' + k for s in GROUPS for k in FIELDS}, 'points24')
    for k in p:
        pin(p[k], k)
    return p


def views(doc, fp):
    need(doc.get('model') == 'DenseTNT' and doc.get('scope') == SCOPE and doc.get('status') == 'joint', 'identity')
    need(canon(doc.get('passing')) == canon(list(map(int, SEEDS))) and doc.get('n_passing') == 3 and
         len(doc['gates']) == 3 and all(g['pass'] is True for g in doc['gates']) and
         set(doc['per_seed']) == set(SEEDS), 'passing')
    for s in GROUPS:
        item = doc if s == 'joint' else doc['per_seed'][s]
        v = item.get('views', {}).get('F0-29')
        need(type(v) is dict, s + '.F0-29')
        for k in FIELDS:
            key = s + '.' + k
            cell = v.get(k)
            need(type(cell) is dict, key)
            x = number(cell.get('point'), key)
            token = ATTEMPT + '|F0-29|mm|' + key + '|' + float(x).hex()
            need(sha(token.encode('ascii')) == fp[key], key)


def seeds_of(read, j, cfg):
    need(type(j.get('receipts')) is dict and set(j['receipts']) == set(SEEDS), 'receipts')
    docs, digests = [], {}
    for i, s in enumerate(SEEDS):
        b = read('restricted/' + s + '/seed.json')
        digests[s] = sha(b)
        need(digests[s] == pin(j['receipts'][s], s + '.seed_sha256'), s + '.seed_sha256')
        doc = parse(b, s + '.seed')
        need(doc.get('model') == 'DenseTNT' and doc.get('scope') == 'T1' and type(doc.get('seed')) is int and
             doc['seed'] == int(s) and doc.get('binding') == cfg and type(doc.get('gate')) is dict and
             doc['gate'].get('pass') is True, s + '.identity')
        need(canon(doc['gate']) == canon(j['gates'][i]), 'gates.' + s)
        docs.append(doc)
    return docs, digests


# ------------------------------------------------------------------------------------- part two: summary fields
def cell(c, key):
    need(type(c) is dict and 'n' in c, key)
    n = count(c['n'], key)
    if set(c) == {'n'}:
        return {'n': n}
    need(n > 4 and {'n', 'mean', 'ci95', 'median', 'q25', 'q75'} <= set(c), key)
    return dict(n=n, mean=optional(c['mean'], key), ci95=band(c['ci95'], key), median=optional(c['median'], key),
                q25=optional(c['q25'], key), q75=optional(c['q75'], key))


def summary(doc, s):
    st = doc.get('summary')
    need(type(st) is dict, s + '.summary')
    keys = sorted(k for k in st if ALIGN.fullmatch(k))
    need(len(keys) <= 400, s + '.summary.alignment')
    out = {k: cell(st[k], s + '.summary.alignment') for k in keys}
    for k in STATS:
        out[k] = None if st.get(k) is None else cell(st[k], s + '.summary.' + k)
    return out


# ------------------------------------------------------------------------------------- host, files, code copy
def host():
    import pwd
    import socket
    need(__debug__ and sys.flags.isolated and sys.dont_write_bytecode and
         socket.gethostname() == 'newslab-server-241' and os.getuid() == os.geteuid() == UID and
         pwd.getpwuid(UID).pw_name == 'thsxw', 'host')


def interpreter():
    # The production interpreter of the T1 run and its numerical build (worker24 / dependencies24 pins).
    need(sys.executable == PY and sha(Path(PY).resolve(strict=True).read_bytes()) == PY_SHA, 'interpreter')
    need(os.environ.get('CUDA_VISIBLE_DEVICES') == '' and
         all(os.environ.get(k) == '1' for k in ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS')),
         'interpreter')
    import numpy
    p = Path(numpy.__file__).resolve()
    for rel, h in NUMPY.items():
        need(sha((p.parent / rel).read_bytes()) == h, 'numpy')
    return numpy.__version__


def disk_free(path):
    st = os.statvfs(path)
    return st.f_bavail * st.f_frsize


def directory(st, field='directory'):
    need(stat.S_ISDIR(st.st_mode) and st.st_uid == UID and stat.S_IMODE(st.st_mode) == 0o700, field)


def regular(st, field='file'):
    need(stat.S_ISREG(st.st_mode) and st.st_uid == UID and st.st_nlink == 1 and
         stat.S_IMODE(st.st_mode) == 0o600 and st.st_size > 0, field)
    return st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns


def owned(st, field):
    # worker24.digest(): a regular file of this user with one link (no mode rule for code files).
    need(stat.S_ISREG(st.st_mode) and st.st_uid == UID and st.st_nlink == 1, field)
    return st.st_size


def real(p, field):
    need(p.resolve(strict=True) == p, field)
    return p


class Reader:
    """Each allowed file once, by a path without links; metadata compared before and after the read."""

    def __init__(self, root):
        self.root = real(Path(root), 'directory')
        directory(self.root.lstat())
        self.seen, self.ids, self.stats = set(), set(), {}

    def __call__(self, rel):
        need(rel in ALLOWED and rel not in self.seen, 'path')
        self.seen.add(rel)
        p = self.root / rel
        q = p.parent
        while q != self.root:
            directory(real(q, 'directory').lstat())
            q = q.parent
        real(p, 'file')
        before = regular(p.lstat())
        need(before[:2] not in self.ids, 'file')
        self.ids.add(before[:2])
        need(before[2] <= 128 * 1024 * 1024, 'size')
        with open(p, 'rb') as src:
            need(regular(os.fstat(src.fileno())) == before, 'file')
            b = src.read(before[2] + 1)
        need(len(b) == before[2] and regular(p.lstat()) == before, 'file')
        self.stats[rel] = before
        return b


def listing(base, field):
    found = set()
    for d, dirs, files in os.walk(base):
        d = Path(d)
        real(d, field)
        for n in dirs:
            need(not (d / n).is_symlink(), field)
        for n in files:
            found.add((d / n).relative_to(base).as_posix())
    return found


def tree():
    # As worker24.verify_tree(BASE, u['code']) at the run: FILES.json digest, exact file set, every digest.
    base = real(Path(ROOT) / 'code', 'code')
    f = base / 'FILES.json'
    owned(real(f, 'code').lstat(), 'code')
    raw = f.read_bytes()
    need(sha(raw) == CODE_FILES, 'code')
    members = parse(raw, 'code')
    need(all(type(k) is str and REL.fullmatch(k) and '..' not in k.split('/') and type(v) is str
             for k, v in members.items()) and ADD not in members, 'code')
    need(listing(base, 'code') == set(members) | {'FILES.json'}, 'code')
    data = {'FILES.json': raw}
    for n, h in sorted(members.items()):
        p = real(base / n, 'code')
        size = owned(p.lstat(), 'code')
        b = p.read_bytes()
        need(len(b) == size and sha(b) == pin(h, 'code'), 'code')
        data[n] = b
    return data


def write(p, b):
    flags = (os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_CLOEXEC', 0) |
             getattr(os, 'O_BINARY', 0))
    fd = os.open(p, flags, 0o600)
    with os.fdopen(fd, 'wb') as w:
        need(w.write(b) == len(b), 'write')
        w.flush()
        os.fsync(w.fileno())
    need(p.read_bytes() == b, 'write')


def place(data, add):
    parent = real(Path(SUPP).parent, 'supp')
    need(parent == real(Path(ROOT).parent, 'supp') and parent.lstat().st_uid == UID, 'supp')
    need(disk_free(parent) >= DISK, 'disk')
    need(not os.path.lexists(SUPP), 'supp')
    os.mkdir(SUPP, 0o700)
    supp = real(Path(SUPP), 'supp')
    for sub in ('code', 'restricted'):
        os.mkdir(supp / sub, 0o700)
    files = dict(data)
    files[ADD] = add
    for n, b in sorted(files.items()):
        p = supp / 'code' / n
        p.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        write(p, b)
    need(listing(supp / 'code', 'copy') == set(files), 'copy')
    for n, b in files.items():
        need(sha((supp / 'code' / n).read_bytes()) == sha(b), 'copy')
    return supp


# ------------------------------------------------------------------------------------- part one: the joint reading
def load(supp):
    sys.path.insert(0, str(supp / 'code' / PROJ))
    import projected
    code = (supp / 'code').resolve()
    K = projected.PS.load_core()
    mods = [projected, projected.PS, projected.PJ, projected.PB, projected.C, projected.writers, K, K.ref, K.ref.C]
    for m in mods:
        need(code in Path(m.__file__).resolve().parents, 'imports')
    old = Path(ROOT, 'code').resolve()
    for m in list(sys.modules.values()):
        f = getattr(m, '__file__', None)
        if f:
            need(old not in Path(f).resolve().parents, 'imports')
    words = Path(os.path.dirname(os.path.dirname(os.path.abspath(projected.PJ.__file__)))) / \
        projected.PB.DOCS['addendum'][0]
    need(words == supp / 'code' / ADD and projected.PB.DOCS['addendum'][1] == ADD_SHA, 'addendum')
    return projected


def windows(d):
    # seed.json keeps the window list as census ([window, ok] in scoring order); the scenes rows, moved to
    # actions.jsonl by the registered writer, are exactly the ok windows in that order (align(), "joint windows").
    c = d.get('census')
    need(type(c) is list and 0 < len(c) <= 10 ** 6, 'roster')
    for x in c:
        need(type(x) is list and len(x) == 2 and type(x[0]) is str and 0 < len(x[0]) <= 256 and type(x[1]) is bool,
             'roster')
    return [w for w, ok in c if ok]


def inputs(P, docs):
    # The lines of projected.joint() before site(): roster, order digest, shared bootstrap record, passers.
    C = P.C
    need(tuple(d['seed'] for d in docs) == tuple(C.SEEDS), 'roster')
    ids = windows(docs[0])
    need(len(ids) > C.SUPPRESS_AT and len(set(ids)) == len(ids) and all(type(w) is str for w in ids), 'roster')
    for d in docs:
        need(d['model'] == 'DenseTNT' and canon(d['census']) == canon(docs[0]['census']) and windows(d) == ids,
             'roster')
        need(d['ordered_ids_sha256'] == C.ids_digest(ids), 'ordered_ids')
        need(canon(d['bootstrap']) == canon(docs[0]['bootstrap']), 'bootstrap')
    ps = {d['seed']: d for d in docs}
    passing = [s for s in C.SEEDS if ps[s]['gate']['pass'] is True]
    products = [dict(seed=d['seed'], donor_sha=d['donor_sha'], projection=d['projection']) for d in docs]
    return products, ids, passing


def interval(iv, name):
    key = 'result.intervals.' + name
    if iv is None:
        return None
    x = iv.get(name)
    if x is None:
        return None
    need(type(x) is dict, key)
    if x.get('suppressed_small_cell') is True:
        return {'suppressed': True}
    need({'valid', 'na', 'interval'} <= set(x), key)
    return dict(band=band(x['interval'], key), valid=count(x['valid'], key, 10 ** 7),
                na=count(x['na'], key, 10 ** 7))


def projection(p):
    # Fields of item 4 of the 19:06 list (sumx2.projection), read from the supplementary result.
    need(type(p) is dict, 'result')
    st = p.get('status')
    need(type(st) is str and st in STATUS, 'result.status')
    out = {'status': st}
    if st != 'complete':
        out['failure'] = failure(p.get('failure'), 'result.failure')
        a = p.get('analysis_status')
        out['analysis_status'] = None
        if a is not None:
            need(type(a) is dict and set(a) == set(SEEDS), 'result.analysis_status')
            out['analysis_status'] = {}
            for s in SEEDS:
                x = a[s]
                need(type(x) is dict and set(x) == {'status', 'category'} and x['status'] in STATUS,
                     'result.analysis_status')
                out['analysis_status'][s] = dict(status=x['status'], category=None if x['category'] is None else
                                                 label(x['category'], 'result.analysis_status'))
        return out
    site = p.get('site')
    need(type(site) is dict, 'result.site')
    mean = site.get('mean')
    iv = site.get('intervals')
    need(mean is None or type(mean.get('primary')) is dict, 'result.site')
    need(iv is None or type(iv) is dict, 'result.site')
    for name in METRICS:
        out[name] = dict(point=None if mean is None else optional(mean['primary'].get(name), 'result.mean.' + name),
                         band=interval(iv, name))
    seeds = p.get('seeds')
    need(type(seeds) is dict and set(seeds) == set(SEEDS), 'result.seeds')
    support = {}
    for s in SEEDS:
        x = seeds[s]
        need(type(x) is dict, 'result.seeds')
        if x.get('status') != 'interpreted':
            support[s] = None
            continue
        sup = x.get('support')
        need(type(sup) is dict, 'result.support.' + s)
        support[s] = dict(L=count(sup['primary_L'], 'result.support.' + s),
                          K=count(sup['primary_Kp'], 'result.support.' + s))
    out['support'] = support
    for k in ('sentence_B_clause', 'reading_text', 'reason'):
        out[k] = text(site.get(k), 'result.sentence')
    return out


def project(read, fp, cfg, add, binding, version):
    pin(cfg, 'config')
    need(sha(add) == ADD_SHA, 'addendum')
    step('read')
    j_raw = read('restricted/joint.json')
    j = parse(j_raw, 'joint')
    views(j, fp)
    e = j.get('extension')
    need(type(e) is dict and type(e.get('projection')) is dict, 'first_read')
    need(canon(e['projection']) == canon(FIRST), 'first_read')
    docs, digests = seeds_of(read, j, cfg)
    step('summary')
    stats = {s: summary(d, s) for s, d in zip(SEEDS, docs)}
    step('code')
    data = tree()
    step('copy')
    supp = place(data, add)
    step('note')
    record = dict(kind='supplementary joint reading of the projection-sign item, added after the first read',
                  attempt=ATTEMPT, extraction=ID, binding=binding, reason=REASON,
                  first_read=dict(file=ROOT + '/restricted/joint.json', sha256=sha(j_raw),
                                  extension_projection=FIRST),
                  inputs={s: dict(file=ROOT + '/restricted/' + s + '/seed.json', sha256=digests[s]) for s in SEEDS},
                  used='each seed.json: seed, donor_sha, projection; census windows with ok true (in order) as the '
                       'window list, checked equal across seeds and against ordered_ids_sha256; gate.pass',
                  previous=PREVIOUS,
                  code=dict(deployment=ROOT + '/code', files_json=CODE_FILES, copy=SUPP + '/code',
                            added=ADD, added_sha256=ADD_SHA, other_changes='none (byte copy, digests checked)'),
                  function=PROJ + '/projected.py: site(name, products, ids, passers), as projected.joint() calls it',
                  interpreter=PY, interpreter_sha256=PY_SHA, numpy=version, threads=1, cuda='none',
                  started_ns=time.time_ns())
    write(supp / 'restricted' / 'NOTE.json', canon(dict(record, state='started')))
    step('load')
    P = load(supp)
    step('inputs')
    products, ids, passing = inputs(P, docs)
    del docs
    step('site')
    result = P.site('DenseTNT', products, ids, passing)
    step('result')
    try:
        body = json.dumps(result, sort_keys=True, ensure_ascii=False, allow_nan=False,
                          separators=(',', ':')).encode('utf8')
    except Exception:
        raise Hold('result') from None
    write(supp / 'restricted' / 'joint_projection_supp.json', body)
    need(regular(Path(ROOT, 'restricted/joint.json').lstat()) == read.stats['restricted/joint.json'], 'first_read')
    record['first_read']['left_unchanged'] = True
    proj = projection(result)
    step('record')
    record.update(state='finished', ended_ns=time.time_ns(), windows=len(ids), passing=list(passing),
                  result=dict(file=SUPP + '/restricted/joint_projection_supp.json', sha256=sha(body),
                              status=proj['status']))
    rec = canon(record)
    write(supp / 'restricted' / 'RECORD.json', rec)
    return dict(projection=proj, summary=stats,
                record=dict(folder=SUPP, result_sha256=sha(body), record_sha256=sha(rec),
                            first_read_sha256=sha(j_raw), code_files=CODE_FILES, added_sha256=ADD_SHA))


def holds():
    """Every field this program can hold on (the PC receiver accepts no other)."""
    s = {'schema', 'host', 'interpreter', 'numpy', 'file', 'directory', 'path', 'size', 'identity', 'passing',
         'receipts', 'joint', 'points24', 'config', 'addendum', 'first_read', 'code', 'supp', 'disk', 'write', 'copy',
         'imports', 'roster', 'ordered_ids', 'bootstrap', 'result', 'result.status', 'result.failure',
         'result.analysis_status', 'result.site', 'result.seeds', 'result.sentence', 'output'}
    s.update('schema.' + x for x in STEPS)
    s.update('result.' + k + '.' + m for k in ('intervals', 'mean') for m in METRICS)
    for x in SEEDS:
        s.update({'gates.' + x, x + '.seed_sha256', x + '.seed', x + '.identity', x + '.summary',
                  x + '.summary.alignment', 'result.support.' + x})
        s.update(x + '.summary.' + k for k in STATS)
    for x in GROUPS:
        s.update(x + '.' + k for k in FIELDS + ('F0-29',))
    return s


def run(raw, expected, cfg, binding, add_hex):
    field = 'schema'
    try:
        add = bytes.fromhex(add_hex)
        fp = points(raw, expected)
        host()
        version = interpreter()
        read = Reader(ROOT)
        data = project(read, fp, cfg, add, binding, version)
        step('output')
        need(read.seen == set(ALLOWED), 'path')
        out = canon(dict(extraction=ID, attempt=ATTEMPT, binding=binding, groups=data))
        need(len(out) <= 262144, 'output')
    except Hold as e:
        field = e.args[0]
    except Exception:
        field = 'schema.' + STEP[0]
    else:
        sys.stdout.buffer.write(b'JOIN ' + out + b'\n')
        return 0
    sys.stdout.buffer.write(b'HOLD ' + field.encode('ascii') + b'\n')
    return 1

raise SystemExit(run(b'{"20261006.C_eval":"5265b84e6f3fce32d9c3cb95d7b02428c5378391958600be1fa0deefff369fcd","20261006.N6":"2ede6735926692139370fb22f12324e0970bb97c00381c6dffc081134464bc4d","20261006.S":"fcc7b4250495ddac3a16dc5dcbfb7ff9ebd115493d37bc0d6aefe4ddafeea1ef","20261006.W1":"bb69cbd8dcd3630cfb2e91f050e8a6613209c450e581c54796ce565e8ceaa9f9","20261006.W2":"e499765f45b7e65a48a75d2f176b5d623ce5d92366c25a5e9a756fde6b539b25","20261006.W4":"bdbb5812f6055d8feaf89a27d6805ca9d5ad8085ea130b94fe5cd2d27580118b","20261007.C_eval":"84435f928693cc0d30fe004168997e24ac609c81589b1350d638d66aaeb6a17a","20261007.N6":"c5099591b8ca44bdb26c0bf3c69826d2e53f144a34a27abbeb91e7366183eb11","20261007.S":"87e74dc54851039f5b9f8a5646b9fc48f664b6509bb7b39284e6066d8fafadc0","20261007.W1":"2d1ae930d5323d44bd9a5d7951cb6ac83c27a82a0f43ffcad8a80d20aef517ad","20261007.W2":"0d20cbbba26bd87d3ae663ae6592a64c4b60e457a1fea7b3fe8f5db3e12a3288","20261007.W4":"f477164cef2cb74e2d9e01296154c19b251de9522e1b00ae6b9fd5b5d2881a57","20261008.C_eval":"92b3981c5b9514016a206721a26aee6568ff8bc08537a14d89f8636e8283cc0e","20261008.N6":"0ad4d73fe1f7eb4d2ae10f7af283c81f7d45ce9590d05b7c8ea8c469105bbd9d","20261008.S":"f66ff675e284a55b47edfe4cbd7b30ccc7b80c82a6c191cd06499297306869db","20261008.W1":"aec25a51dbbc7052bd0e6cc3189e3ceadda7bdc977196db374e588ce572996c7","20261008.W2":"fcfbda4c3c61f73ee7839d369f266d02e8d1851fed31c4f6097db96c64a55aa1","20261008.W4":"365c51271a3a9930b1bd32d148ed5de52d8a2df2c7621a30ec16825e04d9a500","joint.C_eval":"55620888b6050ee3b63b76687631b82cb170cac030512027dc4f5f48c421ca13","joint.N6":"4dccfce86a30c151fafb3c4ac9195d2175333ea759fd31ebb5a547456f60ae9e","joint.S":"0f4832e1df31da8552e17743aa06439de53e8a9dbba6fcb1107c4fa1f2a6d320","joint.W1":"267c18ff9e1448b21617f94613a1d749f2401fb8ea29dedf761138999da6d48a","joint.W2":"ac5e6fbb5daa127291af83fdbd31d1400e6411647713e127b7868d592d313334","joint.W4":"361573ccdf97a97fa7ebbb6aaf1404f1a34beeb4f79bc7bdd0781fb2e229b443"}','2b6e2977d6e643e00db2a450920e2a8f3d61c82bb186ba15b28ba32c52871489','ac3b9dd9cece469186b69db9de65cc80fccdeea085e8baf12573ebc0e66c2226','fdc8bc6e7c75a5a5b5198be1d73be2db2821b2c8a0e516763ee09d4ee627a3d0','2320526567697374726174696f6e20616464656e64756d2076302e31302028667265657a652063616e6469646174652c206e6f742066726f7a656e293a207072652d72656769737465726564207265706c69636174696f6e206f6620616e206578706c6f7261746f72792066696e64696e67206f6e20746865207369676e206f662064656c6574696f6e20656666656374730a0a76302e3130207772697474656e20323032362d31312d32322031343a3434e2809331343a343720285554432b30383a3030292e204974206170706c69657320746f2076302e392028603436303061366532e280a660292074686520746872656520776f7264696e6720636f7272656374696f6e732061646f7074656420696e2060474154455f524542555454414c30335f5245504c592e6d64602061667465722074686520636865636b65722773207265706c7920746f2060524542555454414c5f30335f434845434b5f76305f382e6d64602e2076302e39206170706c6965642074686520636f7272656374696f6e73206f662060474154455f534349454e54494649435f434845434b5f76305f382e6d64602028736369656e746966696320636865636b2060434845434b5f76305f382e6d64602c205348412d323536206063303962333731316638303838363238386562373936616434636432303636346238653037336337626231613364303537373230373561346661663334663561602920746f2076302e382028603432623064366563e280a660292e2076302e35e2809376302e37206172652077697468647261776e2e0a0a76302e38206b656570732074686520736369656e746966696320636f726520616e64206d6f76657320696d706c656d656e746174696f6e2064657461696c20746f20616e20696d706c656d656e746174696f6e2073706563696669636174696f6e207468617420697320626f756e6420617420667265657a65202873656374696f6e2038292e204368616e676573206f66207375627374616e63653a0a2d207468652072656d61696e64657220626f756e6420616e642074686520626f756e642d636572746966696564207368617265204b202873656374696f6e73203020616e642033293b0a2d2074686520646f6e6f7220636f6d70617269736f6e206973207265706f727465642061732061206465736372697074697665207461626c6520656e747279206f6e6c792e0a0a54686520726561736f6e7320617265207265636f7264656420696e2060524554524f53504543544956455f323032362d31312d32325f7265766965775f64726976656e5f6465636973696f6e732e6d646020616e642060474154455f524542555454414c5f5245504c595f5245434845434b2e6d64602e0a0a2a2a42696e64696e6720636f6e646974696f6e732e2a2a205468697320616464656e64756d206265636f6d65732062696e64696e67206f6e6c79206166746572206120736369656e746966696320636865636b2c20746865206c656164277320617070726f76616c206f662069747320657861637420627974657320616e6420616e2065787465726e616c2074696d657374616d702e20556e74696c207468656e2c206e6f207472757468206f662053312c205332206f72205333206973207265616420666f72207468697320616e616c797369732e205334207573657320746865206e75506c616e20646576656c6f706d656e7420747275746820616c7265616479207265616420666f7220434c3437342e0a0a23232030204f726967696e2c206964656e74697469657320616e6420636c61696d0a0a2a2a5265736561726368207175657374696f6e207365727665642e2a2a204f7574736964652061206e6172726f772062616e64202873656374696f6e2030292c20746865207369676e206f6620612064656c6574696f6e277320656666656374206f6e20746865206572726f722069732066697865642062792074686520636f6d706f6e656e74206f66207468652070726564696374696f6e20736869667420616c6f6e6720746865207265616c6973656420667574757265206572726f7220646972656374696f6e3b20696e73696465207468652062616e6420746865206572726f72206d61676e69747564652063616e2061666665637420746865207369676e2e2054686973206f666665727320612067656f6d6574726963206163636f756e7420636f6e73697374656e74207769746820746865207072696f722066696e64696e6720746861742064656c6574696f6e20656666656374732077657265206d6f7265207072656469637461626c6520696e206d61676e6974756465207468616e20696e207369676e20284265796f6e642041636375726163792c205061726b20657420616c2e2c204e6575724950532032303236293a206f757473696465207468652062616e6420746865207369676e20646570656e6473206f6e20746865207265616c6973656420667574757265206572726f722e205468697320616464656e64756d206d6561737572657320686f77206f6674656e20746865207369676e20697320666978656420696e207468697320776179206174206e65772073697465732e20497420646f6573206e6f7420697473656c6620746573742077686574686572206465636973696f6e2d74696d6520696e707574732063616e207072656469637420746865206572726f7220646972656374696f6e2c206f722077686574686572206120706f6c6963792063616e207265616c6973652068696e647369676874206761696e733b2074686f7365207175657374696f6e7320617265206f757473696465207468697320616464656e64756d2e0a0a2a2a446973636f766572792e2a2a20434c343734206973206120706f73742d686f6320646573637269707469766520616e616c79736973206f6e20746865204175746f426f74206e75506c616e20646576656c6f706d656e742073657420287468726565207365656473292c2064657369676e65642061667465722072656c6174656420646576656c6f706d656e7420726573756c747320686164206265656e207365656e2e204974206973206578706c6f7261746f72792e0a0a2a2a5175616e7469746965732e2a2a20466f72206f6e6520616374696f6e2c20617420656163682073636f72696e67206672616d6520743a0a2d20655f74203d20626173656c696e6520626573742d6d6f6465206572726f72202870726564696374696f6e20e28892207472757468292c20696e206d65747265733b0a2d20ceb45f74203d20646973706c6163656d656e74206f662074686520616374696f6e27732062657374206d6f64652066726f6d2074686520626173656c696e652062657374206d6f64653b0a2d2044203d2031303030c2b76d65616e5f74287c655f747c20e28892207c655f74202b20ceb45f747c292c20696e206d6d3b0a2d2067203d20e2889231303030c2b76d65616e5f7420c3aa5f74c2b7ceb45f742c207769746820c3aa5f74203d20655f742f7c655f747c20287a65726f20696620655f74203d2030292e0a0a41742065616368206672616d652077697468206e6f6e2d7a65726f20626173656c696e65206572726f722c2074686520636f6e747269627574696f6e20746f2067206973207468652066697273742d6f72646572206368616e676520696e206761696e20616c6f6e672074686520646973706c6163656d656e742c20692e652e207468652066697273742d6f7264657220726564756374696f6e206f6620746865206572726f72206e6f726d2e2041742061206672616d652077697468207a65726f20626173656c696e65206572726f72207468617420636f6e747269627574696f6e2069732073657420746f207a65726f3b2073756368206672616d65732061726520636f756e746564202873656374696f6e2033292e0a0a2a2a4964656e7469747920616e6420626f756e642e2a2a20466f722065616368206672616d652c203020e289a4207c655f74202b20ceb45f747c20e28892207c655f747c20e2889220c3aa5f74c2b7ceb45f7420e289a420625f742c20776865726520625f74203d206d696e287cceb45f747cc2b22f28327c655f747c292c20327cceb45f747c292c20616e6420625f74203d20327cceb45f747c207768656e20655f74203d20302e0a2d20546865206c6f77657220626f756e6420666f6c6c6f77732066726f6d20636f6e766578697479206f6620746865206e6f726d2e0a2d2054686520757070657220626f756e6420666f6c6c6f77732066726f6d20636f6e636176697479206f66207468652073717561726520726f6f7420616e642066726f6d2074686520747269616e676c6520696e657175616c6974792e0a2d20417665726167696e67206f76657220746865206672616d657320616e64206d756c7469706c79696e6720627920313030302067697665732c20696e2065786163742061726974686d657469632c0a0a20202a2a6720e28892204220e289a4204420e289a420672a2a2c20776974682042203d2031303030c2b76d65616e5f7420625f742e0a0a2a2a436f6e73657175656e6365732e2a2a0a312e2044203e203020696d706c6965732067203e20302e2041677265656d656e74206f6e206761696e732069732067756172616e7465656420616e64206973206e6f742065766964656e63652e0a322e2067203c203020696d706c6965732044203c20302e0a332e2067203e204220696d706c6965732044203e20302e0a342e20546865207369676e206f662044206973207468657265666f72652063657274696669656420627920672065786365707420696e207468652062616e64203020e289a4206720e289a420422e204576657279206861726d66756c2064656c6574696f6e202844203c2030292077697468206720e289a52030206c69657320696e20746861742062616e642e0a0a2a2a5768617420697320746573746564206174206e65772073697465732e2a2a0a2d204c3a20616d6f6e67206861726d66756c2064656c6574696f6e73202844203c20e2889231206d6d292c2074686520736861726520776974682067203c20302e0a2d204b3a20616d6f6e672064656c6574696f6e732077697468207c447c203e2031206d6d2c207468652073686172652077686f7365207369676e206973206365727469666965642062792074686520626f756e64202867203c2030206f722067203e2042292e0a2d204120646573637269707469766520646f6e6f7220636f6d70617269736f6e2e0a0a2a2a446576656c6f706d656e742076616c7565732e2a2a0a2d204c5f73656564206c69657320696e205b302e393231352c20302e393233315d2c205b302e393135372c20302e393138365d20616e64205b302e393133302c20302e393135315d20666f722073656564732032303236313030362c20323032363130303720616e6420323032363130303820726573706563746976656c792e20546865736520617265206f7574776172642d726f756e64656420626f756e64732066726f6d207468652073746f72656420616767726567617465733b2065786163742076616c75657320636f6d6520617420616e63686f72207374657020322e0a2d204b20616e642074686520646f6e6f722076616c75657320617265206e6f742079657420636f6d70757465642e0a0a2a2a4e6f7420636c61696d65642e2a2a0a2d205468617420672069732061206465636973696f6e2d74696d6520707265646963746f7220286974207573657320746865207472757468292e0a2d20417070726f78696d617465206c696e65617269747920696e206d61676e69747564652e0a2d205468617420746865207075626c6973686564206d61676e697475646520726573756c7420697320726570726f64756365642e2054686520434c34373420706f6f6c65642053706561726d616e206f66207c447c20616761696e7374206d6f76656d656e742077617320302e3634352c20616761696e737420302e3832e28093302e383920696e207072696f7220776f726b2e20436f6d7061726162696c69747920646570656e6473206f6e20746865207075626c697368656420646566696e6974696f6e732e0a0a2a2a46726f7a656e20726567697374726174696f6e732e2a2a204e6f207265676973746572656420656c656d656e74206f6620616e792066726f7a656e20726567697374726174696f6e206368616e6765732e0a0a2323203120446566696e6974696f6e732028746865207265666572656e63652066696c657320676f7665726e290a0a7c2046696c65207c205348412d323536207c0a7c2d2d2d7c2d2d2d7c0a7c2060636c3437345f636f72652e707960207c20603539393863386665613663363332316330366437656262666537373564323834353864636238663664396338383464633837373866383465346537336139343560207c0a7c2060636c3437345f72756e2e707960207c20606563666662626133366366303030353830626635633634363134303763373236633935653238636137363564666665356662626534343164366264393864393960207c0a7c20607265706f72742e707960207c20603334323739666664653133636362353538613238366530376264306162663264636337376637326232373262386433303161633032633432666164656538343460207c0a7c2060636c3234305f636f72652e707960207c20603030646462663733363766393335633937626134333964326633366139613832333431363336616232393832613939633730343063633731393166376166343060207c0a0a312e202a2a506f70756c6174696f6e2e2a2a20546865207369746527732066726f7a656e20656c696769626c652077696e646f7773207769746820616c6c2066697273742033302073636f72696e67206672616d65732076616c69642e2053302069732074686520756e6971756520726f77207769746820616374696f6e207479706520302e2055736520746865206669727374203330206f7574707574206672616d657320616e64207468652066697273742074776f20636f6f7264696e617465732c20617320666c6f617436342e0a322e202a2a436f6f7264696e617465732e2a2a2054686520746172676574206167656e7427732068656164696e672d616c69676e6564206672616d652061742070726564696374696f6e2074696d652c2061732070726f647563656420627920656163682073697465277320706970656c696e652e2045616368207369746527732072656c65617365207265636f726420636f6e6669726d7320746869732e0a332e202a2a42657374206d6f64652c20442c20c3aa2c20672c207377697463682e2a2a20417320696e2060636c3437345f636f72652e626573745f6d6f64656020616e64206077696e646f775f6669656c647360202f206070726f6a65637460202860636c3437345f636f72652e70793a31312d31362c2031392d333860292e205468652070726f626162696c6974792077696e6e65722069732072657461696e6564206f6e20616e20657861637420414445207469653b206f746865727769736520746865206669727374206172676d696e20697320757365642e0a342e202a2a422e2a2a20417320696e2073656374696f6e20302c20636f6d70757465642066726f6d207468652073616d6520626173656c696e6520616e6420616374696f6e2062657374206d6f646573206173204420616e6420672e0a352e202a2a416374696f6e732e2a2a0a2020202d205072696d6172793a20726f777320776974682060615f74797065203d3d20316020696e20657665727920656c696769626c652077696e646f772e0a2020202d205468652077696e646f772063616e64696461746520636f756e74204c5f7720697320726561642061742060636c3437345f72756e2e70793a313338603b2069742069732064697374696e63742066726f6d2074686520737461746973746963204c2e0a362e202a2a436f6d70617269736f6e732e2a2a205469657220636f6d70617269736f6e732075736520657861637420726174696f6e616c2061726974686d65746963206f6e20696e746567657220636f756e74732e0a0a23232032205072696d6172792073746174697374696320616e642072656164696e67730a0a2a2a4c5f736565642e2a2a20416d6f6e67207072696d61727920616374696f6e7320287369782d6d6f64652c2064656c6574696f6e2920776974682044203c20e2889231206d6d2c2074686520636f756e7420776974682067203c20302c20646976696465642062792074686520636f756e74206f662074686f736520616374696f6e732e0a0a2a2a496e7465727072657461626c652073656564732e2a2a0a2d205332e2809353343a2074686520746872656520726567697374657265642073656564732e0a2d2053313a20617320696e2073656374696f6e20352e0a0a2a2a4c2e2a2a205468652061726974686d65746963206d65616e206f66204c5f73656564206f7665722074686520696e7465727072657461626c652073656564732e20496620616e7920696e7465727072657461626c65207365656420686173206e6f20616374696f6e20776974682044203c20e2889231206d6d2c204c206973204e412e20496e207468652073656e74656e6365732c20226d65616e206c6f73732d73696465207369676e2061677265656d656e7422206d65616e73204c20617320646566696e656420686572652e0a0a7c204c207c2052656164696e67207c0a7c2d2d2d7c2d2d2d7c0a7c204c20e289a520302e3830207c20436f6e6669726d65643a20666f72206d6f73742064656c6574696f6e73207468617420726169736520746865206572726f72206279206d6f7265207468616e2031206d6d2c207468652070726564696374696f6e20736869667420686173206120706f73697469766520636f6d706f6e656e7420616c6f6e67207468652077696e646f772773206f776e207265616c69736564206572726f7220646972656374696f6e2c20692e652e20746f206669727374206f72646572206974206d6f766573207468652070726564696374696f6e20667572746865722066726f6d20746865207472757468202867203c2030293b2067203c203020616c7761797320696d706c6965732074686174207468652064656c6574696f6e2072616973657320746865206572726f722e207c0a7c20302e353020e289a4204c203c20302e3830207c20506172746c7920636f6e6669726d65643b207468652076616c7565206973207265706f72746564207769746820746865207377697463686564202f206e6f742d73776974636865642073706c69742e207c0a7c204c203c20302e3530207c204e6f7420636f6e6669726d6564206174207468697320736974652e207c0a0a2a2a536565642072756c652e2a2a20496620616e7920696e7465727072657461626c6520736565642773204c5f73656564206c696573206f7574736964652074686520736974652773207469657220696e74657276616c2c207468652072656164696e67206361727269657320226f6e2061766572616765206163726f7373207365656473222c20616e642065616368207365656427732076616c7565206973207072696e7465642e0a0a2a2a4c696e65732e2a2a0a2d20546865206c696e6573206172652070726564696374696f6e732066726f6d2074686520646973636f7665727920646174612e205468657920636f72726573706f6e6420746f20434c34373427732070206c696e657320302e3930202f20302e373520696e20746865207265666572656e63652063617365206f66206120302e35206761696e20736861726520696e206561636820736565642c207468726f756768207468652077697468696e2d73656564206964656e7469747920705f69203d20715f69202b20283120e2889220715f6929c2b74c5f692e0a2d205468657920776572652073657420776974682074686520646576656c6f706d656e74204c202861626f757420302e3931e28093302e393229206b6e6f776e3b207468697320697320646973636c6f7365642e0a0a2a2a5265706f7274696e672e2a2a2053697465732061726520726561642073657061726174656c792c206e6576657220706f6f6c65642c20616e6420616c6c20617265207265706f727465642e0a0a23232033205365636f6e646172792073746174697374696373202870657220736565642c20616e64206d65616e73206f76657220696e7465727072657461626c65207365656473290a0a312e202a2a4b2c2074686520626f756e642d6365727469666965642073686172652e2a2a2050657220736565642c20616d6f6e67207072696d61727920616374696f6e732077697468207c447c203e2031206d6d2c2074686520736861726520776974682067203c2030206f722067203e20422e204b20697320746865206d65616e206f6620746865736520736861726573206f7665722074686520696e7465727072657461626c652073656564733b2053312077697468206f6e6520706173736572207265706f7274732074686520736565642076616c7565206f6e6c792e20416c736f207265706f727465643a0a2020202d2074686520636f756e7420696e207468652062616e64203020e289a4206720e289a4204220616e642074686520646973747269627574696f6e206f6620442074686572653b0a2020202d2074686520636f756e7420776974682067203d20303b0a2020202d2070657220736565642c20616d6f6e672077696e646f777320636f6e747269627574696e67206174206c65617374206f6e65207072696d61727920616374696f6e2077697468207c447c203e2031206d6d2c20746865206e756d626572206f66202877696e646f772c2073636f72696e67206672616d652920706169727320776974682065786163746c79207a65726f20626173656c696e6520626573742d6d6f6465206572726f722e0a0a2020204b20686173206e6f206c696e652e0a322e202a2a702e2a2a20416d6f6e67207072696d61727920616374696f6e732077697468207c447c203e2031206d6d2c207468652073686172652077697468207369676e284429203d207369676e2867292e204974206973207072696e7465642077697468202261677265656d656e74206f6e206761696e732069732067756172616e74656564206279204420e289a420672220616e6420676976656e206e6f2074696572206e616d652e0a332e202a2a5377697463682073706c69742e2a2a204c20616e64204b2077697468696e20737769746368656420616e642077697468696e206e6f742d737769746368656420616374696f6e732028737769746368203d206368616e6765206f6620626573742d6d6f646520696e646578292e0a342e202a2a546f702d312076657273696f6e2e2a2a204c20616e64204b2077697468207468652070726f626162696c6974792077696e6e657220696e20706c616365206f66207468652062657374206d6f64652c207573696e672074686520533020546f702d31206572726f7220646972656374696f6e2e0a352e202a2a446f6e6f7220636f6d70617269736f6e20286465736372697074697665207461626c6520656e7472793b206e6f20637269746572696f6e20616e64206e6f206465646963617465642073656e74656e6365292e2a2a0a2020202d204f6e207072696d61727920616374696f6e732077697468207c447c203e2031206d6d2077686f73652077696e646f77206861732061206e6f6e2d656d70747920646f6e6f7220706f6f6c2c2074686520646f6e6f7220646972656374696f6e73207265706c61636520c3aa5f742e0a2020202d205265706f727465643a207468652074687265652d7369676e20746f74616c20766172696174696f6e2054565f646f6e6f72203d20c2bd20cea35f73207cce945f737c2c20776865726520ce945f73203d2072617465206f66207369676e207320616d6f6e67206761696e7320e28892207261746520616d6f6e67206c6f737365732c20746f67657468657220776974682074686520746872656520ce945f732e20546865206f776e2d646972656374696f6e2076616c7565732054565f6f776e20616e6420ce945f732c6f776e2061726520636f6d7075746564206f6e207468652073616d6520616374696f6e732e0a2020202d20466f72206f6e652070726f6a656374696f6e207369676e20756e64657220657175616c20636c617373207072696f72732c20746865206f7074696d616c2062616c616e636564206163637572616379206973202831202b205456292f322e0a2020202d20446f6e6f722072756c65732061726520696e2073656374696f6e20352e0a362e202a2a434c34373420636f6d70616e696f6e207461626c652e2a2a20546865206047726f75702e66696e69736860206f7574707574202860636c3437345f636f72652e70793a3131332d313234602920666f72207b746f70312c206d696e362c206669786564367d20c397207b64656c6574652c206c6567616c5f64656c6574652c207265706c6163657d2c20666f7220636f6e74696e75697479207769746820434c3437342e0a372e202a2a496e74657276616c732e2a2a204465736372697074697665203935252077696e646f772d636c757374657220626f6f7473747261702070657263656e74696c6520696e74657276616c7320666f72204c2c204b2c207020616e642054562c207769746820646f6e6f722064726177732068656c642066697865642e205468652070726f63656475726520697320666978656420696e2074686520696d706c656d656e746174696f6e2073706563696669636174696f6e2e20496e74657276616c73206368616e6765206e6f2072656164696e672e0a0a2323203420506c6163656d656e7420616e642073656e74656e6365730a0a2a2a5461626c652e2a2a2041207365706172617465206d61696e2d74657874207461626c652c20225072652d72656769737465726564207265706c69636174696f6e206f6620616e206578706c6f7261746f72792066696e64696e673a207369676e206f662064656c6574696f6e2065666665637473222c207769746820726f777320666f722074686520646576656c6f706d656e7420646973636f7665727920286578706c6f7261746f7279292c2053312c2053322c20533320616e642053342e20457665727920726f77206973207072696e7465642c20776861746576657220697473206f7574636f6d652e204974206973206e6f74206d657267656420776974682074686520706f6c6963792d656e64706f696e74207461626c65732e0a0a2a2a53656e74656e6365732e2a2a0a2d202a2a412028616c77617973293a2a2a20224f6e20746865204175746f426f7420646576656c6f706d656e742073657420776865726520746865207061747465726e2077617320646973636f76657265642c206d65616e206c6f73732d73696465207369676e2061677265656d656e7420776173204c203d207b76616c75657d2e220a2d202a2a422028533120616e642053322c20696e2074686174206f72646572293a2a2a20224174207b736974657d2c206d65616e206c6f73732d73696465207369676e2061677265656d656e74207b7265616368656420302e3830202f207265616368656420302e3530206275742066656c6c2062656c6f7720302e3830202f2066656c6c2062656c6f7720302e35307d20284c203d207b76616c75657d292e220a20202d20416464207468652073656564207175616c6966696572207768656e2074686520736565642072756c65206170706c6965732e0a20202d20416464207468652053312074776f2d6f662d7468726565206c6162656c2077686572652073656374696f6e20352072657175697265732069742e0a20202d20416e20756e617661696c61626c652073697465206973207772697474656e20617320224174207b736974657d2c207468652072656164696e6720697320756e617661696c61626c6520287b726561736f6e7d292e220a20202d204f6e6c7920696620626f746820533120616e64205332206861766520612072656164696e6720616e64206e656974686572207265616368657320302e38302c204220697320707265636564656420627920224e6f20636f6e6669726d61746f7279207369746520726561636865642074686520636f6e6669726d6174696f6e206c696e65204c20e289a520302e38302e220a2d202a2a432028616c77617973293a2a2a20224f6e207468652073616d652068656c642d6f7574207265636f7264696e67732061732053322c20746865207365636f6e64206172636869746563747572652067617665207b42277320636c6175736520666f726d20666f722053337d2e220a2d202a2a442028616c77617973293a2a2a2022412073616d652d73616d706c6520636865636b206f6e20746865207365636f6e64206172636869746563747572652c206f6e2074686520646576656c6f706d656e742077696e646f77732c2067617665207b42277320636c6175736520666f726d20666f722053347d3b206974206973206e6f7420616e20696e646570656e64656e74207265706c69636174696f6e2e220a2d202a2a4b20286561636820736974652077697468206120736974652076616c7565293a2a2a2022416d6f6e672064656c6574696f6e732077697468207c447c203e2031206d6d2c20746865206d65616e206163726f737320696e7465727072657461626c65207365656473206f6620746865206672616374696f6e2073617469736679696e672067203c2030206f722067203e204220776173204b203d207b76616c75657d2028736565642072616e6765207b6d696e7de280937b6d61787d292e2045697468657220636f6e646974696f6e2067756172616e746565732074686174204420616e6420672068617665207468652073616d65207369676e2e222053656374696f6e203527732074776f2d6f662d7468726565206c6162656c20616e642073696e676c652d7061737365722072756c65206170706c792e0a0a2a2a536d616c6c2063656c6c732e2a2a2056616c75657320636f766572656420627920612073697465277320736d616c6c2d63656c6c2072756c652061726520737570707265737365642c20616e6420646570656e64656e742073656e74656e63657320676976652074686520726561736f6e206f6e6c792e0a0a232320352053697465730a0a7c2023207c2053697465207c20537461747573207c0a7c2d2d2d7c2d2d2d7c2d2d2d7c0a7c205331207c204175746f426f742c20574f4d44206576616c756174696f6e207365742c2073656564732032303236313030362f30372f3038207c20436f6e6669726d61746f7279207c0a7c205332207c204175746f426f742c206e75506c616e2068656c642d6f7574207265636f7264696e67732c2065676f207c20436f6e6669726d61746f7279207c0a7c205333207c20576179666f726d65722c207468652073616d652068656c642d6f7574207265636f7264696e6773207c205365636f6e646172792028617263686974656374757265293b20533220616e6420533320746f67657468657220617265206f6e6520696e646570656e64656e742073616d706c65207c0a7c205334207c20576179666f726d65722c206e75506c616e20646576656c6f706d656e7420736574207c205072652d726567697374657265642073616d652d73616d706c6520636865636b3b206e6f7420616e20696e646570656e64656e74207265706c69636174696f6e207c0a0a2a2a53312073656564732e2a2a0a2d2054686520696e7465727072657461626c65207365656473206172652074686f7365207468617420706173732074686520686f73742075736162696c6974792067617465202860535045435f574f4d445f5245414445525f76305f332e6d64602c205348412d323536206036633932363831643437386638376466353734633731386336383838336333386231373662653631376166353366653038636364623836653634306536633132602c20726f772030303720616e64206c696e65203539292e204120676174652076616c7565206f66204e4120636f756e74732061732061206661696c2e0a2d2053697465206d65616e7320616e642072656164696e6773206578697374206f6e6c792077697468206174206c656173742074776f20706173736572732e0a2d20576974682065786163746c792074776f2c206576657279207461626c6520616e642073656e74656e63652073686f77696e6720636f6d62696e656420726573756c74732063617272696573202274776f206f66207468726565207265676973746572656420736565647320706173736564207468652075736162696c6974792067617465222e0a2d2057697468206f6e652c206f6e6c792074686174207365656427732076616c75657320617265207265706f7274656420616e64206e6f2072656164696e67206973206d6164652e0a2d204661696c656420736565647320617265207072696e746564206173202261726368697665642c206e6f7420696e746572707265746564222e0a0a2a2a533120636f6d7075746174696f6e2e2a2a0a2d2041206e657720686f6f6b206166746572206974656d20313220696e2074686520574f4d442072656164657220636f6d707574657320616c6c207175616e74697469657320696e73696465207468652073696e676c6520726561642070657220736565642c2066726f6d2074686520666f726d616c206c656467657220616e6420696e2d6d656d6f7279207472757468202860776f6d64722f736565645f6d61696e2e70793a3238352d323931602c2060776f6d64722f6974656d31322e70793a35342d353860292e0a2d20446f6e6f7220646972656374696f6e7320636f6d652066726f6d206974656d20313227732061637475616c206472617773202860776f6d64722f6974656d31322e70793a37312d37332c2038392d393160292e0a2d204f75747075747320617265207772697474656e206f6e6c79207468726f75676820726f77732061646465642062792061207265616465722073706563696669636174696f6e20616d656e646d656e742e0a0a2a2a53322e2a2a0a2d20436f6d707574656420696e73696465207468652073696e676c65206c6162656c206a6f696e206f66206048454c444f55545f524f554e44325f524547495354524154494f4e5f76315f305f46524f5a454e2e6d646020285348412d323536206037333933333234393162373538366461343236346364663566643666396331306537633032656138663937306334393730363431633232383364653736643837602c20c2a7312e35292c20616674657220706f6c6963792063686f6963657320617265207365616c65642e0a2d20526571756972657320612076657273696f6e656420616d656e646d656e74206f66207468617420726567697374726174696f6e2c20626f756e642061742037622c207768696368206164647320746865206e6565646564206c6564676572206669656c647320616e64206f7574707574732e0a0a2a2a53332c2053342e2a2a0a2d20412076657273696f6e6564207265766973696f6e206f662074686520576179666f726d657220706c616e2076312e3020285348412d32353620603430356635306164373665383531366337363938613165386334326634323231383037636634343831653034323265323732663962346565306639396136396560292062696e6473207468652073616d65206974656d732e0a2d2049742069732074696d652d7374616d706564206265666f726520746865206561726c696572206f663a20746865204175746f426f742068656c642d6f75742072657665616c2c20616e642074686520666972737420666f726d616c20576179666f726d6572206c6162656c2e0a0a2a2a446f6e6f722072756c652c206e75506c616e2073697465732e2a2a0a2d2060636c3234305f636f72652e73706565645f746965726020616e642060646f6e6f725f706f6f6c73603a2073616d6520737065656420746965722c20646966666572656e742076656869636c652d6461792c2072616e6b656420627920626173656c696e6520546f702d31206572726f722c20757020746f203230206e6561726573742e0a2d203230206472617773207065722077696e646f772062792060636c3234305f636f72652e73747265616d28736565645f6e6f2c206b29602e0a0a2a2a456d70747920706f6f6c732e2a2a0a2d20412077696e646f77207769746820616e20656d70747920706f6f6c206b6565707320616c6c2069747320616374696f6e7320696e204c2c204b20616e6420702c20616e6420636f6e7472696275746573206e6f7468696e6720746f2074686520646f6e6f7220656e7472792e0a2d20456d7074792d706f6f6c2077696e646f77732061726520636f756e74656420616e64207265706f727465642e2054686973207265706c616365732074686520657863657074696f6e2061742060636c3437345f72756e2e70793a3132392d313330602e0a0a2323203620446973636c6f7375726520286164646564206279207468697320616464656e64756d290a0a22576520666f756e6420746865207369676e207061747465726e20706f737420686f63206f6e204175746f426f74206e75506c616e20646576656c6f706d656e742077696e646f77732e2054686520696e657175616c697479206720e28892204220e289a4204420e289a4206720686f6c647320627920636f6e737472756374696f6e3b2069742067756172616e746565732061677265656d656e74206f6e206761696e7320616e642063657274696669657320746865207369676e2077686572657665722067203c2030206f722067203e20422e205765207072652d7265676973746572656420746865206c6f73732d7369646520637269746572696f6e20666f722074686520574f4d44206576616c756174696f6e2073657420616e6420746865206e75506c616e2068656c642d6f7574207265636f7264696e67732e2054686520576179666f726d65722068656c642d6f757420616e616c797369732075736573207468652073616d65207265636f7264696e6773206173204175746f426f742c20616e642074686520576179666f726d657220646576656c6f706d656e7420636865636b207265757365732074686520646973636f766572792073616d706c652e204265666f726520726567697374726174696f6e207765206b6e657720617070726f78696d61746520646576656c6f706d656e742072616e676573206f662074686520646f6e6f7220706f7369746976652d7261746520646966666572656e6365202861626f757420302e303034e28093302e3034352c20617373756d696e67206e6f2065786163742d7a65726f2070726f6a656374696f6e73292e20576520636f6e7369646572656420636f6e76657274696e6720616e206561726c69657220302e30352061677265656d656e7420746f6c6572616e636520696e746f206120302e313020746f6c6572616e6365206f6e207468617420646966666572656e63652c20616e64207265676973746572656420696e7374656164206120646573637269707469766520646f6e6f7220636f6d70617269736f6e20776974686f75742061207468726573686f6c642e20446576656c6f706d656e742076616c75657320617265206e6f7420636f756e746564206173206120746573742e220a0a23232037204469736369706c696e6520666f722074727574682072656164730a0a312e202a2a5265666572656e63652076616c7565732e2a2a2052656164206279207363726970742066726f6d20686173682d626f756e642066696c657320616e64206c6f676765643b206e6f6e652069732074797065642062792068616e642e0a322e202a2a416e63686f722073746570203120286265666f726520667265657a652c206e6f207472757468292e2a2a0a2020202d204f6e20746865204175746f426f74206e75506c616e20646576656c6f706d656e74206c65646765727320776974682060636c3437345f72756e2e7079602773206472792074727574682c20746865206e6577206d6f64756c6520726570726f64756365732074686520434c34373420616767726567617465732065786163746c792e0a2020202d204f6e2073796e746865746963207472616a6563746f726965732c206576657279206e65772073746174697374696320657175616c732069747320616e616c797469632076616c75652c20696e636c7564696e67206720e28892204220e289a4204420e289a420672e0a332e202a2a416e63686f72207374657020322028616674657220667265657a652c206265666f726520616e7920736974652072656164292e2a2a20546872656520646576656c6f706d656e742d74727574682061636365737365732c206f6e652070657220736565642c20617070726f76656420323032362d31312d32322031323a333120616e64206c6f676765642e0a2020202d202a2a434c34373420616767726567617465732e2a2a206073656564732e3c733e2e6d657472696373602c2060736565645f6d65616e6020616e6420607072696d6172796020657175616c2060524553554c54535f434c3437342e6a736f6e6020285348412d32353620603466613931376665303532336134663933373439636131356237373666666630663534363737376539323535396563633234333164383365633665323762613160292e0a2020202d202a2a496e746567657220636865636b206f66204c2e2a2a2052656164204e2c206820616e64204d2066726f6d206073656564732e3c733e2e6d6574726963732e6d696e362e64656c6574652e7369676e2e312e616c6c603b207365742048203d20726f756e64284ec2b7682920616e642042e28280203d20726f756e64284ec2b74d292e20526571756972653a0a20202020202d20746865206f62736572766564206761696e20636f756e74205020e28888207b42e282802c204e20e288922042e282807d3b0a20202020202d206c6f73732068697473203d204820e2889220503b0a20202020202d204c5f73656564203d20284820e288922050292f284e20e288922050292e0a2020202d202a2a426f756e6420636865636b2e2a2a204e6f20616374696f6e2076696f6c61746573206720e28892204220e289a4204420e289a420672c206265796f6e64206120666c6f6174696e672d706f696e7420746f6c6572616e636520666978656420696e2074686520696d706c656d656e746174696f6e2073706563696669636174696f6e2e0a2020202d2054686520646576656c6f706d656e7420726f772069732066696c6c65642066726f6d2074686573652076616c7565732e0a2020202d20416e79206661696c75726520626c6f636b7320616c6c20736974652072656164732070656e64696e6720612072756c696e672e0a342e202a2a53696e676c6520726561642e2a2a204f6e6520617574686f72697a6564206c6162656c2061636365737320706572207369746520616e6420736565642e2041206661696c757265206f66207468697320616464656e64756d277320636f6d7075746174696f6e20646f6573206e6f742073746f702074686520686f73742773207265676973746572656420656e64706f696e74732e205468657265206973206e6f2072652d7265616420776974686f757420612072756c696e672e0a352e202a2a496d706c656d656e746174696f6e2073706563696669636174696f6e2e2a2a2054686520696d706c656d656e746174696f6e2073706563696669636174696f6e20616e6420746865206d6f64756c6520636f64652061726520686173682d626f756e6420617420667265657a652e204578656375746f727320666f6c6c6f7720636865636b206469736369706c696e6520763120286044495350415443485f434845434b5f4449534349504c494e455f76312e6d64602c205348412d32353620606364623937353064393765303036393131333933346133393362633364303364653465363631643332666537366432396534336264623462313738323239323460292e0a0a23232038204e6f742076657269666965640a0a2d205468652068656c642d6f757420616e6420576179666f726d6572206c6564676572732e0a2d205468652068656c642d6f75742072656164657220656e74727920706f696e742e0a2d20457861637420646576656c6f706d656e74204c2c204b20616e6420646f6e6f722076616c7565732028636f6d707574656420617420616e63686f7220737465702032292e0a2d20546865207075626c6973686564206d6f76656d656e7420646566696e6974696f6e2e0a'))
PY
