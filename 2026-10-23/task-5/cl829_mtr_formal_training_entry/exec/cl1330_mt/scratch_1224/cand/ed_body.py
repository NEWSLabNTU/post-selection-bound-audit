import sys
from pathlib import Path
N = Path(__file__).resolve().parent
p = N / 'body_1225.md'; t = p.read_text('utf-8')
def one(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:50])
    t = t.replace(a, b)
one('@@ORDER@@\n\n@@MAIN@@\n\n@@FOUR@@\n\n@@CHECKED@@\n\n@@CHOICE@@\n\n', '@@SEC2@@\n\n')
one('逐条的表在本件最后（附表）。一行程序一条的机器清单另存 {{S first_read_s_donor/records/stops47/STOPS_FINAL.tsv}}，附表每一条都从它来，没有漏的行。',
    '### 7. 这张表怎么来的\n\n- 脚本先把程序里每一处 `need`、`check`、`raise`、`assert`、`sys.exit` 都抽出来，1,005 个位置，每个位置归一条 {{S first_read_s_donor/records/stops47/STOPS_FINAL.tsv}}。\n- 六路分头写每条的后果和出处，再由一路逐条反驳、一路查漏。反驳出 33 处不对，已改；漏的是一般报错那一类（分解不收敛、缺栏目），补了 8 条，附表里是 G 开头的。\n- 附表是短表。条件原文和更长的说明在长表里，编号相同 {{S first_read_s_donor/records/stops47/STOPS_LONG.md}}。')
p.write_text(t, 'utf-8', newline='\n')
s = N / 'sec2.md'; t = s.read_text('utf-8')
one('{{N 反查用的造数测试，记录在 scratch_1224 的 stops 文件夹}}', '{{S first_read_s_donor/records/stops47/BOUND_SYNTHETIC.txt}}')
one('{{N 草稿副本的四次造数整读，记录在 scratch_1224 的 opt 文件夹}}', '{{S first_read_s_donor/records/stops47/ISOLATION_TRY.txt}}')
s.write_text(t, 'utf-8', newline='\n')
print('ok')
