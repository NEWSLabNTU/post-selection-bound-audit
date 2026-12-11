"""CL739 supplement 10 r2 property 3: the freeze-record final draft differs from candidate r5 only in the item-6 line
('6. **时限依据**') and one added erratum line (starting with '   - **勘误（补充 10）**') right after it.
usage: python -I -B tools/diff_final_vs_r5.py R5 FINAL
Prints the unified diff, then the check; then a must-fail case (one character changed elsewhere in FINAL)."""
import difflib
import sys

ITEM6 = '6. **时限依据**'
ERRATUM = '   - **勘误（补充 10）**'


def judge(a, b):
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    ops = [op for op in sm.get_opcodes() if op[0] != 'equal']
    desc = [(tag, a[i1:i2], b[j1:j2]) for tag, i1, i2, j1, j2 in ops]
    removed = [l for _, x, _ in desc for l in x]
    added = [l for _, _, y in desc for l in y]
    ok = (len(removed) == 1 and removed[0].startswith(ITEM6) and len(added) == 2 and added[0].startswith(ITEM6)
          and added[1].startswith(ERRATUM) and b.index(added[1]) == b.index(added[0]) + 1)
    return ok, len(removed), len(added)


def main(argv):
    a = open(argv[1], encoding='utf-8').read().splitlines(keepends=True)
    b = open(argv[2], encoding='utf-8').read().splitlines(keepends=True)
    sys.stdout.writelines(difflib.unified_diff(a, b, argv[1], argv[2], n=0))
    print()
    ok, nr, na = judge(a, b)
    print('CHECK diff_scope observed removed=%d added=%d (item 6 replaced, erratum added after it: %s) '
          'expected removed=1 added=2 %s' % (nr, na, ok, 'PASS' if ok else 'FAIL'))
    b2 = list(b)
    i = next(k for k, l in enumerate(b2) if l.startswith('## 种子表'))
    b2[i] = b2[i].replace('种子表', '种子 表')
    mf, nr2, na2 = judge(a, b2)
    print('CHECK must_fail_extra_change observed scope_ok=%s removed=%d added=%d expected scope_ok=False %s'
          % (mf, nr2, na2, 'PASS' if not mf else 'FAIL'))
    return 0 if ok and not mf else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
