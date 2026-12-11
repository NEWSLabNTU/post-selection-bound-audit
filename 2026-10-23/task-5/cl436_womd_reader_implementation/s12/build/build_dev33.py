"""CL436 supplement 12: derive candidate dev33 from dev32.tar (92854668...) with the six changes of its section 3.

  1 B1  womdr/projection_sign.py        a distribution's n is suppressed with its cell
  2 B2  womdr/projection_sign_joint.py  a site leaf whose cell is marked for an averaged seed is null
  3 A1  womdr/item12.py                 the three places that record the donor draws each have their own guard
  4 D1  womdr/projection_sign_joint.py  the category of a seed that left only the failure record
  5 D2  womdr/writers.py                the cross-seed failure file allows G and K only
  6     amendment revision 3; the comment in writers.py and the docstring of projection_bindings.py (report 10, item L)
  and the digests that follow from them in womdr/projection_bindings.py.

Everything is validated in memory, then written exclusively. dev32 is only read and is verified before and after.
"""
import ast
import difflib
import hashlib
import io
import pathlib
import sys
import tarfile

S12 = pathlib.Path(__file__).resolve().parents[1]
R = S12.parent
OLD = R / 's10/stage'
S = S12 / 'stage'
DEV32 = '9285466893a08a1bd3680a9258e957719e0c49a61aed482eb5717f729601ea3b'
DEV29 = 'c38b1237faa42c33ffea3220a83e316cbb785588707a8532c385d0704d5413bc'
H, J = 'womdr/projection_sign.py', 'womdr/projection_sign_joint.py'
B, I, W = 'womdr/projection_bindings.py', 'womdr/item12.py', 'womdr/writers.py'
G = 'governing/projection_sign/'
A2 = 'SPEC_WOMD_READER_v0_3_AMENDMENT_01_r2_projection_sign.md'
A3 = 'SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md'
A2_SHA = '322b14268f0fb9000ed6c40614139d93f0b038d11310d21ef038bd59b1b0983c'
# definitions whose source must stay byte for byte: the computation and every publication step outside items 1 and 2
SAME = {H: ('category_of', 'load_core', '_blank', 'hide', 'withhold', 'Support', 'publish_companion', 'publish_intervals',
            'compute', 'ProjectionSignHook'),
        J: ('_one', 'wording', 'run'),
        W: ('suppress', 'addendum_cell', '_clean', '_check_fields', 'Writer', 'stop_record')}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


def members(blob):
    with tarfile.open(fileobj=io.BytesIO(blob)) as t:
        return {m.name: t.extractfile(m).read() for m in t.getmembers() if m.isfile()}


def verify_dev32():
    blob = (OLD / 'dev32.tar').read_bytes()
    need(sha(blob) == DEV32, 'dev32.tar digest')
    got = members(blob)
    lines = (OLD / 'dev32.tar.sha256').read_text(encoding='utf-8').splitlines()[1:]
    listed = {line[66:]: line[:64] for line in lines}
    need(listed == {k: sha(v) for k, v in got.items()}, 'dev32 digest list')
    tree = {p.relative_to(OLD / 'dev32').as_posix(): sha(p.read_bytes()) for p in (OLD / 'dev32').rglob('*') if p.is_file()}
    need(tree == listed, 'dev32 tree differs from its tar')
    return got


OUT = [S / n for n in ('dev33', 'dev33.tar', 'dev33.tar.sha256', 'dev33_vs_dev32.diff', 'dev33_vs_dev29.diff')]
SRC = S12 / 'src' / A3
need(not any(p.exists() for p in OUT + [SRC]), 'an output exists')
d32 = verify_dev32()
print('dev32 before: tar, list and tree agree on', len(d32), 'members')
need(sha(d32[G + A2]) == A2_SHA, 'amendment revision 2 digest')
new = dict(d32)
new[G + A3] = new.pop(G + A2)


def sub(rel, a, b):
    text = new[rel].decode('utf-8')
    need(text.count(a) == 1, 'replacement in %s: %r occurs %d times' % (rel, a[:60], text.count(a)))
    new[rel] = text.replace(a, b).encode('utf-8')


# ------------------------------------------------------------------------------------------------ item 1 (B1)
sub(H, '''        hide(point[name], [k for k in point[name] if k != 'n'], units, 'point/' + name, suppressed)
''', '''        hide(point[name], list(point[name]), units, 'point/' + name, suppressed)        # n counts actions, not scenes
''')

# ------------------------------------------------------------------------------------------------ items 2 (B2), 4 (D1)
sub(J, '''from .projection_sign import ANALYSIS, category_of, load_core
from .writers import _clean
''', '''from .projection_sign import ANALYSIS, CELL_KEYS, _blank, category_of, load_core
from .writers import _LABEL, _clean
''')
sub(J, '''def load_seed(P, seed, final):
    if 'seed/%d/PROJECTION_SIGN.json' % seed not in P.sums[seed]:
        return None, 'seed_record_absent'
''', '''def marked_cell(mean, companion, name):
    """(cell, its fields) in the site means for one marker of `suppressed`: amendment 01, section 3. A count of supporting
    scenes is not a field of the cell."""
    kind, *at = name.split('/')
    if kind == 'point':
        if at[0] == 'donor':
            fields = {'gain': ('gain_sign_counts',), 'loss': ('loss_sign_counts',), 'TV': ('delta', 'TV')}[at[2]]
            return mean['donor'][at[1]], fields
        if len(at) == 2:
            return (mean['primary'] if at[0] == 'primary' else mean['variants'][at[0]]), CELL_KEYS[at[1]]
        if at[0] in ('band_D_mm', 'B_mm', 'gain_side'):
            return mean[at[0]], list(mean[at[0]])
        return mean, {'zero_counts': ('g_zero', 'zero_error_time_pairs'),
                      'max_bound_violation_mm': ('max_bound_violation_mm',)}[at[0]]
    if kind == 'companion':
        cell = companion[at[0]][at[1]]
        if len(at) == 2:
            return cell, ('actions', 'windows', 'switch_rate', 'top_agreement', 'pooled', 'magnitude_motion', 'sign_motion')
        if at[2] != 'sign':
            return cell[at[2]], [k for k in cell[at[2]] if k != 'n']
        cell = cell['sign'][at[3]][at[4]]
        if len(at) == 5:
            return cell, ('actions',)
        return cell[at[5]], (('donor',) if at[6:] == ['donor'] else ('hit', 'majority'))
    raise Stop('projection_identity', 'suppression marker')


def failure_category(P, seed):
    """A seed without the main file: the bounded category of its failure record, if it left one."""
    if 'seed/%d/PROJECTION_SIGN_FAILURE.json' % seed not in P.sums[seed]:
        return 'seed_record_absent'
    try:
        why = P.json(seed, 'PROJECTION_SIGN_FAILURE.json')['failure']['category']
        bounded = _LABEL.fullmatch(why) or re.fullmatch(r'unexpected_[A-Za-z][A-Za-z0-9_]{0,39}', why)
        return why if bounded else 'unexpected_failure'
    except Exception as e:
        return category_of(e)


def load_seed(P, seed, final):
    if 'seed/%d/PROJECTION_SIGN.json' % seed not in P.sums[seed]:
        return None, failure_category(P, seed)
''')
sub(J, '''        mean, comp = summary['mean'], K.mean_tree([d['companion'] for d in docs])
''', '''        mean, comp = summary['mean'], K.mean_tree([d['companion'] for d in docs])
        for name in hidden:                                     # row 282 and section 3, last row: also at zero support
            if not name.startswith('intervals/'):
                cell, fields = marked_cell(mean, comp, name)
                for key in fields:
                    cell[key] = _blank(cell[key], None)
''')

# ------------------------------------------------------------------------------------------------ item 3 (A1)
sub(I, '''        drawn = [np.zeros(0, dtype=np.int64) for _ in range(n)]        # recorded for the projection-sign hook; in RAM only
''' if False else '''        drawn = [np.zeros(0, dtype=np.int64) for _ in range(n)]        # recorded for the projection-sign hook; in RAM only
''' if d32[I].decode('utf-8').count("in RAM only\n") == 1 else '', '''        try:                                   # recorded for the projection-sign hook; in RAM only; never stops item 12
            drawn = [np.zeros(0, dtype=np.int64) for _ in range(n)]
        except Exception:
            drawn = None
''')
sub(I, '''                drawn[i] = np.array(dons, dtype=np.int64, copy=True)
''', '''                if drawn is not None:
                    try:
                        drawn[i] = np.array(dons, dtype=np.int64, copy=True)
                    except Exception:
                        drawn = None
''')
sub(I, '''        ctx['item12_donors'] = {'indices': drawn, 'sha256': donor_sequence_sha256(final, drawn)}
''', '''        try:
            ctx['item12_donors'] = None if drawn is None else {'indices': drawn,
                                                               'sha256': donor_sequence_sha256(final, drawn)}
        except Exception:
            ctx['item12_donors'] = None
''')

# ------------------------------------------------------------------------------------------------ item 5 (D2) and 6
sub(W, '''    (r'seed/%s/PROJECTION_SIGN(_FAILURE)?\\.json' % SEED, 'GK'),      # spec v0.3 amendment 01, rows 273-281, 285
    (r'joint/PROJECTION_SIGN(_FAILURE)?\\.json', 'GKL'),              # rows 282-285
''', '''    (r'seed/%s/PROJECTION_SIGN(_FAILURE)?\\.json' % SEED, 'GK'),      # spec v0.3 amendment 01, rows 273-281, 285, 286
    (r'joint/PROJECTION_SIGN\\.json', 'GKL'),                        # rows 282-286
    (r'joint/PROJECTION_SIGN_FAILURE\\.json', 'GK'),                 # rows 285, 286
''')
sub(B, 'Generated by s10/build/build_dev30.py from', 'Written by s12/build/build_dev33.py from')

M = G + A3
sub(M, '''# WOMD reader specification v0.3, amendment 01, revision 2 (draft): projection''', '''# WOMD reader specification v0.3, amendment 01, revision 3 (draft): projection''')
sub(M, '''It supersedes the draft `SPEC_WOMD_READER_v0_3_AMENDMENT_01_projection_sign.md` (SHA-256 `79406ee0d811f367afb108090d363bc5c026625986096d1af494199375c27aea`), which is kept unchanged.**''',
    '''It supersedes revision 2, `%s` (SHA-256 `%s`), which is kept unchanged.**''' % (A2, A2_SHA))
sub(M, '''Changes from the superseded draft:

1. Every field that is written, identity and status fields included, is listed (row 286 and section 2.1). Row 284 names all that a passer's block carries. Row 285 states its files; the superseded draft contradicted itself there.
2. A small cell of the companion table keeps only its count of supporting scenes (row 280 and section 3).
''', '''Changes from revision 2, all in section 3:

1. The n of `band_D_mm` and of `B_mm` counts actions, so it is suppressed with its cell: null at 1 to 4 supporting scenes, integer 0 at zero support.
2. The text says where the support of a companion group and of a companion correlation is recorded.

The rows, the output classes, the closed field list and the rule for site fields are those of revision 2.
''')
sub(M, '''The support of each new field is recorded under `support`, and each suppressed cell under `suppressed`.''',
    '''The support of each new field is recorded under `support`, except that of a companion group and of a companion correlation: that is the count the companion table already keeps (`top_windows`, and the correlation's `n`). Each suppressed cell is recorded under `suppressed`.''')
sub(M, '''| `band_D_mm` statistics; its n is kept | Scenes with an action in the band |
| `B_mm` statistics (its n is kept), `g_zero`, `zero_error_time_pairs` | Scenes contributing''',
    '''| `band_D_mm` statistics and its n, which counts actions: null at 1 to 4 scenes, 0 at zero | Scenes with an action in the band |
| `B_mm` statistics and its n (which counts actions: null at 1 to 4 scenes, 0 at zero), `g_zero`, `zero_error_time_pairs` | Scenes contributing''')

# ------------------------------------------------------------------------------------------------ digests that follow
sub(B, "'%s'" % (G + A2), "'%s'" % (G + A3))
sub(B, A2_SHA, sha(new[M]))
for rel in (H, J):
    sub(B, sha(d32[rel]), sha(new[rel]))

# ------------------------------------------------------------------------------------------------ closed list
changed = sorted(k for k in new if k in d32 and new[k] != d32[k])
added, removed = sorted(set(new) - set(d32)), sorted(set(d32) - set(new))
need(changed == sorted([B, H, J, I, W]), 'changed members %r' % changed)
need(added == [G + A3] and removed == [G + A2], 'added or removed members')
for rel in changed:
    ast.parse(new[rel].decode('utf-8'), rel)
    need(b'\r' not in new[rel], 'carriage return in ' + rel)


def definitions(data):
    text = data.decode('utf-8')
    return {x.name: ast.get_source_segment(text, x) for x in ast.parse(text).body
            if isinstance(x, (ast.FunctionDef, ast.ClassDef))}


kept = 0
for rel, names in SAME.items():
    a, b = definitions(d32[rel]), definitions(new[rel])
    for name in names:
        need(a[name] == b[name], 'definition changed: %s %s' % (rel, name))
        kept += 1
text2, text3 = d32[G + A2].decode('utf-8'), new[M].decode('utf-8')
fields = [t.split('```fields\n')[1].split('\n```')[0] for t in (text2, text3)]
need(fields[0] == fields[1], 'closed field list changed')
rows = [[x for x in t.split('\n') if x.startswith('| 2')] for t in (text2, text3)]
need(rows[0] == rows[1] and len(rows[0]) == 14, 'a row of section 1 changed')
need(text2.rstrip('\n').split('\n')[-1] == text3.rstrip('\n').split('\n')[-1], 'rule for site fields changed')

base = (R / 'exec/stage/dev29.tar').read_bytes()
need(sha(base) == DEV29, 'dev29.tar digest')
d29 = members(base)
need(all(new.get(k) == d29[k] for k in d29 if not k.startswith(('womdr/', 'standin/'))), 'a frozen member changed')
need(all(new[k] == d32[k] for k in d32 if not k.startswith('womdr/') and k != G + A2), 'a member outside womdr changed')


def diff(old, frm, renamed=None):
    out = []
    old = dict(old)
    if renamed:
        old[renamed[1]] = old.pop(renamed[0])            # show the amendment as a text diff against revision 2
    for k in sorted(set(old) | set(new)):
        if old.get(k) != new.get(k):
            name = renamed[0] if renamed and k == renamed[1] else k
            out += difflib.unified_diff(old.get(k, b'').decode('utf-8').splitlines(True),
                                        new.get(k, b'').decode('utf-8').splitlines(True),
                                        '%s/%s' % (frm, name) if k in old else '/dev/null',
                                        'dev33/' + k if k in new else '/dev/null')
    return ''.join(out)


d_32, d_29 = diff(d32, 'dev32', (G + A2, G + A3)), diff(d29, 'dev29')
S.mkdir(exist_ok=True)
for rel, data in sorted(new.items()):
    p = OUT[0] / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(str(p), 'xb') as f:
        f.write(data)
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as t:
    for rel, data in sorted(new.items()):
        ti = tarfile.TarInfo(rel)
        ti.size, ti.mtime, ti.mode = len(data), 1700000000, 0o644
        t.addfile(ti, io.BytesIO(data))
blob = buf.getvalue()
with open(str(OUT[1]), 'xb') as f:
    f.write(blob)
with open(str(SRC), 'xb') as f:
    f.write(new[M])
lines = ['%s  dev33.tar' % sha(blob)] + ['%s  %s' % (sha(d), k) for k, d in sorted(new.items())]
for p, body in ((OUT[2], '\n'.join(lines) + '\n'), (OUT[3], d_32), (OUT[4], d_29)):
    with open(str(p), 'x', encoding='utf-8', newline='\n') as f:
        f.write(body)

tree = {p.relative_to(OUT[0]).as_posix(): p.read_bytes() for p in OUT[0].rglob('*') if p.is_file()}
need(tree == new and members(blob) == new, 'dev33 tree or tar differs from what was built')
verify_dev32()
print('dev32 after: unchanged')
print('members', len(new), '| changed', len(changed), '| added', len(added), '| removed', len(removed), '| unchanged',
      len(set(new) & set(d32)) - len(changed))
for k in changed:
    print('  changed', k, sha(d32[k]), '->', sha(new[k]))
print('  added  ', G + A3, sha(new[G + A3]))
print('  removed', G + A2, sha(d32[G + A2]))
print('definitions compared as unchanged', kept, '| closed field list and the 14 rows unchanged')
print('against dev29: members', len(d29), '| changed', sum(new.get(k) != d29[k] for k in d29), '| added',
      len(set(new) - set(d29)))
print('dev33.tar', sha(blob))
print('dev33.tar.sha256', sha(OUT[2].read_bytes()))
print('dev33_vs_dev32.diff', sha(OUT[3].read_bytes()))
