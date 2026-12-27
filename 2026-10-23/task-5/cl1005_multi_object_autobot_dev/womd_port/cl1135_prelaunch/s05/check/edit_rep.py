p = 'check/make_report.py'
t = open(p, encoding='utf-8').read()
a = '交付的脚本没有因此改动 [N01]。\n'
assert t.count(a) == 1
open(p, 'w', encoding='utf-8', newline='\n').write(t.replace(a, a + '\n首跑之前，我在电脑上删过一次自己刚生成、还没用过的草稿目录 `s05\\\\stage`，改了两处等待与计数后重新生成；别的文件没有删过 [N01]。\n'))
