from pathlib import Path
p = Path('scratch_1224/tk/watch_r3.py'); t = p.read_text('utf-8')
i = t.index("它们不进任何一张表，缺了、坏了都不拦这一颗。"); j = t.index("\\n\\n**06 有一处不是，就停下报负责人。**'", i)
t = t[:i] + ("它们不进任何一张表。`F_gain`、`F_pick` 缺了、坏了都不拦这一颗 {{L check_records42.py | beside everything: they refuse nothing}}；`F_decision` 缺了不拦，在而不对，照别的记录一样拒收。"
             "查看脚本印这三种情形：缺了（`is absent`）、不能用（`is NOT TO BE USED`）、整段重算以后与先前的不同（`came out otherwise`），都带着 `TELL THE OWNER, no reason to stop`。它们不算有事，不停，但在起下一颗之前报给负责人。"
             "只印名字，不印原因，因为原因可能说出标签的事；原因写在 `CHECK` 里，三颗都读完以前不去翻 {{S watch/look41.py}}。") + t[j:]
p.write_text(t, 'utf-8', newline='\n')
