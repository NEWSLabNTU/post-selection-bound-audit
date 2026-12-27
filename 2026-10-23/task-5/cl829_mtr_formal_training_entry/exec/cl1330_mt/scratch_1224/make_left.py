"""Writes the list of what my session left on C:. Sizes from sizes.py (00:5x today). Deletes nothing."""
import re, sys, time
from pathlib import Path
H = Path(__file__).resolve().parent
OUT = Path('D:/Codex/2026-10-23/task-5/cl1343_c_drive_20261224')
S = 'C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad'
def rows(n):
    r = []
    for x in (H / n).read_text('utf-8').splitlines():
        b, k, t, l, p = x.split('\t'); r.append((p, int(b), int(k), t))
    return r
top, w, run = rows('scratchpad.tsv'), rows('w.tsv'), rows('run41.tsv')
every = [r for r in top if r[0] != S + '/w'] + [r for r in w if r[0] != S + '/w/run41'] + run
total = sum(r[1] for r in every)
keep = {S + '/w/run41/v2', S + '/w/run41/gen60', S + '/w/tq', S + '/w/deliver'} | {r[0] for r in w if re.search(r'/w/(known_|varied|verdicts|jr|claims)', r[0])}
def what(p):
    q = p[len(S) + 1:]
    for pat, text in ((r'w/run41/v2$', '这一轮测试用的自造数据和运行目录'), (r'w/run41/gen60$', '这一轮“60 窗父进程”那项测试的目录'), (r'w/tq$', '放行检查那项测试的自造数据'), (r'w/deliver$', '写交付件用的小脚本'),
                      (r'w/(known_|verdicts|jr|claims|varied)', '这一轮还在用的小文件'), (r'w/run41/', '12-23 上午首读父程序的旧自造数据，已换新'), (r'makeup41$', '12-23 上午做自造账本的几版，已换新'), (r'ledger41_|store_|release_', '12-23 上午读账本、私有存放、放行检查的旧测试目录'),
                      (r'w/(ff|t40|big3|try38|ff10)', '12-22 夜里首读字段补充件一到六的测试目录，已交付'), (r'w/review', '首读父程序和第二版的复核目录，结论已写进交付'), (r'review_', '12-22 起草方案时的复核目录，已交付'), (r'w/(final26|dress_|dec_|lab_|tr_|transfer_try|watch|old2|labels|run4)', '第二版首读程序较早几轮的测试目录'),
                      (r'w/(c\d|g\d|k[a-g]$|kf|o1|i\d|p2n|pn|ps_|r2|r3|m\d|s_)', '12-22 下午 08B 和两份 O_CERT 的测试目录，已收尾')):
        if re.match(pat, q):
            return text
    return '较早任务的小脚本、小测试目录'
def gb(b): return '%.2f GB' % (b / 1e9) if b >= 1e8 else '%.1f MB' % (b / 1e6) if b >= 1e5 else '%.0f KB' % (b / 1e3)
win = lambda p: p.replace('/', '\\')
loose = [x for x in (H / 'mine_in_temp.txt').read_text('utf-8').splitlines() if re.match(r'\s*\d+  2026', x) and re.search(r'\.py$|/[ab]$', x)]
with open(OUT / 'LEFT_MTR-WOMD-241_20261224_ALL.tsv', 'x', encoding='utf-8', newline='\n') as f:
    f.write('字节\t文件数\t最后改动\t还要不要\t做什么用的\t完整路径\n')
    for p, b, n, t in sorted(every, key=lambda r: -r[1]):
        f.write('%d\t%d\t%s\t%s\t%s\t%s\n' % (b, n, t, '这一轮交付前要' if p in keep else '不要了', what(p), win(p)))
    for x in loose:
        b, d, h, p = x.split(None, 3)
        f.write('%s\t1\t%s %s\t%s\t%s\t%s\n' % (b, d, h, '不要了', '生成脚本用的一次性小文件', win(p)))
K = sorted((r for r in every if r[0] in keep), key=lambda r: -r[1])
N = sorted((r for r in every if r[0] not in keep), key=lambda r: -r[1])
big = [r for r in N if r[1] >= 3e8]
groups = {}
for r in N:
    if r not in big:
        g = groups.setdefault(what(r[0]), [0, 0, []]); g[0] += r[1]; g[1] += 1; g[2].append(r[0])
o = ['# MTR WOMD（241）会话留在 C 盘的东西', '', 'Tier 0 - 只是一份清单；看错了，删之前还能改。', 'Action: none', '',
     '量于 %s。只读了名字和大小，**一个文件也没有删**。' % time.strftime('%Y-%m-%d %H:%M', time.localtime((H / 'run41.tsv').stat().st_mtime)), '',
     '**合计 %.1f GB，%d 个文件，全在本会话自己的草稿文件夹里。** 其中 %.1f GB 现在就可以删，%.1f GB 要等这一轮交付以后。' % (total / 1e9, sum(r[2] for r in every), sum(r[1] for r in N) / 1e9, sum(r[1] for r in K) / 1e9), '',
     '草稿文件夹是 `%s`。每一条的完整路径在同一文件夹的 `LEFT_MTR-WOMD-241_20261224_ALL.tsv` 里，共 %d 条；下面是归并后的。' % (win(S), len(every) + len(loose)), '',
     '## 一、这一轮交付以前还要', '', '首读准备这一轮今天中午前后交付，交付以后这几条也不要了。', '', '|完整路径|大小|做什么用的|', '|---|---|---|']
for p, b, n, t in K:
    o.append('|`%s`|%s|%s|' % (win(p), gb(b), what(p)))
o += ['', '## 二、不要了，等负责人点头', '', '都是自造数据的测试目录。要留的脚本、输出和结论都在 D 盘的任务文件夹里。', '', '|完整路径|大小|做什么用的|', '|---|---|---|']
for p, b, n, t in big:
    o.append('|`%s`|%s|%s|' % (win(p), gb(b), what(p)))
for k, (b, n, ps) in sorted(groups.items(), key=lambda z: -z[1][0]):
    o.append('|草稿文件夹里另外 %d 条，完整路径见 `_ALL.tsv` 里“做什么用的”同名的各行|%s|%s|' % (n, gb(b), k))
o.append('|`C:\\Users\\12254\\AppData\\Local\\Temp\\` 下的 %d 个一次性小文件，完整路径见 `_ALL.tsv` 末尾|%s|生成脚本用的|' % (len(loose), gb(sum(int(x.split()[0]) for x in loose))))
o += ['', '## 三、不列入删除', '', '- 会话记录、子代理记录、记忆文件：在 `C:\\Users\\12254\\.claude\\projects\\D--Codex-NewsLab-RTX5090----\\`，不动。', '- 应用自己放任务输出的文件夹，1.2 MB，不动。', '',
      '## 四、删的时候要注意', '', '草稿文件夹里有 113 个链接，是测试“遇到链接要拒绝”用的，都指向这个文件夹内部，没有一个指到外面。删的时候只删链接本身，不跟进去。', '',
      '## 五、往后', '', '从现在起，临时产物都写到 `D:\\Codex\\2026-10-23\\task-5\\cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\scratch_1224`。这一轮若还要重跑测试，新的运行目录也放 D 盘。', '']
with open(OUT / 'LEFT_MTR-WOMD-241_20261224.md', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(o))
print('\n'.join(o))
