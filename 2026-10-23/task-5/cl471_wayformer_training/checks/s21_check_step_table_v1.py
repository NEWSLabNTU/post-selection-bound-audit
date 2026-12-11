"""Check the lines records/s21_step_table_final.md adds to records/s20_step_table_final.md (from records/s21_step_table_s20_s21.diff):
every backticked `path:line` (or range) citation followed by a «fragment» has that fragment on the cited line or range; and the removed
lines are exactly the two that were replaced (title and the start of row S1).  Fixed before its run; named files only."""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent.parent
diff = (H / 'records/s21_step_table_s20_s21.diff').read_text(encoding='utf-8').splitlines()
added = [x[1:] for x in diff if x.startswith('+') and not x.startswith('+++')]
removed = [x[1:] for x in diff if x.startswith('-') and not x.startswith('---')]
bad, n = [], [0]


def check(name, ok, seen=''):
    n[0] += 1
    print('%s %s | %s' % ('OK  ' if ok else 'DIFF', name, str(seen)[:200]))
    if not ok:
        bad.append(name)


check('removed lines: only the title and row S1', len(removed) == 2 and removed[0].startswith('# 步骤表（定稿 s20）') and removed[1].startswith('| S1 |'),
      [x[:30] for x in removed])
for line in added:
    for m in re.finditer(r'`([^`]+?):(\d+)(?:[-–](\d+))?`«([^»]*)»', line):
        rel, a, b, frag = m.group(1), int(m.group(2)), int(m.group(3) or m.group(2)), m.group(4)
        f = (H / pathlib.PureWindowsPath(rel).as_posix()).resolve()
        lines = f.read_text(encoding='utf-8').splitlines() if f.is_file() else []
        ok = bool(lines) and b <= len(lines) and any(frag in x for x in lines[a - 1:b])
        check('%s:%s%s' % (rel, a, '-%d' % b if b != a else ''), ok, frag)
print('S21_STEP_TABLE added=%d citations=%d differences=%d %s' % (len(added), n[0] - 1, len(bad), bad))
sys.exit(1 if bad else 0)
