def edit(name, pairs):
    t = open(name, encoding='utf-8', newline='').read().replace('\r\n', '\n')
    for a, b in pairs:
        assert t.count(a) == 1, (t.count(a), a)
        t = t.replace(a, b)
    with open(name, 'w', encoding='utf-8', newline='\n') as f:
        f.write(t)
edit('DRAFT.md', [('的 `/home` 剩 237 GiB，', '的 `/home` 剩 237 GiB [C44]，')])
edit('build_report_s08.py', [("for k, v in {1: '分级说明'", "c.out('C44', sorted((X / 'site241/out').glob('e01_*.txt'))[-1], r'^ *237 /home$')\nfor k, v in {1: '分级说明'")])
print('EDITED 2')
