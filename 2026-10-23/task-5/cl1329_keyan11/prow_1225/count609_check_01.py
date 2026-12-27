"""PC check of the count609_01 output (research 11, 2026-12-25).
Refuses unless: every line of the remote part is one of the allowed shapes (only words, fold ids and integer counts;
a decimal point or an exponent anywhere is refused); SELFTEST PASS and MUTANT DETECTED; OPENED lists exactly the one
expected path; STAT_SAME yes; COUNT rows/none and the non-finite total equal the expected numbers; the per-fold counts
add up to COUNT; prints FACT lines for the delivery.
usage: python -I -B count609_check_01.py <ssh output> <expected path> <rows> <none> <nonfinite>"""
import re
import sys

CLASSES = ('none', 'finite', 'inf', '-inf', 'nan', 'other_string', 'other')
ALLOWED = [re.compile(p) for p in (
    r'SELFTEST (PASS|FAIL)', r'MUTANT (DETECTED|MISSED)', r'FILE_SHA256 [0-9a-f]{64}', r'STAT_SAME (yes|no)',
    r'OPENED \d+( [A-Za-z0-9_./:\\-]+)*',r'COUNT rows=\d+( [a-z_-]+=\d+){7}',
    r'FOLD (-?\d+|non_int)( [a-z_-]+=\d+){7} distinct_finite=\d+', r'FOLDS \d+', r'END')]


class Refused(Exception):
    pass


def need(ok, what):
    if not ok:
        raise Refused(what)


def kv(line):
    return {k: int(v) for k, v in re.findall(r'([a-z_-]+)=(\d+)', line)}


def check(text, path, rows, none, nonfinite):
    lines = [l for l in text.splitlines() if l and not l.startswith(('STEP ', 'DATE ', '[ssh_log]', 'LS ', 'RC ',
                                                                       'PY '))]
    for l in lines:
        need(any(p.fullmatch(l) for p in ALLOWED), 'line shape: ' + l[:60])
    get = lambda pre: [l for l in lines if l.startswith(pre)]
    need(get('SELFTEST ') == ['SELFTEST PASS'] and get('MUTANT ') == ['MUTANT DETECTED'], 'selftest')
    need(get('OPENED ') == ['OPENED 1 ' + path], 'opened')
    need(get('STAT_SAME ') == ['STAT_SAME yes'], 'stat')
    need(get('END') == ['END'], 'end')
    need(len(get('FILE_SHA256 ')) == 1, 'file digest line')
    c = get('COUNT ')
    need(len(c) == 1, 'count line')
    t = kv(c[0])
    need(t['rows'] == rows and t['none'] == none, 'rows/none')
    nf = t['inf'] + t['-inf'] + t['nan']
    need(nf == nonfinite, 'non-finite total %d' % nf)
    need(t['rows'] == sum(t[k] for k in CLASSES), 'classes add up')
    folds = get('FOLD ')
    need(get('FOLDS ') == ['FOLDS %d' % len(folds)], 'fold count')
    for k in CLASSES:
        need(sum(kv(f)[k] for f in folds) == t[k], 'folds add up ' + k)
    out = ['FACT total ' + ' '.join('%s=%d' % (k, t[k]) for k in ('rows',) + CLASSES)]
    for f in folds:
        d = kv(f)
        fid = f.split()[1]
        nfin = d['inf'] + d['-inf'] + d['nan']
        whole = 'whole' if nfin and d['finite'] == 0 and d['other_string'] == 0 and d['other'] == 0 else (
            'none' if nfin == 0 else 'mixed')
        out.append('FACT fold %s replaceable=%d nonfinite=%d inf=%d minus_inf=%d nan=%d finite=%d distinct_finite=%d '
                   'nonfinite_part=%s' % (fid, d['finite'] + nfin + d['other_string'] + d['other'], nfin, d['inf'],
                                          d['-inf'], d['nan'], d['finite'], d['distinct_finite'], whole))
    out.append('FACT folds %d folds_with_nonfinite %d' % (len(folds), sum(
        1 for f in folds if kv(f)['inf'] + kv(f)['-inf'] + kv(f)['nan'] > 0)))
    out.append('FACT sha256 ' + get('FILE_SHA256 ')[0].split()[1])
    return out


if __name__ == '__main__':
    a = sys.argv[1:]
    try:
        for l in check(open(a[0], encoding='utf-8', errors='replace').read(), a[1], int(a[2]), int(a[3]), int(a[4])):
            print(l)
        print('CHECK PASS')
    except Refused as e:
        print('CHECK REFUSED', e.args[0])
        sys.exit(2)
