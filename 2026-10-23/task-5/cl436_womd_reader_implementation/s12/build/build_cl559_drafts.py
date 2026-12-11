"""CL436: items A to F r4, gap table file revision r6, process order r3, from r3 / r5 / r2 plus the CL559 blocks in
src/CL559_ADD_r1.md. Anchored insertions and replacements only; every anchor must occur exactly once. No earlier file is
written; outputs are created exclusively.

CL559 (73e13234...): four points for items A, C, D, plus the reasoning for the reading of spec line 503 / addendum 04
line 559 in full. Nothing is run; this only assembles text.
"""
import difflib
import hashlib
import pathlib
import re
import sys

S = pathlib.Path(__file__).resolve().parents[1]
SRC = S / 'src'


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


parts = (SRC / 'CL559_ADD_r1.md').read_text(encoding='utf-8').split('\n@@')
parts[0] = parts[0][2:] if parts[0].startswith('@@') else parts[0]
B = {}
for p in parts:
    head, _, body = p.partition('\n')
    need(head and head not in B, 'block name ' + head)
    B[head] = body.strip('\n').split('\n')
WANT = {'SUPERSEDE4', 'PREFACE5', 'A_ADD', 'A_CLOSE', 'C_ROW3B', 'C_ROW4', 'C_ADD', 'C_CLOSE', 'D_ADD', 'D_READING',
        'PO_SUPERSEDE', 'PO_TREE', 'PO_SPELL', 'PO_ROW0D', 'PO_ROW11', 'PO_TAIL', 'GAP_SUPERSEDE', 'GAP_SOURCE', 'R1',
        'R2', 'R5D', 'R6', 'R12', 'NEWROWS'}
need(set(B) == WANT, 'blocks %s' % sorted(set(B) ^ WANT))


def one(doc, pred, what):
    hit = [i for i, x in enumerate(doc) if pred(x)]
    need(len(hit) == 1, 'anchor %s (%d hits)' % (what, len(hit)))
    return hit[0]


def starts(doc, prefix):
    return one(doc, lambda x: x.startswith(prefix), prefix[:40])


def fill(lines, marks):
    out = []
    for x in lines:
        for k, v in marks.items():
            x = x.replace(k, v)
        out.append(x)
    return out


def rid(x):
    m = re.match(r'^\| \**(R\d+[a-d]?)\** \|', x)
    return m.group(1) if m else None


# ------------------------------------------------------------------ items r3 -> r4
p3 = SRC / 'SECTION_12_ITEMS_A_TO_F_r3.md'
old_items = p3.read_text(encoding='utf-8').rstrip('\n').split('\n')
d = list(old_items)
i = starts(d, '## 5 CL549 第 5 节要的六项（第 3 版；')
d[i] = d[i].replace('（第 3 版；', '（第 4 版；', 1)
i = starts(d, '取代第 1 版（`e1b35d98')
d[i + 1:i + 1] = [''] + fill(B['SUPERSEDE4'], {'@@R3_SHA@@': sha(p3)})
i = one(d, lambda x: x == '### 先看这四条', 'preface title')
d[i] = '### 先看这五条'
i = starts(d, '4. A 要先有三件还不存在的脚本')
d[i + 1:i + 1] = B['PREFACE5']
i = starts(d, '**关上：** 没有一条能说全。')
d[i:i + 1] = B['A_ADD'] + [''] + B['A_CLOSE']
i = starts(d, '| 3 | 按记录逐项核摘要')
d[i + 1:i + 1] = B['C_ROW3B']
i = one(d, lambda x: x == '| 4 | 在同一环境与目录里跑 T3 | 记录并退出 |', 'row 4')
d[i:i + 1] = B['C_ROW4']
i = starts(d, '| 6 | 每个进程之前重核第 3 步与容量。')
d[i] = d[i].replace('| 6 | 每个进程之前重核第 3 步与容量。', '| 6 | 每个进程之前重核第 3、3b、4 步与容量。', 1)
i = starts(d, '**不续跑。**')
d[i:i] = B['C_ADD'] + ['']
i = starts(d, '**关上（只管经它的启动）：**')
d[i:i + 1] = B['C_CLOSE']
i = starts(d, '须新增：误启动第 2 颗之后')
d[i + 1:i + 1] = [''] + B['D_ADD']
i = starts(d, '**R13-13 的十一项')
d[i:i] = B['D_READING'] + ['']
new_items = d

# ------------------------------------------------------------------ gaps r5 -> r6
p5 = SRC / 'SECTION_RELEASE_GAPS_r5.md'
old_gaps = p5.read_text(encoding='utf-8').rstrip('\n').split('\n')
g = list(old_gaps)
i = starts(g, '## 冻结之前要你定的缺口（第 3 版，文件修订号 r5；')
g[i] = g[i].replace('文件修订号 r5；', '文件修订号 r6；', 1)
i = starts(g, '取代文件修订号 r3（`')
g[i + 1:i + 1] = [''] + fill(B['GAP_SUPERSEDE'], {'@@GAP5_SHA@@': sha(p5)})
i = starts(g, '**来源。**')
g[i:i + 1] = B['GAP_SOURCE']
for key in ('R1', 'R2', 'R5D', 'R6', 'R12'):
    row = B[key]
    need(len(row) == 1 and rid(row[0]) is not None, 'replacement row ' + key)
    k = rid(row[0])
    g[one(g, lambda x: rid(x) == k, k)] = row[0]
i = one(g, lambda x: rid(x) == 'R28', 'R28')
g[i + 1:i + 1] = B['NEWROWS']
ids = [rid(x) for x in g if rid(x)]
need(len(ids) == len(set(ids)), 'a row number repeats')
for x in g:
    if rid(x):
        need(x.count('|') == 8, 'column count in ' + rid(x))
new_gaps = g

# ------------------------------------------------------------------ process order r2 -> r3
p2 = SRC / 'SECTION_PROCESS_ORDER_r2.md'
old_po = p2.read_text(encoding='utf-8').rstrip('\n').split('\n')
o = list(old_po)
i = one(o, lambda x: x == '## 正式访问时的进程、顺序与演练覆盖', 'title')
o[i + 1:i + 1] = [''] + fill(B['PO_SUPERSEDE'], {'@@PO2_SHA@@': sha(p2)})
i = starts(o, '启动者（包里没有')
need(o[i + 3].endswith('└─ joint 子进程'), 'tree end')
o[i:i + 4] = B['PO_TREE']
spell = '（对 `subprocess`、`os.fork`、`multiprocessing`、`Popen`、`os.exec` 五种写法检索，0 处）'
i = one(o, lambda x: spell in x, 'spellings')
o[i] = o[i].replace(spell, B['PO_SPELL'][0])
i = starts(o, '| 0c |')
o[i + 1:i + 1] = B['PO_ROW0D']
i = starts(o, '| 11 |')
o[i:i + 1] = B['PO_ROW11']
i = starts(o, '**“真实”一列没有一格是“有”。**')
o[i + 1:i + 1] = [''] + B['PO_TAIL']
new_po = o

text = '\n'.join(new_items + new_gaps + new_po)
need('@@' not in text, 'left marker')


def udiff(a, b, na, nb):
    return ''.join(difflib.unified_diff([x + '\n' for x in a], [x + '\n' for x in b], na, nb))


outs = {'src/SECTION_12_ITEMS_A_TO_F_r4.md': '\n'.join(new_items) + '\n',
        'src/SECTION_RELEASE_GAPS_r6.md': '\n'.join(new_gaps) + '\n',
        'src/SECTION_PROCESS_ORDER_r3.md': '\n'.join(new_po) + '\n',
        'records/D17_drafts_cl559.diff': udiff(old_items, new_items, p3.name, 'SECTION_12_ITEMS_A_TO_F_r4.md') +
        udiff(old_gaps, new_gaps, p5.name, 'SECTION_RELEASE_GAPS_r6.md') +
        udiff(old_po, new_po, p2.name, 'SECTION_PROCESS_ORDER_r3.md')}
need(not any((S / k).exists() for k in outs), 'output exists')
for k, v in outs.items():
    with open(str(S / k), 'x', encoding='utf-8', newline='\n') as f:
        f.write(v)
    print(k, sha(S / k))
print('items lines %d -> %d; gaps rows %d; process lines %d -> %d' % (len(old_items), len(new_items), len(ids),
                                                                    len(old_po), len(new_po)))
