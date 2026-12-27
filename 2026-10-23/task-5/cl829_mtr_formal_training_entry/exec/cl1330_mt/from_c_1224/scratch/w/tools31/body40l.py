"""Numbers of the formal run into the text and the claims."""
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
p = Path(__file__).with_name('body40.py')
t = p.read_text('utf-8')
mark = "assert '39' not in"
assert t.count(mark) == 1 and '03:35' not in t
new = r'''
sub('两次的验收计划和脚本摘要都记在开跑之前 [C68][C69][C82][C83]。', '两次的验收计划和脚本摘要都记在开跑之前 [C68][C69][C82][C83]。这一次从今天 03:01 跑到 03:35，25 窗全套 81 项、大窗数 6 项，都与预期一致 [C97][C98]。')
sub('{{TSUM}}', '19'); sub('{{TSTREAM}}', '7'); sub('{{MB}}', '1,361')
sub('{{BIG}}', '这次的 5,858 窗检查里，一颗从打开标签流到写完记录约 460 秒 [C94]，合并约 100 秒 [C93]，合并的验收约 80 秒 [C95]，峰值都在 1,220 MB 以内。拟合部分是编的，菜单也小，真实读取会更久。')
'''
t = t.replace(mark, new.lstrip('\n') + mark)
p.write_text(t, 'utf-8', newline='\n')
r = Path(__file__).parents[1] / 'review41.txt'
s = r.read_text('utf-8')
assert s.count('它排了 11,664 种组合，状态、原因和合并值都对得上。') == 1
r.write_text(s.replace('它排了 11,664 种组合，状态、原因和合并值都对得上。', '它排了 11,664 种组合，状态、原因和合并值都对得上 [C96]。'), 'utf-8', newline='\n')
c = F / 'claims40.tsv'
u = c.read_text('utf-8')
assert 'C93\t' not in u
c.write_text(u.rstrip('\n') + '\n' + '\n'.join('\t'.join(x) for x in (
    ('C93', 'line', 'F:records/r10/big_joint.txt', 'joint step'), ('C94', 'line', 'F:records/r10/big06.txt', 'label stream, statistics and records'),
    ('C95', 'line', 'F:records/r10/SUMMARY_BIG.txt', 'big_extra'), ('C96', 'line', 'F:records/evidence_r10/last_changes/REPORT.txt', '11,664 combinations'),
    ('C97', 'line', 'F:records/r10/SUMMARY.txt', ' end'), ('C98', 'line', 'F:records/r10/SUMMARY_BIG.txt', ' end'))) + '\n', 'utf-8', newline='\n')
