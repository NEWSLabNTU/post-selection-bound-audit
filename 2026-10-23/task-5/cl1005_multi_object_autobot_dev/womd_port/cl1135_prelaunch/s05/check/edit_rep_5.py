import re
p = 'check/make_report.py'
t = open(p, encoding='utf-8').read()
i = t.index('请由负责人发给 Codex：\n\n```text\n')
j = t.index('```\n', i + len('请由负责人发给 Codex：\n\n```text\n')) + 4
print(t[i:j])
t = t[:i] + "请由负责人发给 Codex：\n\n`T5\\\\{win(REQ)}`，{H(REQ)} {sh(REQ)}。\n" + t[j:]
a = "本回报的草稿过闸时被拒过一次，只缺 `TO_UTF8.txt` 的一行同名说明；补了那一行和这一段，别处没动，被拒的输出留底 {sh(S + 'records/GATE_REPORT_1_refused.txt')}。"
assert t.count(a) == 1
t = t.replace(a, "本回报的草稿过闸时被拒过两次，都只涉及标注：缺 `TO_UTF8.txt` 的一行同名说明；第 5 节请求文件的摘要那一行没有标签。补了说明，把那一行改成带标签的写法，加了这一段，别处没动，被拒的输出留底 {sh(S + 'records/GATE_REPORT_1_refused.txt')}{sh(S + 'records/GATE_REPORT_2_refused.txt')}。")
open(p, 'w', encoding='utf-8', newline='\n').write(t)
