p = 'check/make_report.py'
t = open(p, encoding='utf-8').read()
a = '同目录的 make_release_unfilled.py 与 make_release_rehearsal.py 是演练副本 [N01]\n'
assert t.count(a) == 1
t = t.replace(a, a + 'SUPERSEDED-OK TO_UTF8.txt 同目录的 TO_UTF8_2.txt 是另一份文件的转码记录，不是后继版本 [N01]\n')
a = '交付的脚本没有因此改动 [N01]。\n'
assert t.count(a) == 1
t = t.replace(a, a + "\n本回报的草稿过闸时被拒过一次，只缺 `TO_UTF8.txt` 的一行同名说明；补了那一行和这一段，别处没动，被拒的输出留底 {sh(S + 'records/GATE_REPORT_1_refused.txt')}。\n")
open(p, 'w', encoding='utf-8', newline='\n').write(t)
