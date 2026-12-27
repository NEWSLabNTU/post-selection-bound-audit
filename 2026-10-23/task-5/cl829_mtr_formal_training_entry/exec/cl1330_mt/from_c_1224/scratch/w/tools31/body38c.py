from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields/body38.md')
t = p.read_text('utf-8')
old = '验收计划和全部脚本的摘要记在这一版第一次运行之前 [C68][C69]。'
assert t.count(old) == 1
t = t.replace(old, '验收计划和全部脚本的摘要记在正式测试开跑之前 [C68][C69]。登记之前在草稿区试跑过一遍，改掉了测试自身的毛病，和清单缺的一个词。')
p.write_text(t, 'utf-8', newline='\n')
