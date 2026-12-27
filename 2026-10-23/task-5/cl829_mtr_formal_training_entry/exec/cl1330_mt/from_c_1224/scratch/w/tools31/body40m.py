"""Claim tags on the lines that name programs."""
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
p = Path(__file__).with_name('body40.py')
t = p.read_text('utf-8')
mark = "assert '39' not in"
assert t.count(mark) == 1 and '[C99]' not in t
new = r'''
def tagged(row):
    """The digest of each file a row of section four names, behind the second column."""
    cells = row.split('|')
    want = [c for name, c in (('projection39.py', 'C62'), ('endpoint40.py', 'C59'), ('staged_r10.py', 'C05'), ('mtr_sink40.py', 'C06'),
            ('projection_sign_joint.py', 'C99'), ('cl485_core.py', 'C100')) if name in cells[2] or name in cells[2].replace('}}', '')]
    cells[2] += ' ' + ''.join('[%s]' % c for c in want)
    return '|'.join(cells)
a, b = t.index('## 四、对登记页逐条核对'), t.index('第五处不符是依据')
t = t[:a] + '\n'.join(tagged(x) if x.startswith(('|A', '|B')) else x for x in t[a:b].split('\n')) + t[b:]
sub('留在原处，不再使用。', '留在原处，不再使用 [C59][C62]。')
sub('这时内存约多用 220 MB，是估算，没有实测。补不成的仍留在名单里，等人处理。', '这时内存约多用 220 MB，是估算，没有实测。补不成的仍留在名单里，等人处理 [C05]。')
sub('取自 `cl298_core.py` 的 `ACT`|', '取自 `cl298_core.py` 的 `ACT` [C05][C24]|')
sub('已用自造数据核过加和|', '已用自造数据核过加和 [C85]|')
sub('|**读后可算，已用自造数据试过，逐位相同**|', '|**读后可算，已用自造数据试过，逐位相同** [C85]|')
sub('|原料在 C 日志、`C_product`|以后可算，不再读标签|', '|原料在 C 日志、`C_product`|以后可算，不再读标签 [N06]|')
sub('|窗口清单、预测账本|以后可算，不用标签|', '|窗口清单、预测账本|以后可算，不用标签 [N06]|')
sub('- 正式的父进程、私有存储和放行检查还没有写。', '- 正式的父进程、私有存储和放行检查还没有写 [N07]。')
sub('读后不是 0 就要看一眼。', '读后不是 0 就要看一眼 [C08][C89]。')
sub('N6 或 M1 单独改也看得出，其余各臂看不出来。', 'N6 或 M1 单独改也看得出，其余各臂看不出来 [C08]。')
'''
t = t.replace(mark, new.lstrip('\n') + mark)
p.write_text(t, 'utf-8', newline='\n')
r = Path(__file__).parents[1] / 'review41.txt'
s = r.read_text('utf-8')
for a, b in (('`records\\evidence_r10`。', '`records\\evidence_r10` [N04]。'), ('缺的那颗在它自己名下写明。', '缺的那颗在它自己名下写明 [C59]。')):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
r.write_text(s, 'utf-8', newline='\n')
c = F / 'claims40.tsv'
u = c.read_text('utf-8')
c.write_text(u.rstrip('\n') + '\nC99\tsha\tF:projection_sign/womdr/projection_sign_joint.py\nC100\tsha\tF:projection_sign/frozen/cl485_core.py\n', 'utf-8', newline='\n')
e = F / 'claims40_extra.txt'
e.write_text(e.read_text('utf-8').rstrip('\n') + '\nN06 | nocode | 本端按已存字段逐项核过的判断，真实读取之后才能验证\nN07 | nocode | 状态说明，本件不含这部分程序\n', 'utf-8', newline='\n')
