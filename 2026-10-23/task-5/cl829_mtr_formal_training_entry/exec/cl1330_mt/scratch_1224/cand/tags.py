"""Puts the missing marks into the parts. Each old text must stand there once."""
from pathlib import Path
h = Path(__file__).resolve().parent
E = [('delivery_body.md', '起跑前由我的会话摆|', '起跑前由我的会话摆 {{E candidate/make_candidate43.txt | field science_lock/path}}|'),
     ('delivery_body.md', '最终交付第 96 行点名的其实是三颗各一份；', '最终交付第 96 行点名的其实是三颗各一份 {{E DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | WF-MAIN-CL1313-06-a01/qualification.json`（07、08 同样）}}；'),
     ('part_rule.md', '看一眼就能定。**我建议准。**', '看一眼就能定 {{N 请求许可；转换程序没有打开，这一格不说它写了什么}}。**我建议准。**'),
     ('part_signed.md', '我的证据清单甲1 到甲10 列全了|', '我的证据清单甲1 到甲10 列全了 {{E EVIDENCE_MTR_WOMD_FIRST_READ_20261224.md | S_donor 用的供体场景选中了哪个替换}}|'),
     ('part_watch.md', '脚本照样给 0。', '脚本照样给 0 {{L watch/look41.py | (free < 1 or not safe and free < 5)}}。'),
     ('part_watch.md', '主表可能没有写出来，马上报|', '主表可能没有写出来，马上报 {{L joint41.py | return 0 if p.returncode in (0, 2, 3) else 1}}|'),
     ('part_watch.md', '合起来约 170 GB。', "合起来约 170 GB {{E scratch_1224/cand/watch/toy_watch_page_run01.txt | {'F': 2, 'C': 1, 'O': 1, 'O_CERT': 1}}}。"),
     ('part_watch.md', '进程结束以后自己算|', '进程结束以后自己算 {{N 记录的要求，不是代码断言；出处是证据清单丙2、丙4、丙11}}|')]
for f, a, b in E:
    p = h / f
    s = p.read_text('utf-8')
    assert s.count(a) == 1, (f, a, s.count(a))
    p.write_text(s.replace(a, b), 'utf-8', newline='\n')
