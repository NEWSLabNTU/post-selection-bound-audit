"""Supersedes make_delivery61.py (kept): the tags the gate asked for, and C10 by the record of the digest.
Supersedes make_delivery60.py (kept): the rows C57 to C68 after the last review; the threshold of N6 stands apart, it is kept in metres; the peak memory is in units of 1,048,576 bytes and is now turned into GB of 1e9;
the first part took 17.5 minutes, told as 18.
Supersedes make_delivery59.py (kept): the rows C55, C56, for what the brake can explain.
Supersedes make_delivery58.py (kept): the rows C43 to C54, for the steps of the 06 part and their times.
Supersedes make_delivery57.py (kept): the row C42.
Supersedes make_delivery56.py (kept): the bands of the formal run must equal the quick look before it; the whole time and the two distances are read, not typed.
Supersedes make_delivery55.py (kept): it builds only from a reading whose last line is NOT AS ASKED 0, fills the error of S0, and knows APART.txt, the two distances of the six receipts.
Puts the numbers and the claims block into the delivery of the run before 06, as make_delivery42.py of first_read_two_kept did. The numbers of the two tables and of the hours are read
here from what 241 wrote (records/site/final), never typed; interval ends go outward; every interval typed in the text is held against the line its tag names.
{{LEADTIME}} and {{SLOW}} are written by hand into the draft before; {{NOW}} is left to the gate.
Usage: make_delivery62.py <draft.md> <folder with APART.txt READ.txt NUMBERS.json go_planted.txt go_blank.txt console.txt> <new file.md>"""
import json
import math
import re
import sys
from datetime import datetime
from hashlib import sha256
from pathlib import Path

X = Path(__file__).resolve().parent
T5 = X.parents[3]
H = lambda p: sha256(p.read_bytes()).hexdigest()
IN, S, OUT = Path(sys.argv[1]), Path(sys.argv[2]).resolve(), Path(sys.argv[3])
SITE, W = X / 'records/site', X.parent / 'first_read_two_kept'
CORR = T5 / 'cl_mainline_mtr_correction_20261225/CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md'
NOTE = T5 / 'cl_mainline_mtr_correction_20261225/NOTE_TO_MTR_SESSION_PRE06_RUN_20261225.md'
SIGN = T5 / 'cl_mainline_mtr_sign_20261226/SIGNATURE_CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261226.md'
tried = X / 'records/TRIALS_CITED.txt'
read, numbers = (S / 'READ.txt').read_text('utf-8'), json.loads((S / 'NUMBERS.json').read_bytes())
parts = dict(planted=read.split('== planted')[1].split('== blank')[0], blank=read.split('== blank')[1])

if not re.search(r'^NOT AS ASKED 0 \[\]$', read, re.M):
    sys.exit('something is not as asked: no delivery of this form')


def out3(v):
    """point to nearest, ends outward, three decimals."""
    s = lambda x: ('%.3f' % x).replace('-', '−')
    return '%s [%s, %s]' % (s(round(v[0], 3)), s(math.floor(v[1] * 1000) / 1000), s(math.ceil(v[2] * 1000) / 1000))


def one(text, pattern):
    m = re.findall(pattern, text)
    if len(m) != 1:
        sys.exit('looked for one %r, found %d' % (pattern, len(m)))
    return m[0]


BANDS = ['|真值|W4（一次前向修正）|W2（换对象）|W1（两项合起来）|', '|---|---|---|---|']
BANDS += ['|%s|%s|' % (say, '|'.join(out3(numbers[k]['band'][w]) for w in ('W4', 'W2', 'W1'))) + (' [C30]' if k == 'planted' else ' [C31]') for k, say in (('planted', '**植入 A 和 B**'), ('blank', '**不植入**'))]
BANDS = [re.sub(r'\| (\[C\d+\])$', r' \1|', x) for x in BANDS]
rows = []
for k, say in (('planted', '植入'), ('blank', '不植入')):
    p = parts[k]
    n = numbers[k]
    exact = lambda name: bool(re.search(r'ok\s+' + re.escape(name), p))
    rows.append((say, '**写成，第一次就成**' if exact('the two records are there, at the first try') else '**没写成**',
                 '末行 `F ACCEPTED, C accepted`，退出码 0，没有点名这两样的行' if exact('acceptance') and exact('lines of the acceptance that name F_gain or F_pick') else '**不过**',
                 one(p, r'windows compared (\d+)'), '%.1e' % n['gain_at_choice'], one(p, r'replacements (\d+) \|'), '%.1e' % n['gain_all'], one(p, r'windows with draws (\d+)')))
heads = ('', '`F_gain`、`F_pick`', '验收（这两样缺了或坏了，才另出一行）[C32]', 'S 换了对象的窗（只有这些窗可比）', '`F_gain` 在 S 选中处与 W1 最大差（毫米，限 1e-7）', '逐个另算的替换', '逐个另算的最大差（毫米，限 1e-7）', '`F_pick`：程序自己核对第 12a 项相同的窗')
KEPT = ['|' + '|'.join([h if h else '项', *[r[i] for r in rows]]) + '|' for i, h in enumerate(heads)]
KEPT[0] = '|项|植入|不植入|'
KEPT.insert(1, '|---|---|---|')
ended = lambda p, k: one(p, k + r'_01 ended \S+T(\d\d:\d\d):\d\d\S* \| (\d+) min \| peak (\d+) MB')
TIMES = ['|步|植入|不植入|', '|---|---|---|']
for k, say in (('prelabel_20261006', '免标签，06'), ('prelabel_20261007', '免标签，07'), ('prelabel_20261008', '免标签，08'), (r'(?<!prelabel_)20261006', '**06 这一颗**')):
    TIMES.append('|%s|%s|' % (say, '|'.join('%s 分钟，%s 完，内存最高 %.1f GB' % (m, at, int(mb) * 1048576 / 1e9) for at, m, mb in (ended(parts[w], k) for w in ('planted', 'blank')))))
day = [datetime.strptime(x, '%Y-%m-%d %H:%M:%S') for x in re.findall(r'^(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)(?: run\.sh pid \d+)?$', (S / 'console.txt').read_text('utf-8'), re.M)]
assert len(day) == 2 and day[0] < day[1], day
minutes = round((day[1] - day[0]).total_seconds() / 60)
SPAN = ['全程从 %s 到 %s，共 %d 小时 %d 分，头 18 分钟是快算法先看一遍和造真值 [C33]。' % (*(d.strftime('%m-%d %H:%M') for d in day), minutes // 60, minutes % 60)]
quick = {k: [float(v) for v in re.findall(r'-?\d+\.\d+', one(tried.read_text('utf-8'), r'(?m)^before06,across,\.45,30,\.1,%s +(W4 .*?\]  W2 .*?\])' % v))] for k, v in (('planted', 'AB'), ('blank', 'none'))}
for k, v in quick.items():
    formal = [x for w in ('W4', 'W2') for x in numbers[k]['band'][w]]
    print('quick look', k, v, '| formal', [round(x, 4) for x in formal])
    if len(v) != 6 or max(abs(a - b) for a, b in zip(v, formal)) > .00051:
        sys.exit('the formal bands are not those of the quick look: find out why first')
SAME = ['正式入口走出来的两份，W4、W2 和那时看的逐数相同（比到小数三位）[C29][C41]。']
six = [json.loads(x.split(' ', 1)[1]) for x in (S / 'APART.txt').read_text('utf-8').splitlines() if x.strip()]
assert len(six) == 6 and all(x['unequal'] == 0 and x['windows'] == x['apart_windows'] == 5858 for x in six), len(six)
apart = lambda f: max(v for x in six for k, v in x['apart_mm'].items() if f(k))
APART = ['六份回执里，两套拟合：存成毫米的各项最多差 %.1e，N6 的门槛存成米，最多差 %.1e；两份特征最多差 %.1e' % (apart(lambda k: k != 'threshold_N6'), apart(lambda k: k == 'threshold_N6'), max(x['apart_feature'] for x in six))]
S0ERR = ['不植入的一份约 %s 毫米，植入的一份约 %s 毫米' % tuple(one(parts[k], r'error of S0 ([\d.]+) mm') for k in ('blank', 'planted'))]
WORST = ['%.1e' % max(v['gain_at_choice'] for v in numbers.values())]
t = IN.read_text('utf-8').rstrip('\n') + '\n'
for k, v in (('BANDS', BANDS), ('KEPT', KEPT), ('TIMES', TIMES), ('S0ERR', S0ERR), ('WORST', WORST), ('SPAN', SPAN), ('SAME', SAME), ('APART', APART)):
    assert t.count('{{%s}}' % k) == 1, k
    t = t.replace('{{%s}}' % k, '\n'.join(v))
L = lambda p, text: ('line', p, text)
final = S / 'READ.txt'          # copied by extract57.py, without the sizes that go to mainline only
rows = dict(
    C01=('sha', NOTE), C02=L(CORR, 'MTR WOMD 的正控在它自己的真账本上做'), C03=L(CORR, '起 06 之前，本件钉的程序先在真账本配造的真值上'),
    C10=L(X / 'records/PLAN_DIGEST_r2_231601.txt', 'truths53.py'), C11=L(tried, 'before06,across,.45,30,.1,A  '), C12=L(tried, 'before06,across,.45,30,.1,B  '),
    C13=L(tried, 'cal1,across,.45,30,.2,B  '), C14=L(tried, 'cal1,along,.9,60,.1,B  '), C15=L(tried, 'cal1,across,.9,60,.1,AB  '), C16=L(tried, 'cal1,across,.45,30,.1,AB  '),
    C17=L(X / 'records/PLAN_DIGEST_r2_231601.txt', 'ACCEPTANCE_PLAN_PRE06_20261225_r2.md'), C18=L(tried, 'null06,'), C19=L(tried, 'null11,'), C20=('sha', X / 'records/REVIEW_PRE06_1.json'),
    C21=('sha', SIGN), C22=L(SITE / 's01.txt', 'CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md: OK'), C23=('sha', X / 'RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json'),
    C24=L(tried, 'cal1,along,.9,60,.3,B  '), C25=L(tried, 'cal1,along,.45,30,.1,B  '), C26=L(tried, 'cal1,along,.45,30,.3,B  '), C27=L(tried, 'cal1,across,.9,60,.2,AB  '),
    C28=L(tried, '按下面次序取第一组合格的'), C39=('sha', tried), C29=L(tried, 'before06,across,.45,30,.1,none  '), C41=L(tried, 'before06,across,.45,30,.1,AB  '), C42=L(W / 'DELIVERY_JOINT_AND_TWO_RETAINED_MTR_WOMD_20261225.md', '真账本，13:24 那一版程序，三颗一起跑，不限速'), C40=L(CORR, '这是首读剩下的最大一处一次性风险'), C30=('sha', S / 'NUMBERS.json'), C31=L(final, 'NOT AS ASKED'), C32=('sha', final), C33=L(S / 'console.txt', 'run.sh pid 143300'),
    C34=('sha', X / 'ACCEPTANCE_PLAN_PRE06_20261225_r2.md'), C35=('sha', X / 'rehearsal/read54.py'), C36=L(W / 'code/parent41.py', 'prelabel'), C37=('sha', S / 'APART.txt'), C38=L(CORR, '新放行件下三份免标签回执里'),
    C43=('sha', SITE / 'c03_1.txt'), C45=('sha', SITE / 'c02_1.txt'), C46=L(W / 'WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md', '一小时没有新封存的，马上报'),
    C47_=L(X.parent / 'first_read_final/DELIVERY_FIRST_READ_FINAL_MTR_20261224.md', '06、07、08 各约 1 小时'),
    C48_=L(X.parent / 'first_read_final/DELIVERY_WALK_EVIDENCE_REVIEW_MTR_20261224.md', '盘闲时估计约 36 分钟'),
    C49=L(SITE / 'b04_6.txt', 'sdb read 38 MB/s, busy 93 %'), C50=L(SITE / 'b04_8.txt', 'sdb read 34 MB/s, busy 22 %'),
    C51=L(W / 'WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md', '有别人在大量读写时，先问负责人'), C52=L(W / 'WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md', '开标签在起跑以后几分钟'),
    C57=L(T5 / 'cl_mainline_mtr_first_read_20261224/SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md', '第一格对每个量按它存的单位生效'), C58=('sha', W / 'records/site/z12_2.txt'),
    C59=L(W / 'DELIVERY_JOINT_AND_TWO_RETAINED_MTR_WOMD_20261225.md', '24 日那一遍用了 9.28 小时'), C60=L(W / 'WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md', '标签没有开过，什么也没花掉'),
    C61=L(CORR, '06 花掉而没有交接，程序自己不起 07、08'), C62=L(W / 'code/release41.py', "need(begun or type(now_ns) is int and d['valid_from_ns'] <= now_ns"), C63=('sha', SITE / 'c04_1.txt'), C64=L(SITE / 'b11_1.txt', 'pace 40, one pass reads'),
    C65=L(S / 'follow.txt', 'all passes ended'), C66=L(SITE / 'b07_1.txt', '2026-12-26 00:45:21 done'), C68=L(X / 'rehearsal/issue41.py', 'there is no spare root'),
    C55=('sha', X / 'records/PACE60_1.txt'), C56=L(W / 'WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md', '环境里没有 `FIRST_READ_PACE` 这个名字'),
    C53=('sha', S / 'planted__root__admin__CHECK_20261006_01.json'), C54=L(W / 'code/check_records42.py', 'HELD lines name what the registered small-cell rules keep back'),
    N01=('nocode', '分级与范围说明'), N02=('nocode', '估计'), N04=('nocode', '用词说明'), N03=('nocode', '建议的措辞'))
cited = set(re.findall(r'\[([CN]\d+)\]', t))
lost, idle = sorted(cited - set(rows)), sorted(set(rows) - cited)
print('cited without a row', lost, '| rows not cited, left out', idle)
if lost:
    sys.exit(1)
claims, where = [], {}
for k in sorted(cited):
    r = rows[k]
    if r[0] == 'nocode':
        claims.append('%s | nocode | %s' % (k, r[1])); continue
    at = 'T5\\' + str(r[1].relative_to(T5)).replace('/', '\\')
    if r[0] == 'sha':
        claims.append('%s | sha | %s | %s' % (k, at, H(r[1]))); continue
    lines = [(i, x) for i, x in enumerate(r[1].read_bytes().decode('utf-8', 'replace').split('\n'), 1) if r[2] in x]
    if not lines:
        sys.exit('%s: not there: %s in %s' % (k, r[2], at))
    where[k] = lines[-1][1]
    claims.append('%s | line | %s | %d | contains "%s"' % (k, at, lines[-1][0], r[2].replace('|', '\\|')))
# every interval typed by hand, against the numbers of the line its tag names: the point equal at three decimals, the ends outward and by no more than 0.0011
number, wrong, seen = r'[−-]?\d+\.\d+', 0, 0
source = lambda x: [[float(v) for v in m] for m in re.findall(r'(-?\d+\.\d+)\s*\[\s*(-?\d+\.\d+)[ ,]+\s*(-?\d+\.\d+)\]', x)]
for line in IN.read_text('utf-8').split('\n'):
    tags = re.findall(r'\[(C\d+)\]', line)
    have = [v for k in tags if k in where for v in source(where[k])]
    for m in re.findall(r'(%s) \[(%s), (%s)\]' % ((number,) * 3), line):
        p, lo, hi = (float(v.replace('−', '-')) for v in m)
        ok = any(abs(p - a) < .00051 and -1e-9 <= b - lo < .0011 and -1e-9 <= hi - c < .0011 for a, b, c in have)
        seen, wrong = seen + 1, wrong + (not ok)
        if not ok:
            print('  BAD ', m, '| sources', tags, have)
print('intervals typed by hand', seen, '| not as in their source', wrong)
left = re.findall(r'\{\{[A-Z_0-9]+\}\}', t)
print('claims', len(claims), '| places still open', left)
with open(OUT, 'x', encoding='utf-8', newline='\n') as f:
    f.write(t + '\n```claims\n' + '\n'.join(claims) + '\n```\n')
print(OUT, H(OUT))
sys.exit(1 if wrong else 0)
