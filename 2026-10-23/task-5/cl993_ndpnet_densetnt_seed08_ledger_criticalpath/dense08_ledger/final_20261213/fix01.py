"""Correct the adapter sentence of template.md -> template_02.md and its claims in make_delivery08.py -> make_delivery08_02.py (drafts, not delivered)."""
from pathlib import Path
H = Path(__file__).resolve().parent
def sub(src, dst, pairs):
    t = (H / src).read_bytes().decode()
    for a, b in pairs:
        assert t.count(a) == 1, (src, a); t = t.replace(a, b)
    (H / dst).open('xb').write(t.encode())
sub('template.md', 'template_02.md', [('动作表 7ebad77db0aa…、适配层 cbe4d07fa950… 都与 06、07 用的相同 [C07][C08]。',
    '动作表 7ebad77db0aa… 与 06、07 用的相同 [C07]。\n- 前向脚本的摘要与 06、07 不同：08 是 cbe4d07fa950…，06、07 是 68cce20c5e9f… [C08][C17]。差别是第 53 行的顺序证书表多了 08 这一项 [C18]，12-11 交代过，也得到认可 [C19]。前向没有改。')])
sub('make_delivery08.py', 'make_delivery08_02.py', [("H / 'template.md'", "H / 'template_02.md'"),
    ("      'N01 | nocode", "      out('C17', r'dense_s0pre118\\rows\\s0_meta_20261007.json', r'^ .adapter_sha256.: .68cce20c5e9f', 1),\n"
     "      out('C18', r'dense08_ledger\\final_20261213\\entry_s08_vs_0607.diff', r'^53c53$', 1),\n"
     "      line('C19', 'DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.md', '答复 05 另外认可 entry_s08'),\n      'N01 | nocode"),
    ('template.md. Usage: <python> -B make_delivery08.py', 'template_02.md. Usage: <python> -B make_delivery08_02.py')])
