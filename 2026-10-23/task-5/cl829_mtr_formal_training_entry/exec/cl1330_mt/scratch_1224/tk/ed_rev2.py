"""The paragraph on the fourth review and what was left as it is. Every number is asked of the result files. Usage: ed_rev2.py <draft folder>"""
import re
import sys
from pathlib import Path
M = Path(__file__).resolve().parents[2]
D, O = Path(sys.argv[1]).resolve(), M / 'first_read_two_kept/records/review4'
lines = lambda n: (O / (n + '.txt')).read_text('utf-8').splitlines()
N = lambda n: tuple(map(int, re.match(r'.*compared (\d+), the same (?:decision )?(\d+), different (\d+)$', n).groups()))
closing, live = N(lines('closing_two_versions')[0]), N(lines('live_two_versions')[0])
assert closing[2] == live[2] == 0
s = lines('closing_with_the_two_sorted')
nat, hand = N(s[0]), N(s[1])
kinds = {x.split('|')[1].strip(): int(x.split()[0]) for x in s if re.match(r' *\d+  natural \|', x)}
assert kinds == {'the same': nat[1], 'names in unlogged': 26, 'answer, second, judged, names in unlogged': 5}, kinds
five = lines('closing_five')
assert five[-1] == '5' and len({re.match(r'## (\w+)\+', x)[1] for x in five if x.startswith('##')}) == 1
bc, bl = lines('beside_lists_closing'), lines('beside_lists_live')
assert bc[1] == bl[1] == 'bad 0 []' and "'compared': %d" % nat[0] in bc[0] and "'compared': 4800" in bl[0]
lw = N(lines('live_with_the_two')[0])
rest = sorted((x.split()[1], int(x.split()[0])) for x in lines('live_with_the_two') if re.match(r' *\d+  closing\.', x))
assert rest == [('closing.folders', 10), ('closing.unrecorded', 25)] and lw[2] == 35, (rest, lw)
bad = N(lines('negative_control')[0])
E = lambda n, t: '{{E first_read_two_kept/records/review4/%s.txt | %s}}' % (n, t)
f = lambda x: format(x, ',')
t = (D / 'sec_tests.md').read_text('utf-8')
old = '最后一轮看的就是现在这一版。@REV4@\n'
assert t.count(old) == 1
new = '最后一轮看的就是现在这一版：\n'
new += '  - **读程序的一位**：改过的条件逐条和 13:24 那一版对，除这两份新记录以外没有找到不同 ' + E('reading', 'No difference found') + '。他列为必须改的有一条：整段重算过两次时，问句里的 `given again` 分不出是哪一次。我改在查看脚本里，它现在把文件夹名一起印出来 {{L watch/look41.py | accept hands over what lies in}}；**程序没有动**。他关于措辞的几条，也改在查看脚本和看守说明里。\n'
new += '  - **比状态的一位**：测试程序是他写的，数字出自我照他的程序分份跑的结果。他自己的报告还没有交，交来若有新东西，我另报。进程活着的那一半，他写好还没跑过，我改了测试程序里一处读法才跑起来。\n'
new += '    - 新旧两版比：进程死了以后补交接，%s 种状态答得全同 %s；活着的时候，%s 种也全同 %s。拿第三轮复核以前那一版来比，%s 种里有 %s 种不同，说明这样比得出差别 %s。\n' % (f(closing[0]), E('closing_two_versions', lines('closing_two_versions')[0]), f(live[0]), E('live_two_versions', lines('live_two_versions')[0]), f(bad[0]), f(bad[2]), E('negative_control', lines('negative_control')[0]))
new += '    - 给两份新记录加上各种毛病：活着 %s 种，问什么、放行哪一段都不变。补交接 %s 种，放行哪一段、收哪些记录都不变 %s；其中 5 种多问了负责人一句，出自同一个底子，见下面第一处 %s。附带的文件夹名单、失败过的尝试的名单有时不同，不影响收什么。\n' % (f(lw[0]), f(nat[0]), E('beside_lists_closing', 'bad 0 []'), E('closing_with_the_two_sorted', '5  natural | answer, second, judged, names in unlogged'))
new += '    - 会改变结果的，只有人手把别处的同名文件拷进来：%s 种里 %s 种 %s。看守说明里写了不许拷。\n' % (f(hand[0]), f(hand[2]), E('closing_with_the_two_sorted', s[1]))
new += '    - 这些用的是造的小记录，验收由替身回答。@REAL@\n'
t = t.replace(old, new)
old = '- 没有改、照实写在这里的：两处独立的毛病凑在一起时'
assert t.count(old) == 1
t = t.replace(old, '- 没有改、照实写在这里的第一处：进程死了以后补交接时，`F_gain` 或 `F_pick` 的文件要是和 `STATE` 里记的不同，程序会另写一份 `STATE` {{S seed41.py}}。负责人先前说过话的，那句话就作废，要再说一句；两块盘的日志里要是还都缺了别的记录那一行，本来不问的也会问一句。都不丢记录，不重读。\n- 第二处：两处独立的毛病凑在一起时')
(D / 'sec_tests.md').write_text(t, 'utf-8', newline='\n')
v = (D / 'values.txt').read_text('utf-8')
(D / 'values.txt').write_text(re.sub(r'^REV4=.*\n', '', v, flags=re.M), 'utf-8', newline='\n')
print('ok', closing, live, nat, hand, lw, bad)
