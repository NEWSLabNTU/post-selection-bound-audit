"""Third set of edits of template.md before the first gate run (own draft). Each old text must occur once."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'template.md'; s = p.read_bytes().decode()
for a, b in (('得在 04:20 前定** [C86]。', '得在零幅作业结束前定**（估计 04:20 到 05:15 结束）[C18][C19]。'), ('如果全部窗口上也是这样，', '如果 NDPNet 重复前向真的不逐位相同，')):
    assert s.count(a) == 1, a; s = s.replace(a, b)
p.write_bytes(s.encode()); print('ok')
