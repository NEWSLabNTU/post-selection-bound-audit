"""Own drafts, before their first use: two claims rewritten, tags added."""
from pathlib import Path
H = Path(__file__).resolve().parent
def sub(name, pairs):
    p = H / name
    t = p.read_text(encoding='utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a)
        t = t.replace(a, b)
    p.write_bytes(t.encode('utf-8'))
s = (H / 'build_report.py').read_text(encoding='utf-8')
old46 = [x for x in s.split('\n') if x.startswith("c_out('C46'")][0]
old21 = [x for x in s.split('\n') if x.startswith("c_out('C21'")][0]
sub('build_report.py', [(old46, "c_line('C46', st, 'CHAIN_PID 245677')\nc_line('C79', st, 'READBACK_PID 245678')"), (old21, "c_out('C21', wait, r'^\\S+ end gpu1_.*_s07 rc 0$', 3)")])
sub('REPORT_DRAFT_r3.md', [('回读进程 245678 [C46]', '回读进程 245678 [C46][C79]'), ('[C24][C27]|', '[C24][C27][C73]|'), ('[C25][C28]|', '[C25][C28][C74]|'), ('[C26][C29]|', '[C26][C29][C75]|'),
    ('折线选择全都变了 [C27][C28][C29]', '折线选择全都变了 [C76][C77][C78]'), ('先在两颗的 K6b、K5、K6a 六组核对账上跑过', '两份全量比较的退出码都是 0 [C82]。程序先在两颗的 K6b、K5、K6a 六组核对账上跑过')])
print('OK')
