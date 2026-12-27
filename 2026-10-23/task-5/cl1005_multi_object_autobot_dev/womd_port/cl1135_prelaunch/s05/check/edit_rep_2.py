p = 'check/make_report.py'
t = open(p, encoding='utf-8').read()
a = '## 4 我自己工具的一处缺陷，已修\n'
assert t.count(a) == 1
t = t.replace(a, '## 4 我自己工具的两处缺陷，已修\n')
a = '交付的脚本没有因此改动 [N01]。\n'
assert t.count(a) == 1
t = t.replace(a, "第二处：电脑上头两份输出是按 GBK 写下的，总核对脚本读不进去就停了 {sh(S + 'records/CHECK_S05_1_decode_error.txt')}。原件改名留底，同样的文字另存 UTF-8，总核对脚本没有改，再跑全部相同 {sh(S + 'records/TO_UTF8.txt')}。\n\n" + a)
open(p, 'w', encoding='utf-8', newline='\n').write(t)
