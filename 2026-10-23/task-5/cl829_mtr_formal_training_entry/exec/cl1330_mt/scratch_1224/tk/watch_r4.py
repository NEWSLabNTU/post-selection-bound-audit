"""Body of the fourth form of the watch page out of the third. Usage: watch_r4.py <body of the third> <out>"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text('utf-8')
R = [
    ("第三版，代替 12-24 的第二版", "第四版，代替 12-24 的第二版（第三版没有交付过）"),
    ("三份不进表的记录", "三份另记的记录"),
    ("它们不进任何一张表。`F_gain`、`F_pick` 缺了、坏了都不拦这一颗", "它们不进主表、补充表和合并；`F_decision` 供读后按投影分档的那张表用。`F_gain`、`F_pick` 缺了、坏了都不拦这一颗"),
    ("查看脚本印这三种情形：缺了（`is absent`）、不能用（`is NOT TO BE USED`）、整段重算以后与先前的不同（`came out otherwise`），都带着 `TELL THE OWNER, no reason to stop`。",
     "查看脚本印这几种情形：缺了（`is absent`；后面写着 `but it was sealed` 的，是封存过，在先前那一段的文件夹里）、不能用（`is NOT TO BE USED`）；`F_gain`、`F_pick` 还有三种：整段重算以后与先前的不同（`came out otherwise`）、封存以后坏了或没了（`was damaged or is gone`）、没有日志行（`has no line in the log`）。都带着 `TELL THE OWNER, no reason to stop`。"),
    ("|`C_failed` {{S seed41.py}}|`stage`、`accept`|", "|`C_failed` {{S seed41.py}}|`stage`、`accept`|写着 `counts` 时，那一句说的是回 `accept` 会放行哪一份 F：`sealed first` 是先封存的，`given again` 是重算的；都不带 C {{L seed41.py | keeps = 'the F %s, without C'}}。"),
    ("只有 `F_decision`、`F_gain`、`F_pick` 不同时，程序不停在这里，名字只写进 `differs` {{L seed41.py | def weighs(}}。", "只有 `F_gain`、`F_pick` 不同时，程序不停在这里，名字只写进 `differs` {{L seed41.py | def weighs(}}；`F_decision` 不同，照登记的各份一样停。"),
    ("在 C 停下以后，是先封存的那份，不带 C；", "在 C 停下以后，写着 `without C`，不带 C，是先封存的还是重算的看那一句；"),
    ("`CHECK` 说没有 `F_decision`、`F_gain` 或 `F_pick`，就是没有写成，不是放在别处；那时已经补不了，照记这一颗缺这一份。", "`CHECK` 说没有 `F_decision`、`F_gain` 或 `F_pick`，是说交接出去的文件夹里没有。先看查看脚本 `sealed:` 那一行有没有这个名字：有，就在先前那一段的文件夹里，只记下，不去翻；没有，就是没有写成，那时已经补不了，照记这一颗缺这一份。"),
]
for a, b in R:
    if t.count(a) != 1:
        sys.exit('%d times: %s' % (t.count(a), a[:80]))
    t = t.replace(a, b)
Path(sys.argv[2]).write_text(t, 'utf-8', newline='\n')
print('ok', len(R))
