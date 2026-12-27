"""Three wording changes in the refused, undelivered draft REPORT_CL1069_B1_RESULT_20261213.md.  usage: python -B fix_b1_report.py"""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'REPORT_CL1069_B1_RESULT_20261213.md'
s = p.read_bytes().decode('utf-8')
for a, b in (('写于 2026-12-13 14:49，', '写于 {{NOW}}，'), ('结束记录写于 12-13 13:58:47 [C02]', '结束记录的文件时间是 12-13 13:58:47 [C02]'),
             ('诊断见另一份回报 [C09]。08 还没有开训 [C08]。', '诊断见另一份回报 [C09]。修好后，第二次验收 14:59:16 开始 [C25]。'),
             ('进程数改成 1、8、16，结果逐位相同 [C18][C19]。', '进程数改成 1、8、16，结果逐位相同 [C18][C19]；其中 1 个进程只比了 964 个动作 [C18]。'),
             ('\nN01 | nocode', '\nC25 | output | T5\\cl829_mtr_formal_training_entry\\exec\\mig08_accept_r2_20261213\\records\\arm_r2_02.txt | regex ^\\{"event": "ACCEPT_START", "pid": 2678443, "t": "2026-12-13T14:59:16\\+08:00", .+$ | exactly 1\nN01 | nocode')):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
p.write_bytes(s.encode('utf-8'))
