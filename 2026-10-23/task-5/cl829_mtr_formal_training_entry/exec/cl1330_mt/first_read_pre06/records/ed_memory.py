from pathlib import Path
p = Path('C:/Users/12254/.claude/projects/D--Codex-NewsLab-RTX5090----/memory/MEMORY.md')
t = p.read_text('utf-8')
a = 'CURRENT 12-25 19:00, read the LAST block (my cores on 241: 9,10,12,13,14,19,20,23 only): joint change + two retained records DELIVERED 18:58 (folder first_read_two_kept, list 43617e0a), waiting for the correction paper; next the model response table;'
b = 'CURRENT 12-25 22:18, read the LAST block (my cores on 241: 9,10,12,13,14,19,20,23 only): candidate r4 73966b19 made from the correction paper; run before 06 (two made-up truths, folder first_read_pre06) in work on 241; next the model response table;'
assert t.count(a) == 1
p.write_bytes(t.replace(a, b).encode('utf-8'))
print('ok')
