"""PC return check for joinx_r2.py (research 11, 2026-12-22; r2 of validate_join.py c95412db: folder _joinx_r2 only). accepted(groups) is True only for the exact contract:
projection (item 4 of the 19:06 list, or the bounded failure state), the listed summary fields of three seeds, and
the administrative record of the supplementary folder. Any other key, type, number or text: False. Standalone."""
import math
import re

SEEDS = ('20261006', '20261007', '20261008')
STATS = ('R2', 'R2_above_09', 'holdout_R2', 'interaction_rms', 'W')
ALIGN = re.compile(r'alignment_(raw|abstain)_[A-Za-z0-9_]{1,48}')
LABEL = re.compile(r'[a-z][a-z0-9_:]{0,63}|unexpected_[A-Za-z][A-Za-z0-9_]{0,39}')
STAGE = re.compile(r'[a-z][a-z0-9_]{0,31}')
HEX = re.compile(r'[a-f0-9]{64}')
SUPP = '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1_joinx_r2'
CODE_FILES = '6ebf28f63d4a0e39feee51aa4b9a6c37669e80647fda60bff4c185432ffb3aa2'
ADD_SHA = '3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b'


class No(Exception):
    pass


def ok(b):
    if not b:
        raise No


def num(x):
    ok(type(x) in (int, float) and math.isfinite(x))


def opt(x):
    if x is not None:
        num(x)


def cnt(x, limit):
    ok(type(x) is int and 0 <= x <= limit)


def bnd(x):
    if x is not None:
        ok(type(x) is list and len(x) == 2)
        num(x[0])
        num(x[1])
        ok(x[0] <= x[1])


def txt(x):
    ok(x is None or (type(x) is str and 0 < len(x) <= 2000))


def fail(x):
    if x is not None:
        ok(type(x) is dict and set(x) == {'stage', 'category'} and type(x['stage']) is str and
           type(x['category']) is str and STAGE.fullmatch(x['stage']) and LABEL.fullmatch(x['category']))


def projection(p):
    ok(type(p) is dict and p.get('status') in ('complete', 'failed'))
    if p['status'] == 'failed':
        ok(set(p) == {'status', 'failure', 'analysis_status'})
        fail(p['failure'])
        a = p['analysis_status']
        if a is not None:
            ok(type(a) is dict and set(a) == set(SEEDS))
            for s in SEEDS:
                x = a[s]
                ok(type(x) is dict and set(x) == {'status', 'category'} and x['status'] in ('complete', 'failed'))
                ok(x['category'] is None or (type(x['category']) is str and LABEL.fullmatch(x['category'])))
        return
    ok(set(p) == {'status', 'L', 'K', 'support', 'sentence_B_clause', 'reading_text', 'reason'})
    for m in ('L', 'K'):
        x = p[m]
        ok(type(x) is dict and set(x) == {'point', 'band'})
        opt(x['point'])
        b = x['band']
        if b is not None:
            ok(type(b) is dict)
            if set(b) == {'suppressed'}:
                ok(b['suppressed'] is True)
            else:
                ok(set(b) == {'band', 'valid', 'na'})
                bnd(b['band'])
                cnt(b['valid'], 10 ** 7)
                cnt(b['na'], 10 ** 7)
    ok(type(p['support']) is dict and set(p['support']) == set(SEEDS))
    for s in SEEDS:
        x = p['support'][s]
        if x is not None:
            ok(type(x) is dict and set(x) == {'L', 'K'})
            cnt(x['L'], 5858)
            cnt(x['K'], 5858)
    for k in ('sentence_B_clause', 'reading_text', 'reason'):
        txt(p[k])


def cell(c):
    if c is None:
        return
    ok(type(c) is dict and 'n' in c)
    cnt(c['n'], 5858)
    if set(c) == {'n'}:
        return
    ok(set(c) == {'n', 'mean', 'ci95', 'median', 'q25', 'q75'} and c['n'] > 4)
    for k in ('mean', 'median', 'q25', 'q75'):
        opt(c[k])
    bnd(c['ci95'])


def summary(x):
    ok(type(x) is dict and set(x) == set(SEEDS))
    for s in SEEDS:
        v = x[s]
        ok(type(v) is dict and set(STATS) <= set(v) and len(v) <= 400 + len(STATS))
        for k, c in v.items():
            ok(type(k) is str and (k in STATS or ALIGN.fullmatch(k)))
            ok(c is not None or k in STATS)
            cell(c)


def record(r):
    ok(type(r) is dict and set(r) == {'folder', 'result_sha256', 'record_sha256', 'first_read_sha256',
                                       'code_files', 'added_sha256'})
    ok(r['folder'] == SUPP and r['code_files'] == CODE_FILES and r['added_sha256'] == ADD_SHA)
    for k in ('result_sha256', 'record_sha256', 'first_read_sha256'):
        ok(type(r[k]) is str and HEX.fullmatch(r[k]))


def accepted(groups):
    try:
        ok(type(groups) is dict and set(groups) == {'projection', 'summary', 'record'})
        projection(groups['projection'])
        summary(groups['summary'])
        record(groups['record'])
        return True
    except No:
        return False
    except Exception:
        return False
