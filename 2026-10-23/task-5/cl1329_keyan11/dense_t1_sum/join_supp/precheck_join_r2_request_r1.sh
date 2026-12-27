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


def pre():
    try:
        host()
        version = interpreter()
        root = real(Path(ROOT), 'directory')
        directory(root.lstat())
        for rel in ('restricted',) + tuple('restricted/' + s for s in SEEDS):
            directory(real(root / rel, 'directory').lstat())
        for rel in ALLOWED:
            regular(real(root / rel, 'file').lstat())
        data = tree()
        parent = real(Path(SUPP).parent, 'supp')
        need(parent == real(Path(ROOT).parent, 'supp') and parent.lstat().st_uid == UID, 'supp')
        out = dict(numpy=version, code_files=len(data) - 1,
                   code_bytes=sum(len(b) for k, b in data.items() if k != 'FILES.json'),
                   free_gib=disk_free(parent) // 2 ** 30, supp_absent=not os.path.lexists(SUPP),
                   addendum_absent=not os.path.lexists(os.path.join(ROOT, 'code', ADD)))
        prev = real(Path(PREVIOUS['folder']), 'supp')
        names = sorted(listing(prev, 'supp'))
        out['previous_files'] = len(names)
        out['previous_code'] = sum(1 for n in names if n.startswith('code/'))
        out['previous_other'] = [[n, (prev / n).lstat().st_size] for n in names if not n.startswith('code/')]
    except Hold as e:
        sys.stdout.buffer.write(b'HOLD ' + e.args[0].encode('ascii') + b'\n')
        return 1
    sys.stdout.buffer.write(b'PRE ' + canon(out) + b'\n')
    return 0


raise SystemExit(pre())
PY
