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
    assert 'RESULT: PASS' in c and H(p) in c and '{{' not in p.read_text('utf-8'), 'no pass beside it for this very file: ' + p.name
code = r.manifest(R / 'code'); pin = sha256(wire(code)).hexdigest(); d = json.loads(J.read_bytes())
assert d['code'] == code
listed = R / 'PROGRAM_LIST_MTR_WOMD_FIRST_READ_20261224.json'                # the list itself, so that its digest can be taken again by anybody
if not listed.exists():
    listed.write_bytes(wire(code))
assert H(listed) == pin
x = {s: json.loads((O / ('PRELABEL_%d.json' % s)).read_bytes()) for s in r.SEEDS}
e = lambda v: '%.1e' % v
n = second.read_text('utf-8').splitlines()
assert n[-1] == 'ALL HOLDS'
k9 = [i for i, z in enumerate(count.read_text('utf-8').splitlines(), 1) if z.startswith('replaceable: windows 3247 | same 3247 different 0')][0]
k = [i for i, z in enumerate(count.read_text('utf-8').splitlines(), 1) if z.startswith('all: windows 5858 | same 5858 different 0')][0]
assert d['science']['tolerance'] == [r.OPEN, r.OPEN]
big = 1e3 * max(x[s]['apart_mm']['threshold_N6'] for s in x); rest = max(x[s]['apart_mm'][q] for s in x for q in ('threshold_S', 'C', 'W1', 'W2', 'W4'))
assert big >= 1e-9 > rest and max(x[s]['apart_feature'] for s in x) < 1e-12
t = ['# MTR WOMD 首读：最终程序包，给主线总表', '', 'Tier 1 - 若有错，解除科学锁的文件会绑错版本；签字之前能改正 [N01]。', 'Action: none', '', '写于 {{NOW}}，MTR WOMD（241）。**首读没有批。**', '',
     '## 一、四份文件', '', '|件|位置|SHA-256|', '|---|---|---|',
     *['|%s|`%s`|`%s` [%s]|' % (a, at(p), H(p), c) for a, p, c in (('最终交付', D, 'C01'), ('标签源，程序本体；说明在最终交付第五节', lab, 'C02'), ('看守说明', W, 'C03'), ('放行草稿第二版', J, 'C04'))], '',
     '## 二、程序包清单', '', '80 个文件。清单是 `%s`，SHA-256 `%s` [C05]，和放行草稿 `code` 一栏的内容相同。' % (at(listed), pin), '',
     '## 三、真账本上的免标签预跑', '', '两套拟合的最大差（N6 门槛是米，其余是毫米）和两份特征的最大差 [N02]：', '',
     '|种子|N6 门槛（米）|S 门槛（毫米）|C（毫米）|W1（毫米）|W2（毫米）|W4（毫米）|特征|', '|---|---|---|---|---|---|---|---|',
     *['|%s|%s|%s|' % (str(s)[-2:], '|'.join(e(x[s]['apart_mm'][q]) for q in ('threshold_N6', 'threshold_S', 'C', 'W1', 'W2', 'W4')), e(x[s]['apart_feature'])) for s in r.SEEDS], '',
     '- 以毫米计的几项和特征，都小于容差的百分之一（1e-9 毫米、1e-12）。**N6 门槛按字面不小于：** 它是三十帧相加的米数，最大差合 %s 毫米。照补充一第三节，草稿里容差那两格空着，**请您在签字前定** [C08]。' % e(big),
     '- 执行端建议仍用派发的 1e-7 和 1e-10：程序不换单位，直接拿 %s 和 1e-7 比，离它还有一万倍以上。不宜定得更紧：真读时超过容差，标签已开而 F 还没封存，那一颗的读取多半就丢了。' % e(big / 1e3),
     '- 真标签没有打开，这是用预测造出来的替身目标量的。', '',
     '## 四、第二套拟合的重核', '', '两条都成立 [C06]：`independent.py` 只引入 hashlib、math、itertools、numpy，不引入包里任何文件；它与 Wayformer 首读的那份逐字节相同。所以空白、打乱、植入那三份免做。主拟合的出手、选择、门槛和 C、W4、W1、W2 都与它比，不符就拒。', '',
     '## 五、两条匀速规则结果不同的窗', '', '0 个；5,858 窗都相同 [C07]，可替换的 3,247 窗也都相同 [C09]。', '',
     '```claims', *['%s | sha | %s | %s' % (c, at(p), H(p)) for c, p in (('C01', D), ('C02', lab), ('C03', W), ('C04', J))]]
units = R / 'records/final_numbers/unit_numbers.txt'
assert len(code) == 80
t += ['C05 | sha | %s | %s' % (at(listed), pin), 'C08 | line | %s | 1 | contains "7.3e-09 mm"' % at(units), 'C06 | line | %s | %d | contains "ALL HOLDS"' % (at(second), len(n)), 'C07 | line | %s | %d | contains "same 5858 different 0"' % (at(count), k),
      'C09 | line | %s | %d | contains "same 3247 different 0"' % (at(count), k9), 'N01 | nocode | 分级说明', 'N02 | nocode | 由脚本 make_page42.py 从三份 PRELABEL 回执里取', '```', '']
with open(OUT, 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(t))
print(OUT, H(OUT), '| {{NOW}} is still open: NOT the final digest, take that from the receipt of the gate')
