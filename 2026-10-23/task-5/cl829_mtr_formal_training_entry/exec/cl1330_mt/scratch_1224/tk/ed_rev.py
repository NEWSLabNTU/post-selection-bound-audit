"""The paragraph on the fourth review. Usage: ed_rev.py  (the numbers are asked of the result files)"""
import re
from pathlib import Path
M = Path(__file__).resolve().parents[2]
D, O = M / 'scratch_1224/cand/r6', M / 'first_read_two_kept/records/review4'
first = lambda n: (O / n).read_text('utf-8').splitlines()[0]
got = {}
for n in ('closing_two_versions', 'live_two_versions', 'live_with_the_two'):
    m = re.match(r'[AB] compared (\d+), the same (?:decision )?(\d+), different (\d+)$', first(n + '.txt'))
    got[n] = tuple(map(int, m.groups()))
    print(n, got[n])
assert all(a == b and c == 0 for a, b, c in got.values()), got
s = (O / 'closing_with_the_two_sorted.txt').read_text('utf-8').splitlines()
nat, hand = (tuple(map(int, re.match(r'.*: compared (\d+), the same (\d+), different (\d+)$', x).groups())) for x in s[:2])
kinds = [x.split('|') for x in s if re.match(r' *\d+  natural \|', x) and not x.endswith('| the same')]
print('natural', nat, 'by hand', hand, kinds)
assert s[2] == 'not there 0' and all(x[1].strip() == 'names in unlogged' for x in kinds)
E = lambda n: '{{E first_read_two_kept/records/review4/%s.txt | %s}}' % (n, first(n + '.txt'))
c = lambda n: format(got[n][0], ',')
t = (D / 'sec_tests.md').read_text('utf-8')
old = '最后一轮看的就是现在这一版。@REV4@\n'
assert t.count(old) == 1
new = '''最后一轮看的就是现在这一版：
  - **一位读程序**：他把改过的条件与 13:24 那一版逐条对，除这两份新记录以外没有找到不同 {{E first_read_two_kept/records/review4/reading.txt | No difference found}}。他列为必须改的有一条：整段重算过两次时，问句里的 `given again` 分不出是哪一次。我改在查看脚本里，它现在把文件夹名一起印出来 {{L watch/look41.py | accept hands over what lies in}}；**程序没有动**。他另外几条关于措辞的，也改在查看脚本和看守说明里。
  - **一位比状态**：测试程序是他写的，大的几组由我分份跑，跑之前改过测试程序自己的一处读法。进程死了以后补交接，%s 种状态，两版答得一样 %s；活着的时候 %s 种，也一样 %s。再给这两份新记录加上各种毛病：活着 %s 种，全不变 %s；补交接 %s 种，问不问人、放行哪一段都不变，其中 %s 种的问句里多点了一份登记要的记录没有日志行，点得对 %s。只有把别处的同名文件手工拷进来，才会改变结果；看守说明里写了不许拷。用的是造的小记录，验收由替身回答。
''' % (c('closing_two_versions'), E('closing_two_versions'), c('live_two_versions'), E('live_two_versions'), c('live_with_the_two'), E('live_with_the_two'), format(nat[0], ','), nat[2], '{{E first_read_two_kept/records/review4/closing_with_the_two_sorted.txt | %s}}' % s[0])
t = t.replace(old, new)
old = '- 没有改、照实写在这里的：两处独立的毛病凑在一起时'
assert t.count(old) == 1
t = t.replace(old, '- 没有改、照实写在这里的第一处：负责人为补交接说的那句话，认的是当时那份状态文件；说过以后、补上以前，`F_gain` 或 `F_pick` 的文件又变了，那句话也作废，要再说一句。看守说明里写了不要动那几份 {{L seed41.py | hold = the digest of that state}}。\n- 第二处：两处独立的毛病凑在一起时')
(D / 'sec_tests.md').write_text(t, 'utf-8', newline='\n')
v = (D / 'values.txt').read_text('utf-8')
(D / 'values.txt').write_text(re.sub(r'^REV4=.*\n', '', v, flags=re.M), 'utf-8', newline='\n')
