"""CL436 supplement 10, test library: comparisons and the closed-field schema. Imports neither the reader nor numpy.

compare_runs: the exceptions of test 4 are fixed here (stop report 10B section 4, approved by supplement 10C item 4):
  run/STATUS.json                    per seed: time, products_sha256
  run/ACCESS_<seed>.jsonl            time
  seed/<seed>/INPUT_STATUS.json      seconds
  joint/DONE                         the time string
  SHA256SUMS.txt of seed and joint   the digest on the INPUT_STATUS.json line; lines of the S1 files that are declared
Everything else is compared byte for byte.
"""
import hashlib
import json
import os
import re
import struct
import sys

SEEDS = (20261006, 20261007, 20261008)
SEED_RX = '2026100[678]'
S1_RX = re.compile(r'(seed/%s|joint)/PROJECTION_SIGN(_FAILURE)?\.json' % SEED_RX)
DONE_RX = re.compile(rb'done \d{4}-\d\d-\d\dT\d\d:\d\d:\d\d[+-]\d\d:\d\d\n')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1 << 22), b''):
            h.update(block)
    return h.hexdigest()


def jload(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def encode(doc):
    """The reader's JSON product format."""
    return (json.dumps(doc, sort_keys=True, indent=1, ensure_ascii=False, allow_nan=False) + '\n').encode('utf-8')


def round_trip(doc):
    return json.loads(json.dumps(doc, ensure_ascii=False, allow_nan=False))


def ids_digest(ids):
    return sha(json.dumps(list(ids), ensure_ascii=False, separators=(',', ':')).encode('utf-8'))


def donor_digest(ids, draws):
    """Own encoder: per window, length and bytes of the ID, then count and int64 indices, all little-endian."""
    parts = []
    for w, d in zip(ids, draws):
        b = w.encode('utf-8')
        parts.append(struct.pack('<Q', len(b)) + b + struct.pack('<Q', len(d)))
        parts.append(struct.pack('<%dq' % len(d), *[int(x) for x in d]))
    return sha(b''.join(parts))


def s1_main(seed=None):
    return 'joint/PROJECTION_SIGN.json' if seed is None else 'seed/%d/PROJECTION_SIGN.json' % seed


S1_FOUR = frozenset([s1_main(s) for s in SEEDS] + [s1_main()])


def is_s1(rel):
    return bool(S1_RX.fullmatch(rel))


class Check:
    """Counts every comparison, prints every failure, and exits 1 if there is one."""

    def __init__(self, name):
        self.name, self.n, self.failed = name, 0, 0
        print('## %s' % name, flush=True)

    def ok(self, cond, what, detail=''):
        self.n += 1
        if not cond:
            self.failed += 1
        print('%s %s%s' % ('ok  ' if cond else 'FAIL', what, (' | %s' % (detail,)) if detail != '' else ''), flush=True)
        return bool(cond)

    def same(self, got, want, what):
        n, diffs = exact(got, want)
        return self.ok(not diffs, what, ('expected %s | actual %s' % (short(want), short(got))) if diffs else
                       'expected and actual %s' % short(want))

    def note(self, *what):
        print('note', *what, flush=True)

    def finish(self):
        print('## %s: compared %d, failed %d' % (self.name, self.n, self.failed), flush=True)
        sys.exit(1 if self.failed else 0)


def short(v, width=420):
    s = json.dumps(v, ensure_ascii=False, sort_keys=True, default=str)
    return s if len(s) <= width else s[:width] + '...'


def exact(got, want):
    """Key sets, list lengths, types and every scalar; floats by their eight bytes. Returns (scalars, differences)."""
    n, diffs = [0], []

    def walk(a, b, path):
        if type(a) is not type(b):
            n[0] += 1
            diffs.append('%s: type %s / %s' % (path, type(a).__name__, type(b).__name__))
        elif isinstance(a, dict):
            if not a and not b:
                n[0] += 1
            for k in sorted(set(a) | set(b)):
                if k not in a or k not in b:
                    n[0] += 1
                    diffs.append('%s/%s: key only in %s' % (path, k, 'expected' if k not in a else 'actual'))
                else:
                    walk(a[k], b[k], '%s/%s' % (path, k))
        elif isinstance(a, list):
            if len(a) != len(b):
                n[0] += 1
                diffs.append('%s: length %d / %d' % (path, len(a), len(b)))
                return
            if not a:
                n[0] += 1
            for i, (x, y) in enumerate(zip(a, b)):
                walk(x, y, '%s[%d]' % (path, i))
        else:
            n[0] += 1
            same = struct.pack('<d', a) == struct.pack('<d', b) if isinstance(a, float) else a == b
            if not same:
                diffs.append('%s: %r / %r' % (path, a, b))
    walk(got, want, '')
    return n[0], diffs


# ------------------------------------------------------------------------------------------------ closed field list
class Schema:
    """Section 2.1 of amendment 01 revision 2, parsed from the amendment's own text."""

    def __init__(self, amendment_text):
        block = amendment_text.split('```fields\n')
        if len(block) != 2:
            raise ValueError('fields block')
        groups, files, cur = {}, [], None
        for line in block[1].split('\n```')[0].split('\n'):
            line = line.strip()
            if not line:
                continue
            m = re.fullmatch(r'\[(group|file) (.+)\]', line)
            if m:
                cur = []
                if m.group(1) == 'group':
                    groups[m.group(2)] = cur
                else:
                    files.append((m.group(2), cur))
            else:
                cur.append(line)
        g = {k: '(?:%s)' % '|'.join(self._rx(x, {}) for x in v) for k, v in groups.items()}
        self.files = [(re.compile(self._rx(name, {})), [re.compile(self._rx(x, g)) for x in lines])
                      for name, lines in files]
        self.n_patterns = sum(len(x[1]) for x in self.files)

    @staticmethod
    def _rx(line, groups):
        out = []
        for tok in re.split(r'(\{[^}]*\}|<seed>|<cell>|@[a-z_0-9]+)', line):
            if tok == '<seed>':
                out.append(SEED_RX)
            elif tok == '<cell>':
                out.append('.+')
            elif tok.startswith('@'):
                out.append(groups[tok[1:]])
            elif tok.startswith('{'):
                out.append('(?:%s)' % '|'.join(re.escape(x) for x in tok[1:-1].split(',')))
            else:
                out.append(re.escape(tok))
        return ''.join(out)

    def check(self, rel, doc, ids=()):
        """(paths checked, issues): every path is listed; no identifier; no list that could be keyed by window or action."""
        allowed = [pats for rx, pats in self.files if rx.fullmatch(rel)]
        if len(allowed) != 1:
            return 0, ['file not listed: ' + rel]
        ids, n, issues = set(ids), [0], []

        def scalars_only(v):
            return all(scalars_only(x) if isinstance(x, list) else not isinstance(x, dict) for x in v)

        def strings(v):
            if isinstance(v, str):
                yield v
            elif isinstance(v, list):
                for x in v:
                    for s in strings(x):
                        yield s

        def walk(v, path):
            if isinstance(v, dict) and v:
                for k, x in v.items():
                    if k in ids:
                        issues.append('identifier as key under ' + path)
                    walk(x, '%s/%s' % (path, k) if path else k)
                return
            n[0] += 1
            if not any(p.fullmatch(path) for p in allowed[0]):
                issues.append('path not listed: ' + path)
            if any(s in ids for s in strings(v)):
                issues.append('identifier as value: ' + path)
            if isinstance(v, list):
                if not scalars_only(v):
                    issues.append('object inside a list: ' + path)
                if path == 'replicates':
                    if len(v) != 1000 or any(not isinstance(r, list) or len(r) != 5 for r in v):
                        issues.append('replicates are not 1000 x 5')
                elif path == 'site/suppressed':
                    if not all(isinstance(x, str) for x in v):
                        issues.append('site/suppressed holds a non-label')
                elif len(v) > 3 or any(isinstance(x, list) for x in v):
                    issues.append('long or nested list: ' + path)
        walk(doc, '')
        return n[0], issues


# ------------------------------------------------------------------------------------------------ run trees
def load_tree(root):
    out = {}
    for d, _, files in os.walk(root):
        for name in files:
            p = os.path.join(d, name)
            with open(p, 'rb') as f:
                out[os.path.relpath(p, root).replace(os.sep, '/')] = f.read()
    return out


def manifest_lines(data):
    return [line.split(None, 1) for line in data.decode('utf-8').splitlines() if line.strip()]


def verify_manifests(tree):
    """(entries recomputed, issues) for every seed, pair and joint manifest, and the status record's manifest digests."""
    n, issues = 0, []
    for rel, data in sorted(tree.items()):
        if not rel.endswith('/SHA256SUMS.txt'):
            continue
        base = rel[:-len('SHA256SUMS.txt')] if rel.startswith('pair/') else ''
        for h, name in manifest_lines(data):
            n += 1
            target = base + name.strip()
            if target not in tree or sha(tree[target]) != h:
                issues.append('%s: %s' % (rel, name.strip()))
    if 'run/STATUS.json' in tree:
        for s, e in json.loads(tree['run/STATUS.json'].decode('utf-8')).get('seeds', {}).items():
            if e.get('products_sha256'):
                n += 1
                mp = 'seed/%s/SHA256SUMS.txt' % s
                if mp not in tree or sha(tree[mp]) != e['products_sha256']:
                    issues.append('status record: seed %s manifest' % s)
    return n, issues


def compare_runs(base, other, expect_added=frozenset(), strip_s1=False):
    """`base` is the baseline. expect_added: files that must be exactly the added ones. strip_s1: S1 files and their
    manifest lines are left out on both sides (fault-injection runs, whose S1 files are judged separately)."""
    if strip_s1:
        keep_a, keep_b = [{k: v for k, v in t.items() if not is_s1(k)} for t in (base, other)]
    else:
        keep_a, keep_b = base, other
    res = {'files': 0, 'byte_equal': 0, 'equal_under_exception': [], 'fields_that_differed': [], 'diffs': []}
    added, missing = set(keep_b) - set(keep_a), set(keep_a) - set(keep_b)
    for k in sorted(added ^ set(expect_added)):
        res['diffs'].append(('added file not declared: ' if k in added else 'declared file not added: ') + k)
    for k in sorted(missing):
        res['diffs'].append('missing file: ' + k)
    for rel in sorted(set(keep_a) & set(keep_b)):
        res['files'] += 1
        a, b = keep_a[rel], keep_b[rel]
        if a == b:
            res['byte_equal'] += 1
            continue
        good, fields = _equal_under_exception(rel, a, b, set(expect_added), strip_s1)
        if good:
            res['equal_under_exception'].append(rel)
            res['fields_that_differed'] += ['%s: %s' % (rel, x) for x in fields]
        else:
            res['diffs'].append('content: ' + rel)
    return res


def _equal_under_exception(rel, a, b, declared, strip_s1):
    """Put the baseline's value into the excepted fields of the other file; the bytes must then be the baseline's."""
    try:
        changed = []
        if rel == 'run/STATUS.json':
            da, db = json.loads(a.decode('utf-8')), json.loads(b.decode('utf-8'))
            for s, e in db.get('seeds', {}).items():
                ea = da.get('seeds', {}).get(s, {})
                for k in ('time', 'products_sha256'):
                    if k in e and k in ea and e[k] != ea[k]:
                        e[k] = ea[k]
                        changed.append('%s.%s' % (s, k))
            return encode(db) == a, changed
        if re.fullmatch(r'run/ACCESS_%s\.jsonl' % SEED_RX, rel):
            la, lb = a.decode('utf-8').splitlines(), b.decode('utf-8').splitlines()
            if len(la) != len(lb):
                return False, []
            out = []
            for x, y in zip(la, lb):
                dx, dy = json.loads(x), json.loads(y)
                if 'time' in dx and 'time' in dy and dx['time'] != dy['time']:
                    dy['time'] = dx['time']
                    changed.append('time')
                out.append(json.dumps(dy, sort_keys=True) + '\n')
            return ''.join(out).encode('utf-8') == a, changed
        if re.fullmatch(r'seed/%s/INPUT_STATUS\.json' % SEED_RX, rel):
            da, db = json.loads(a.decode('utf-8')), json.loads(b.decode('utf-8'))
            if 'seconds' in da and 'seconds' in db and da['seconds'] != db['seconds']:
                db['seconds'] = da['seconds']
                changed.append('seconds')
            return encode(db) == a, changed
        if rel == 'joint/DONE':
            return bool(DONE_RX.fullmatch(a) and DONE_RX.fullmatch(b)), ['time']
        m = re.fullmatch(r'seed/(%s)/SHA256SUMS\.txt' % SEED_RX, rel)
        if m or rel == 'joint/SHA256SUMS.txt':
            own = 'seed/%s/INPUT_STATUS.json' % m.group(1) if m else None

            def lines(data, side):
                out = []
                for line in data.decode('utf-8').split('\n'):
                    parts = line.split('  ', 1)
                    name = parts[1] if len(parts) == 2 else None
                    if name is not None and is_s1(name) and (strip_s1 or (side == 'other' and name in declared)):
                        changed.append('line ' + name)
                        continue
                    if own and name == own and re.fullmatch('[0-9a-f]{64}', parts[0]):
                        line = '*  ' + name
                    out.append(line)
                return out
            la, lb = lines(a, 'base'), lines(b, 'other')
            return la == lb, sorted(set(changed)) + (['INPUT_STATUS.json line'] if own else [])
        return False, []
    except (ValueError, AttributeError, TypeError, KeyError):
        return False, []


# ------------------------------------------------------------------------------------------------ call counters
def check_counts(rec, step, first_seed=False):
    """Issues in one entry_counted record. Analysis scopes: no counted call and no foreign file; host: positive control."""
    issues = []
    counts, opened = rec.get('counts') or {}, rec.get('opened') or {}
    scopes = ('prepare', 'run') if step != 'joint' else ('joint',)
    if set(counts) != set(scopes) | {'host'}:
        issues.append('scopes %s' % sorted(counts))
    for scope in scopes:
        if counts.get(scope) != {'analysis_calls': 1}:
            issues.append('%s: counted calls %r' % (scope, counts.get(scope)))
    for scope, o in opened.items():
        if scope not in scopes or o.get('other'):
            issues.append('%s: foreign files %r' % (scope, o.get('other', [])[:3]))
    host = counts.get('host') or {}
    if step != 'joint':
        need = ['provider:select_provider', 'provider:construct', 'provider:consume_attempt', 'truth_entry:scan',
                'truth_entry:annotations', 'truth_entry:standin_file_open', 'cache_build:Cache', 'cache_build:Cache.load',
                'cache_build:prepare_mapping', 'selection:donor_pools'] + (['cache_build:build_matrix'] if first_seed else [])
    else:
        need = ['cache_build:build_matrix']
        for k in host:
            if k.startswith(('provider:', 'truth_entry:')):
                issues.append('joint host made %s' % k)
    for k in need:
        if not host.get(k):
            issues.append('positive control absent: %s' % k)
    return issues


def check_s1_run(tree, rcs, schema, ids):
    """Supplement 10B item 1 for a run without an injected fault. rcs: {step: rc}. Returns (paths checked, issues)."""
    n, issues = 0, []
    for rel in sorted(tree):
        if rel.endswith('_FAILURE.json'):
            issues.append('failure file: ' + rel)
    for step, rc in rcs.items():
        if rc != 0:
            issues.append('rc %s of %s' % (rc, step))
    for s in SEEDS + (None,):
        rel = s1_main(s)
        mp = 'joint/SHA256SUMS.txt' if s is None else 'seed/%d/SHA256SUMS.txt' % s
        if rel not in tree:
            issues.append('not written: ' + rel)
            continue
        doc = json.loads(tree[rel].decode('utf-8'))
        if doc.get('status') != 'complete':
            issues.append('status %r: %s' % (doc.get('status'), rel))
        if s is not None:
            ds = doc.get('donor_sequence') or {}
            if ds.get('equal') is not True or not ds.get('item12_sha256') or ds['item12_sha256'] != ds.get('hook_sha256'):
                issues.append('donor digests: ' + rel)
        if mp not in tree or rel not in [x[1].strip() for x in manifest_lines(tree[mp])]:
            issues.append('not in its manifest: ' + rel)
        k, bad = schema.check(rel, doc, ids)
        n += k
        issues += ['%s: %s' % (rel, x) for x in bad]
    return n, issues
