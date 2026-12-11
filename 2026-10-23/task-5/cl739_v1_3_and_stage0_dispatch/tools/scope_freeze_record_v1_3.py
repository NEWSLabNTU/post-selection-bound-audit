"""CL739 supplement 11 property 3: FREEZE_RECORD_v1_3.md differs from the final draft only in
  (a) line 1 (the title), which must start with '# 策略流程代码 v1.3 冻结记录' and must not contain '候选 r5';
  (b) one inserted block right after line 2 (the new supersede note), nothing deleted there;
  (c) the erratum line after item 6 ('   - **勘误（补充 10）**'): identical up to and including '16.8 倍）。', only the
      last sentence replaced, and the new last sentence contains '已在最终部署包里改正'.
Every other line byte-identical.  Must-fail case built in: one character added elsewhere.
usage: python -I -B tools/scope_freeze_record_v1_3.py FINAL_DRAFT FREEZE_RECORD"""
import difflib
import sys

ERR = '   - **勘误（补充 10）**'
KEEP = '16.8 倍）。'


def judge(a, b):
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    ops = [op for op in sm.get_opcodes() if op[0] != 'equal']
    notes = []
    ok = True
    seen = {'title': False, 'block': False, 'erratum': False}
    for tag, i1, i2, j1, j2 in ops:
        if tag == 'replace' and i1 == 0 and i2 == 1 and j1 == 0 and j2 == 1:
            t = b[0]
            good = t.startswith('# 策略流程代码 v1.3 冻结记录') and '候选 r5' not in t
            seen['title'] = good
            notes.append('title %s' % good)
        elif tag == 'insert' and i1 == 2:
            seen['block'] = True
            notes.append('block +%d lines after line 2' % (j2 - j1))
        elif tag == 'replace' and i2 - i1 == 1 and j2 - j1 == 1 and a[i1].startswith(ERR) and b[j1].startswith(ERR):
            pa, pb = a[i1].split(KEEP, 1), b[j1].split(KEEP, 1)
            good = len(pa) == 2 and len(pb) == 2 and pa[0] == pb[0] and '已在最终部署包里改正' in pb[1]
            seen['erratum'] = good
            notes.append('erratum %s' % good)
        else:
            ok = False
            notes.append('OUT OF SCOPE %s a[%d:%d] b[%d:%d]' % (tag, i1, i2, j1, j2))
    return ok and all(seen.values()), notes, seen


def main(argv):
    a = open(argv[1], encoding='utf-8').read().splitlines(keepends=True)
    b = open(argv[2], encoding='utf-8').read().splitlines(keepends=True)
    ok, notes, seen = judge(a, b)
    print('CHECK scope observed %s seen=%s expected title, block after line 2, erratum last sentence only %s'
          % (notes, seen, 'PASS' if ok else 'FAIL'))
    b2 = list(b)
    k = next(i for i, l in enumerate(b2) if l.startswith('## 种子表'))
    b2[k] = b2[k].replace('种子表', '种子 表')
    ok2, notes2, _ = judge(a, b2)
    print('CHECK must_fail_extra_char observed ok=%s %s expected ok=False %s' % (ok2, notes2, 'PASS' if not ok2 else 'FAIL'))
    return 0 if ok and not ok2 else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
