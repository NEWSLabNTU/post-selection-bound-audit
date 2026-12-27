from pathlib import Path
X = Path(__file__).resolve().parents[1]
p = X / 'make_delivery56.py'
b = p.read_text('utf-8')
a = "b03, a09, b12, final = SITE / 'b03_1.txt', SITE / 'a09_2.txt', SITE / 'b12_1.txt', S / 'READ.txt'"
assert b.count(a) == 1
b = b.replace(a, "tried, final = X / 'records/TRIALS_CITED.txt', S / 'READ.txt'          # copied by extract57.py, without the sizes that go to mainline only")
for k in ('b03', 'a09', 'b12'):
    b = b.replace('L(%s, ' % k, 'L(tried, ')
a = "L(X / 'records/DESIGN_ORDER_2.txt', '按下面次序取第一组合格的')"
assert b.count(a) == 1
b = b.replace(a, "L(tried, '按下面次序取第一组合格的'), C39=('sha', tried)")
p.write_text(b, 'utf-8', newline='\n')
d = (X / 'draft_pre06.md').read_text('utf-8')
for a, z in [
    ('- 横向这四组的先后在看它们的结果以前写定，取第一组合格的 [C28]。噪声一栏是三秒末偏离的中位数。',
     '- 横向这四组的先后在看它们的结果以前写定，取第一组合格的 [C28]。噪声一栏是三秒末偏离的中位数。\n- 为什么从纵向换到横向，要用到模型自己位移大小的读数。照规矩这类数首读前只交主线总表（二），这里不写；要就另给。上表逐组的四种放法都在 [C39]。'),
    ('没有一次在零以上；W2 14 次都含零。', '没有一次在零以上；W2 14 次都含零 [C39]。'),
]:
    assert d.count(a) == 1, a
    d = d.replace(a, z)
(X / 'draft_pre06.md').write_text(d, 'utf-8', newline='\n')
t = (X / 'records/try_build55.py').read_text('utf-8').replace('make_delivery55.py', 'make_delivery56.py').replace("(q / 'console.txt')", "(q / 'APART.txt').write_text('one line\\n', 'utf-8')\n    (q / 'console.txt')")
t = t.replace("no_record=(draft,", "fault=(draft, text.replace('NOT AS ASKED 0 []', \"NOT AS ASKED 1 ['blank: W4']\")), no_record=(draft,").replace("1 if name == 'inward' else 0", "1 if name in ('inward', 'fault') else 0").replace("'## 四'):o.index('## 六')", "'## 一'):o.index('## 二')")
with open(X / 'records/try_build56.py', 'x', encoding='utf-8', newline='\n') as f:
    f.write(t)
print('ok')
