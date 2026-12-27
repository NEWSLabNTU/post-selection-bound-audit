"""57 from 56 (kept), after the three readers of the text (records/REVIEW_TEXT_1.json)."""
from pathlib import Path
X = Path(__file__).resolve().parents[1]
b = (X / 'make_delivery56.py').read_text('utf-8')
for a, z in [
    ('"""Supersedes make_delivery55.py (kept): it builds only', '"""Supersedes make_delivery56.py (kept): the bands of the formal run must equal the quick look before it; the whole time and the two distances are read, not typed.\nSupersedes make_delivery55.py (kept): it builds only'),
    ("{{LEADTIME}} and {{RULING}} are written by hand", "{{LEADTIME}} and {{SLOW}} are written by hand"),
    ('Usage: make_delivery56.py', 'Usage: make_delivery57.py'),
    ("'退出码 0，两份都没有说不能用的行' if", "'末行 `F ACCEPTED, C accepted`，退出码 0，没有点名这两样的行' if"),
    ("heads = ('', '`F_gain`、`F_pick`', '验收', '核了多少窗（S 动过的）', 'F_gain 在 S 选中处与 W1 最大差（毫米，限 1e-7）', '逐个另算的替换', '逐个另算的最大差（毫米）', '`F_pick` 有抽数、第 12a 项算回来相同的窗')",
     "heads = ('', '`F_gain`、`F_pick`', '验收（这两样缺了或坏了，才另出一行）', 'S 换了对象的窗（只有这些窗可比）', '`F_gain` 在 S 选中处与 W1 最大差（毫米，限 1e-7）', '逐个另算的替换', '逐个另算的最大差（毫米，限 1e-7）', '`F_pick`：程序自己核对第 12a 项相同的窗')"),
    ("S0ERR = ['不植入的一份约 %s 毫米，植入的一份约 %s 毫米'", """day = [datetime.strptime(x, '%Y-%m-%d %H:%M:%S') for x in re.findall(r'^(\\d{4}-\\d\\d-\\d\\d \\d\\d:\\d\\d:\\d\\d)(?: run\\.sh pid \\d+)?$', (S / 'console.txt').read_text('utf-8'), re.M)]
assert len(day) == 2 and day[0] < day[1], day
minutes = round((day[1] - day[0]).total_seconds() / 60)
SPAN = ['全程从 %s 到 %s，共 %d 小时 %d 分，头 17 分钟是快算法先看一遍和造真值 [C33]。' % (*(d.strftime('%m-%d %H:%M') for d in day), minutes // 60, minutes % 60)]
quick = {k: [float(v) for v in re.findall(r'-?\\d+\\.\\d+', one(tried.read_text('utf-8'), r'(?m)^before06,across,\\.45,30,\\.1,%s +(W4 .*?\\]  W2 .*?\\])' % v))] for k, v in (('planted', 'AB'), ('blank', 'none'))}
for k, v in quick.items():
    formal = [x for w in ('W4', 'W2') for x in numbers[k]['band'][w]]
    print('quick look', k, v, '| formal', [round(x, 4) for x in formal])
    if len(v) != 6 or max(abs(a - b) for a, b in zip(v, formal)) > .00051:
        sys.exit('the formal bands are not those of the quick look: find out why first')
SAME = ['正式入口走出来的两份，W4、W2 和那时看的逐数相同（比到小数三位）[C29][C41]。']
six = [json.loads(x.split(' ', 1)[1]) for x in (S / 'APART.txt').read_text('utf-8').splitlines() if x.strip()]
assert len(six) == 6 and all(x['unequal'] == 0 and x['windows'] == x['apart_windows'] == 5858 for x in six), len(six)
APART = ['六份回执里，两套拟合最多差 %.1e 毫米，两份特征最多差 %.1e' % (max(v for x in six for v in x['apart_mm'].values()), max(x['apart_feature'] for x in six))]
S0ERR = ['不植入的一份约 %s 毫米，植入的一份约 %s 毫米'"""),
    ("('WORST', WORST)):", "('WORST', WORST), ('SPAN', SPAN), ('SAME', SAME), ('APART', APART)):"),
    ("tried, final = X / 'records/TRIALS_CITED.txt', S / 'READ.txt'", "final = S / 'READ.txt'"),
    ("read, numbers = ", "tried = X / 'records/TRIALS_CITED.txt'\nread, numbers = "),
    ("C39=('sha', tried)", "C39=('sha', tried), C29=L(tried, 'before06,across,.45,30,.1,none  '), C41=L(tried, 'before06,across,.45,30,.1,AB  '), C40=L(CORR, '这是首读剩下的最大一处一次性风险')"),
    ("import sys\nfrom hashlib", "import sys\nfrom datetime import datetime\nfrom hashlib"),
]:
    assert b.count(a) == 1, (b.count(a), a)
    b = b.replace(a, z)
with open(X / 'make_delivery57.py', 'x', encoding='utf-8', newline='\n') as f:
    f.write(b)
# the try: the small pair's reading, with the bands of the quick look put in, and six made-up lines of the two distances
t = (X / 'records/try_build56.py').read_text('utf-8')
for a, z in [
    ('make_delivery56.py', 'make_delivery57.py'), ("'draft_pre06.md'", "'draft_pre06_r2.md'"),
    ("draft = (X /", "real = dict(planted=dict(W4=[.98512, .62391, 1.34461], W2=[1.51661, 1.07231, 1.96781]), blank=dict(W4=[-.0205, -.0615, .0205], W2=[.0197, -.0245, .0639]))\nfor k in real:\n    num[k]['band'].update(real[k])\nother = json.loads(json.dumps(num))\nother['blank']['band']['W2'][0] += .002\ndraft = (X /"),
    ("write_text('one line\\n', 'utf-8')", "write_text(''.join('run/x%d {\"apart_mm\": {\"a\": 1.4e-11, \"b\": 1e-12}, \"apart_feature\": 2.8e-14, \"apart_windows\": 5858, \"windows\": 5858, \"unequal\": 0}\\n' % i for i in range(6)), 'utf-8')"),
    ("'2026-12-26 00:07:41 run.sh pid 143300\\n'", "'2026-12-26 00:07:41 run.sh pid 143300\\n  ok x\\n2026-12-26 08:31:02\\n'"),
    ("write_text(json.dumps(num), 'utf-8')", "write_text(json.dumps(other if name == 'not_the_quick_look' else num), 'utf-8')"),
    ("no_record=(draft,", "not_the_quick_look=(draft, text), no_record=(draft,"),
    ("in ('inward', 'fault')", "in ('inward', 'fault', 'not_the_quick_look')"),
    ("name != 'inward':", "name == 'as_it_is':"),
    ("print(o[o.index('## 三'):o.index('- 带用另一种')], o[o.index('## 一'):o.index('## 二')])", "print(o)"),
]:
    assert t.count(a) >= 1, a
    t = t.replace(a, z)
with open(X / 'records/try_build57.py', 'x', encoding='utf-8', newline='\n') as f:
    f.write(t)
print('ok')
