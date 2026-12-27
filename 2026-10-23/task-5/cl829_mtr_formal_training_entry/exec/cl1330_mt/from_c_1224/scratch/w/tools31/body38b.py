from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields/body38.md')
t = p.read_text('utf-8')
def sub(old, new):
    global t
    assert t.count(old) == 1, (old, t.count(old))
    t = t.replace(old, new)
sub('|正常但少见的文件不误拒|成立。几乎全是小格、邻车很少、只有一颗过门、没有 C，都收 [C12]|',
    '|正常但少见的文件不误拒|成立。几乎全是小格、邻车很少、只有一颗过门、没有 C，都收 [C12]。另用 170 窗走通完整路径，三颗与原程序逐字节相同 [C79]：每格满 150 窗时，登记程序会多写一个词，25 窗看不到，我原先的清单会因此误拒，已补上|')
sub('- 补算和合并验收没有按 5,858 窗的规模跑过。', '- 验收用的结构清单来自自造数据和读代码。真实读取时如果冒出清单里没有的写法，验收会点名报出，由人判断，文件不动。\n- 补算和合并验收没有按 5,858 窗的规模跑过。')
p.write_text(t, 'utf-8', newline='\n')
c = p.parent / 'claims38.tsv'
c.write_text(c.read_text('utf-8').rstrip('\n') + '\nC79\tline\tF:records/r8/many_joint.txt\tchecks=\n', 'utf-8', newline='\n')
