"""CL739 supp 13 must-fail cases for scope_record_r3.run, applied in memory to copies of the r3 text:
  each of the three sentences removed (3); one character changed in each v1_3 block line kept in r3 (10, incl. line 12);
  one space added to the '## 种子表' heading; one evidence number changed (2.24 -> 2.25); the S07 line number changed
  (第 49 行 -> 第 48 行); plus the unmodified text (must pass).
usage: python -I -B mustfail_scope.py DISPATCH_DIR RECORD_R3"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scope_record_r3 as S  # noqa: E402

sys.stdout.reconfigure(encoding='utf-8')
D, rec = sys.argv[1:3]
r3 = open(rec, encoding='utf-8').read().split('\n')
env = S.load(D)
bad = 0


def expect(name, text, should_fail):
    global bad
    fails, _ = S.run(text, env)
    ok = bool(fails) == should_fail
    bad += not ok
    print('CHECK %s observed=%s expected=%s %s' % (name, 'fail%s' % fails if fails else 'pass',
                                                   'fail' if should_fail else 'pass', 'PASS' if ok else 'FAIL'))


def drop(pred):
    idx = [i for i, x in enumerate(r3) if pred(x)]
    assert len(idx) == 1, idx
    return r3[:idx[0]] + r3[idx[0] + 1:]


def edit(pred, old, new):
    idx = [i for i, x in enumerate(r3) if pred(x) and old in x]
    assert len(idx) == 1, (old, idx)
    t = list(r3)
    t[idx[0]] = t[idx[0]].replace(old, new, 1)
    return t


expect('baseline', r3, False)
expect('drop_sentence1', drop(lambda x: '解锁里的 `addendum07_sha256` 必须等于它的摘要' in x), True)
expect('drop_sentence2', drop(lambda x: x.startswith('  - 下面各版原文里“仍是测试值”')), True)
expect('drop_sentence3', drop(lambda x: '07 在签字前再改' in x and x.startswith('  - 若')), True)
v13 = env['v13']
start = [i for i, x in enumerate(r3) if x.startswith('- 下面是 v1_3 版')][0] + 1
for k in range(10):
    t = list(r3)
    line = t[start + k]
    assert line == v13[2 + k], k
    pos = len(line) // 2
    t[start + k] = line[:pos] + ('X' if line[pos] != 'X' else 'Y') + line[pos + 1:]
    expect('v1_3_block_line%02d_one_char' % (3 + k), t, True)
expect('seed_table_heading_space', edit(lambda x: x == '## 种子表', '种子表', '种子表 '), True)
expect('evidence_number', edit(lambda x: x.startswith('     - P33：`hang`'), '2.24 s', '2.25 s'), True)
expect('S07_line_number', edit(lambda x: x.startswith('  - **时限常量**'), '第 49 行', '第 48 行'), True)
print('RESULT=%s' % ('PASS' if not bad else 'FAIL'))
sys.exit(1 if bad else 0)
