"""The spoiled records of rehearsal/kept_try49.py (its own function fakes(), unchanged) given to check_records42 with one condition taken out at a time.
A mutant on which every check of fakes() still passes: the test does not notice that this condition is gone. Usage: c_mutants.py <new folder>"""
import sys, io, types, contextlib
from pathlib import Path
R = Path(r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept')
RUN = Path(r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\w\run41\v2\plain_06\root')
DATA = Path(r'D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\w\run41\v2\varied_ppp')
sys.path[:0] = [str(R / 'rehearsal'), str(R / 'code')]
OUT = Path(sys.argv[1]).resolve(); OUT.mkdir()
code = (R / 'code/check_records42.py').read_text('utf-8')
test = (R / 'rehearsal/kept_try49.py').read_text('utf-8').split('\nfor seed in D.SEEDS:\n')[0]
CUT = {
    'none (the program as it is)': ('', ''),
    'F_gain: W1 not compared': ('    if off.any():\n', '    if False:\n'),
    'F_gain: below 0 and the bound of the shift not looked at': ('    if (left < -eps).any() or (abs(left - own) > h[\'largest_shift_mm\'] + eps).any():\n', '    if False:\n'),
    'F_gain: below 0 not looked at': ('(left < -eps).any() or ', ''),
    'F_gain: bound of the shift not looked at': (" or (abs(left - own) > h['largest_shift_mm'] + eps).any()", ''),
    'F_gain: W1 not compared and the bound of the shift not looked at': None,
    'F_gain: counts of the header not looked at': (" or h['counts'] != dict(replaceable=int((size > 0).sum()), replacements=int(size.sum())):\n        bad.append(who + 'the numbers", ":\n        bad.append(who + 'the numbers"),
    'both: gate not compared': ("    if any(x is not None and x[0]['gate'] != h['gate'] for x in map(got.get, ('F_product', 'F_statistics', 'F_acted'))):\n", '    if False:\n'),
    'F_pick: whole numbers not asked': ('(x != np.floor(x)).any() or ', ''),
    'F_pick: below -1 not looked at': ('(x < -1).any() or ', ''),
    'F_pick: above the menu not looked at': (' or (x >= size[:, None]).any()', ''),
    'F_pick: a winner without a draw not looked at': (' or (x[d == 0] != -1).any()', ''),
    'F_pick: counts not looked at': ("h['counts'] != dict(replaceable=int((size > 0).sum()), empty_pool=len(f) - drawn) or h['item_12a']", "h['item_12a']"),
    'F_pick: same_mean not looked at': (" or h['item_12a'] != dict(windows=drawn, same_mean=drawn)", ''),
    'F_pick: draws of F_projection not compared': ("    if q is not None and q[0]['document']['status'] == 'complete' and q[0]['document']['donor_sequence']['draws'] != d.sum():\n", '    if False:\n'),
}
first = None
for k, (name, cut) in enumerate(CUT.items()):
    text = code
    for a, b in ([CUT['F_gain: W1 not compared'], CUT['F_gain: bound of the shift not looked at']] if cut is None else [cut]):
        assert not a or text.count(a) == 1, (name, text.count(a))
        text = text.replace(a, b) if a else text
    K = types.ModuleType('mutant'); K.__file__ = str(R / 'code/check_records42.py')
    exec(compile(text, 'mutant', 'exec'), K.__dict__)
    sys.argv = ['kept_try49.py', str(DATA), str(RUN), str(OUT / ('m%02d' % k))]
    T = types.ModuleType('test'); T.__file__ = str(R / 'rehearsal/kept_try49.py')
    exec(compile(test, 'test', 'exec'), T.__dict__)
    T.K = K
    seen = io.StringIO()
    with contextlib.redirect_stdout(seen):
        for seed in (20261006, 20261007, 20261008):
            there = T.records(seed)
            (h, g), (hp, p) = (K.record(there[x].read_bytes()) for x in ('F_gain', 'F_pick'))
            T.fakes(seed, there, h, g, hp, p)
    lines = seen.getvalue().split('\n')
    bad = [x[4:100] for x in lines if x.startswith('FAIL')]
    print('%-70s checks %d, failed %d %s' % (name, len(T.LOG), T.LOG.count(False), bad), flush=True)
    if k == 0:
        print('\n'.join('      ' + a[4:80] + ' -> ' + lines[i + 3].strip()[:230] for i, a in enumerate(lines) if a.startswith('ok') and '20261007' in a and 'as they are' not in a))
