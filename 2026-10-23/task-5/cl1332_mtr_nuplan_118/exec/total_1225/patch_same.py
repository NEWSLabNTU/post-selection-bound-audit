from pathlib import Path
for name, a, b in (('DRAFT_REPORT.md', '两份包的程序相同，只有种子和绑定不同 [N05]', '两份包的程序逐字节相同，只有绑定那个文件差 4 行（种子、检查点、账本、目录）[C77]'),
                   ('build_report.py', "c.out('C35', ", "c.out('C77', REC / 'bundle_same.txt', r'^DIFFERENT ', 1)\nc.out('C35', ")):
    p = Path(name); s = p.read_bytes().decode('utf-8').replace('\r\n', '\n'); assert s.count(a) == 1, name; p.write_bytes(s.replace(a, b).encode('utf-8'))
