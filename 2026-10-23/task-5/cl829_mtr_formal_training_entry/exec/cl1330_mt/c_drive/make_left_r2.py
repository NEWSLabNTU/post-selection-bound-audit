"""The second version of the list of what my session left on C:. Same measurement as the first one (00:52), counted again by make_delete.py; new: the wrong sentence is corrected, what goes and what stays.
Usage: make_left_r2.py <deletion script, for the counts> <copies.txt: a line for each folder with copies: folder, files, bytes, digest of MANIFEST.tsv> <folder for the two files>"""
import re, sys, time
from pathlib import Path
T = Path('D:/Codex/2026-10-23/task-5/cl1343_c_drive_20261224')
rows = [x.split('\t') for x in (T / 'LEFT_MTR-WOMD-241_20261224_ALL.tsv').read_text('utf-8').splitlines()[1:]]
S = r'C:\Users\12254\AppData\Local\Temp\claude\s\424216203035\scratchpad'
ent = [(m[1], *map(int, m.group(2, 3, 4, 5))) for m in re.finditer(r"\(r'(.+)', (\d+), (\d+), (\d+), (\d+)\),", Path(sys.argv[1]).read_text('utf-8'))]
big, small = [r for r in rows if int(r[0]) >= 10_000_000], [r for r in rows if int(r[0]) < 10_000_000]
assert [e[0] for e in ent] == [r[5] for r in big] and [e[4] for e in ent] == [int(r[0]) for r in big]
kept = [x.split() for x in Path(sys.argv[2]).read_text('utf-8').splitlines()]
O = Path(sys.argv[3])
gb = lambda b: '%.2f GB' % (b / 1e9) if b >= 1e8 else '%.1f MB' % (b / 1e6) if b >= 1e5 else '%.0f KB' % (b / 1e3)
tot = [sum(e[i] for e in ent) for i in (1, 2, 3, 4)]
with open(O / 'LEFT_MTR-WOMD-241_20261224_r2_DELETE.tsv', 'x', encoding='utf-8', newline='\n') as f:
    f.write('字节\t文件数\t文件夹数\t链接数\t做什么用的\t完整路径\n')
    for e, r in zip(ent, big):
        f.write('%d\t%d\t%d\t%d\t%s\t%s\n' % (e[4], e[1], e[2], e[3], r[4], e[0]))
first = [r for r in big if int(r[0]) >= 3e8]
groups = {}
for r in big:
    if r not in first:
        g = groups.setdefault(r[4], [0, 0]); g[0] += int(r[0]); g[1] += 1
o = ['# MTR WOMD（241）会话留在 C 盘的东西，第二版', '', 'Tier 0 - 只是一份清单；看错了，删之前还能改。', 'Action: none', '',
     '写于 %s。取代 `LEFT_MTR-WOMD-241_20261224.md`，那一份原样留着。**到现在一个文件也没有删。**' % time.strftime('%Y-%m-%d %H:%M'), '',
     '## 一、和第一版不同的地方', '',
     '- **第一版有一句写错了：** “要留的脚本、输出和结论都在 D 盘的任务文件夹里”。写的时候不是这样，有四份复核报告和不少脚本、输出只在 C 盘。',
     '- **现在都搬过去了，分两批。** 第一批是复核报告、发现和反驳的结论，以及交付和报告点名的文件。复核的会话又指出还漏了一些只在运行目录里的小文件，所以第二批把要删的条目里 3 MB 以下、D 盘还没有的都搬了。',
     '- 复制后两边各读一遍，SHA-256 逐份相同：', '',
     '|D 盘文件夹（在 `D:\\Codex\\2026-10-23\\task-5\\cl829_mtr_formal_training_entry\\exec\\cl1330_mt` 下）|份数|大小|那里 `MANIFEST.tsv` 的 SHA-256|', '|---|---|---|---|',
     *['|`%s`|%s|%.1f MB|`%s`|' % (x[0], format(int(x[1]), ','), int(x[2]) / 1e6, x[3]) for x in kept], '',
     '- 您点名的四份 `review_free.md`、`review_labels.md`、`review_stops.md`、`review_walk.md` 在 `from_c_1224\\scratch\\w\\review26`。',
     '- 逐份的摘要、大小、原路径在各自的 `MANIFEST.tsv` 里。要查 C 盘哪个文件对应 D 盘哪个，看同处的 `c_drive\\WHICH_D_FILE_STANDS_FOR_WHICH_C_FILE.tsv`。它有一部分行指向 `scratch_1223` 和 `scratch_1224`，这两个文件夹也要留着。',
     '- **没有搬的：** 自造数据、用它跑出来的 3 MB 以上的文件，还有 60 KB 以上的自造数组。生成它们的脚本在 D 盘，要的话能重做。',
     '- **只删 10 MB 以上的。** 小的都留着。这一轮测试用的 4.4 GB 已经不用了，一起删。', '',
     '## 二、要删的：%d 条，%.2f GB' % (len(big), tot[3] / 1e9), '',
     '全在 `%s` 里，都是测试目录。逐条的完整路径在同一文件夹的 `LEFT_MTR-WOMD-241_20261224_r2_DELETE.tsv`，删除脚本里写死的就是这 %d 条。合计 %s 个文件、%s 个文件夹（不算条目本身）、%d 个链接。' % (S, len(big), format(tot[0], ','), format(tot[1], ','), tot[2]), '',
     '“10 MB”按 10,000,000 字节算；最小的一条是 %s 字节。' % format(min(int(r[0]) for r in big), ','), '',
     '|完整路径|大小|做什么用的|', '|---|---|---|']
o += ['|`%s`|%s|%s|' % (r[5], gb(int(r[0])), r[4]) for r in first]
o += ['|另外 %d 条，见 `_r2_DELETE.tsv`|%s|%s|' % (n, gb(b), k) for k, (b, n) in sorted(groups.items(), key=lambda z: -z[1][0])]
o += ['', '## 三、留着的', '',
      '- 小于 10 MB 的 %d 条，合计 %s，见第一版的 `_ALL.tsv`。' % (len(small), gb(sum(int(r[0]) for r in small))),
      '- 会话记录、子代理记录、记忆文件、应用自己的任务输出，都不动。', '- 别的会话、系统和应用程序的文件，都不动。', '',
      '## 四、怎么删', '',
      '用删除脚本，只运行一次。脚本的路径和 SHA-256 写在合并交付里，等读过、负责人回“删”以后才跑。要删的条目里有 %d 个链接，都指向草稿文件夹内部；脚本只删链接本身。' % tot[2], '- 本机空间：删完大约多出 %s。' % gb(tot[3]), '']
with open(O / 'LEFT_MTR-WOMD-241_20261224_r2.md', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(o))
print('\n'.join(o))
