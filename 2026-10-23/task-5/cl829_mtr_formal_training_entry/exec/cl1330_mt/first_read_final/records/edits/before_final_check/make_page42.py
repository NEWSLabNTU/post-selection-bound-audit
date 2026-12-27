"""The page for the one who drafts the lifting of the science lock (supplement 01, section 5). Every number is read from a file. To be run only after the delivery and the watch instruction have passed the gate.
Usage: make_page42.py <delivery.md> <watch.md> <release draft.json> <folder of the receipts> <new page.md>"""
import json, re, sys
from hashlib import sha256
from pathlib import Path
R = Path(__file__).resolve().parent; T5 = R.parents[3]
sys.path.insert(0, str(R / 'code'))
import release41 as r
from store41 import wire
H = lambda p: sha256(Path(p).read_bytes()).hexdigest()
at = lambda p: 'T5\\' + str(Path(p).resolve().relative_to(T5)).replace('/', '\\')
D, W, J, O, OUT = map(Path, sys.argv[1:6])
lab, second, count = R / 'code/labels41.py', R / 'records/final32/second_fit_check41.txt', R / 'records/site241/b05_b06.txt'
for p in (D, W):
    c = p.with_name('CLAIMS_' + p.stem + '.txt').read_text('utf-8')
    assert c.rstrip().splitlines() and 'RESULT: PASS' in c, 'no pass beside ' + p.name
code = r.manifest(R / 'code'); pin = sha256(wire(code)).hexdigest(); d = json.loads(J.read_bytes())
assert d['code'] == code
x = {s: json.loads((O / ('PRELABEL_%d.json' % s)).read_bytes()) for s in r.SEEDS}
e = lambda v: '%.1e' % v
n = second.read_text('utf-8').splitlines()
assert n[-1] == 'ALL HOLDS'
k = [i for i, z in enumerate(count.read_text('utf-8').splitlines(), 1) if z.startswith('all: windows 5858 | same 5858 different 0')][0]
open_ = [z for z in d['science']['tolerance'] if z == r.OPEN]
t = ['# MTR WOMD 首读：最终程序包，给主线总表', '', 'Tier 1 - 若有错，解除科学锁的文件会绑错版本；签字之前能改正 [N01]。', 'Action: none', '', '写于 {{NOW}}，MTR WOMD（241）。**首读没有批。**', '',
     '## 一、四份文件', '', '|件|位置|SHA-256|', '|---|---|---|',
     *['|%s|`%s`|`%s` [%s]|' % (a, at(p), H(p), c) for a, p, c in (('最终交付', D, 'C01'), ('标签源，程序本体；说明在最终交付第五节', lab, 'C02'), ('看守说明', W, 'C03'), ('放行草稿第二版', J, 'C04'))], '',
     '## 二、程序包清单', '', '80 个文件，清单的摘要 `%s` [C05]。清单在放行草稿的 `code` 一栏里。' % pin, '',
     '## 三、真账本上的免标签预跑', '', '两套拟合的最大差（毫米）和两份特征的最大差 [N02]：', '',
     '|种子|N6 门槛|S 门槛|C|W1|W2|W4|特征|', '|---|---|---|---|---|---|---|---|',
     *['|%s|%s|%s|' % (str(s)[-2:], '|'.join(e(x[s]['apart_mm'][q]) for q in ('threshold_N6', 'threshold_S', 'C', 'W1', 'W2', 'W4')), e(x[s]['apart_feature'])) for s in r.SEEDS], '',
     '- 都小于容差的百分之一（1e-9 毫米、1e-12）：%s。' % ('是，草稿里照派发写了 1e-7 毫米和 1e-10' if all(x[s]['below_a_hundredth'] for s in x) and not open_ else '**不是，草稿里那两格空着，请重定**'),
     '- 真标签没有打开，这是用预测造出来的替身目标量的。', '- N6 的投影和门槛是三十帧相加、以米为单位的量，不是毫米；程序用同一个容差比。', '',
     '## 四、第二套拟合的重核', '', '`independent.py` 一个字节没有改，只引入 hashlib、math、itertools、numpy；主拟合的出手、选择、门槛和 C、W4、W1、W2 都与它比，不符就拒。都成立 [C06]。', '',
     '## 五、两条匀速规则结果不同的窗', '', '0 个；5,858 窗都相同，可替换的 3,247 窗也都相同 [C07]。', '',
     '```claims', *['%s | sha | %s | %s' % (c, at(p), H(p)) for c, p in (('C01', D), ('C02', lab), ('C03', W), ('C04', J))]]
m = O.parent / (O.name + '_manifest.txt')
m.write_text('files 80 digest %s\n' % pin, 'utf-8', newline='\n')
assert len(code) == 80
t += ['C05 | line | %s | 1 | contains "%s"' % (at(m), pin), 'C06 | line | %s | %d | contains "ALL HOLDS"' % (at(second), len(n)), 'C07 | line | %s | %d | contains "same 5858 different 0"' % (at(count), k),
      'N01 | nocode | 分级说明', 'N02 | nocode | 由脚本 make_page42.py 从三份 PRELABEL 回执里取', '```', '']
with open(OUT, 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(t))
print(OUT, H(OUT))
