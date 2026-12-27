"""Second pass on watch_r5_body.md. Every old text exactly once."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'cand/watch_r5_body.md'
t = p.read_text('utf-8')
for old, new in (
    ('是封存过，到这一颗的别的文件夹里找，备用盘也看', '是封存过，在这一颗的别的文件夹里或备用盘上；读取期间只记下，不去翻'),
    ('没有先问就放，回话脚本会拒绝 {{S watch/answer41.py}}。', '没有先问就放，回话脚本会拒绝 {{S watch/answer41.py}}。\n\n**从第 2 步到补上交接，这一颗的记录文件一份都不动**，也不把别的文件夹里的同名记录拷过来。负责人那句话认的是那一份 `STATE` 的摘要；文件一变，程序会另写一份 `STATE`，那句话就作废，要请负责人再说一句。`F_gain`、`F_pick` 平时不拦交接，这里也一样会让那句话作废 {{L seed41.py | hold = the digest of that state}}。'),
):
    assert t.count(old) == 1, (t.count(old), old)
    t = t.replace(old, new)
p.write_text(t, 'utf-8', newline='\n')
print('changed 2')
