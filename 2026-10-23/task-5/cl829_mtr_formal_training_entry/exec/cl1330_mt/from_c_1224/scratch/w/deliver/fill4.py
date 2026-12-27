import re
from pathlib import Path
S = Path(__file__).parent
t = (S / 'body5.md').read_text('utf-8')
names = []


def tag(m):
    names.append(m[1])
    return '`{{SHA:%s}}` [C%d]|' % (m[1], 70 + len(names))


t = re.sub(r'`\{\{SHA:([^}]*)\}\}`\|', tag, t)
assert len(names) == 13, names
for a, b in (
 ("先跑 `check`，它只核放行件，什么都不写。", "先跑 `check`，它只核放行件，什么都不写 [C84]。"),
 ("摘要不对、词不认识，程序都不动。\n", "摘要不对、词不认识，程序都不动 [C32]。\n"),
 ("{{L:code/seed41.py|while staged.unfinished(out):}}。只有人的回话能让它往下走|", "{{L:code/seed41.py|while staged.unfinished(out):}} [C85]。只有人的回话能让它往下走|"),
 ("后面的步骤就会拒绝启动。建议", "后面的步骤就会拒绝启动 [C86]。建议"),
 ("只算生产验收，不解除科学锁，没有读真值，没有评分。", "只算生产验收，不解除科学锁，没有读真值，没有评分 [N01]。"),
 ("标签源的接口，只有自造的一种|", "标签源的接口，只有自造的一种 [C87]|"),
 ("|放行期、运行目录、备用目录、三个科学取值|", "|放行期、运行目录、备用目录、各文件在 241 上的位置、三个科学取值|"),
):
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
(S / 'body6.md').write_text(t, 'utf-8', newline='\n')
c = (S / 'claims.py').read_text('utf-8')
if 'C84' not in c:
    a = "(Q / 'claims41.tsv').write_text("
    assert c.count(a) == 1
    add = ''.join("rows['C%d'] = ('sha', 'Q:%s')\n" % (71 + i, n) for i, n in enumerate(names))
    add += """rows['C84'] = ('line', 'Q:code/parent41.py', 'the release alone; nothing is written')
rows['C85'] = ('line', 'Q:code/seed41.py', 'while staged.unfinished(out):')
rows['C86'] = ('line', 'Q:code/release41.py', 'a __pycache__ or an empty folder too many refuses')
rows['C87'] = ('line', 'Q:code/labels41.py', 'label_source_not_attached')
"""
    (S / 'claims.py').write_text(c.replace(a, add + a), 'utf-8', newline='\n')
print('ok')
