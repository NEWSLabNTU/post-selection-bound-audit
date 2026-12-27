from pathlib import Path
import sys
p = Path(sys.argv[1]); t = p.read_text('utf-8')
R = [("{{L release41.py | root\\'s receipts do not prove ## 1}}", "{{L release41.py | whether every shard is there}}"),
     ("{{L check_records42.py | F_decision, F_gain and F_pick ## 1}}", "{{L check_records42.py | beside everything: they refuse nothing}}"),
     ("一共 13 个。`/home/thsxw` 下十个：`mtr_womd_first_read_5`、`mtr_womd_first_read_4`、", "一共 12 个。`/home/thsxw` 下九个：`mtr_womd_first_read_5`、")]
for a, b in R:
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
