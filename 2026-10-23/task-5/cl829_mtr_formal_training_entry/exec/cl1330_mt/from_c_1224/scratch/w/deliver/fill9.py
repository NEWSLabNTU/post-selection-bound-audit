"""body9.md from body8.md: what edit24 changed, and tags where the gate asked for one."""
import re
from pathlib import Path
S = Path(__file__).parent
t = (S / 'body8.md').read_text('utf-8')


def change(*pairs):
    global t
    for a, b in pairs:
        assert t.count(a) == 1, (t.count(a), a[:80])
        t = t.replace(a, b)


change(
 ("例如标签格式不对、两套拟合超出容差。", "例如标签格式不对、两套拟合超出容差 [C36][C43]。"),
 ("都齐、验收也过，就自己接下去；有缺项或验收不过，要人放一份补交接的回话。验收没跑出结论时，放回话也没有用，再给一次同一条命令|走过 [C17][C18][C34][C38]|",
  "都齐、验收也过，就自己接下去；有缺项、有记录损坏或验收不过，要人放一份补交接的回话。验收没跑出结论时，放回话也没有用，再给一次同一条命令|走过 [C17][C18][C34][C38]|\n"
  "|补交接时发现某份已封存的记录坏了或不见了|`F_product` 坏了，这一颗接不上；别的记录坏了，只少那一份|程序写明是哪一份（`STATE` 的 `changed` 一栏），要人放回话。备用盘没有挂上时，程序会先说：把盘挂好再给一次同一条命令，不要急着放行|走过 [C46][C47][C48]|"),
 ("放好回话再给一次。\n", "放好回话再给一次 [C17]。\n"),
 ("**标签读过、结果还没算完时回 `end`，这一颗就花掉了，不要拿它来“先停一停”。** `F_product` 没写进去时只有 `finish` 和 `end`，没有 `accept`。",
  "**标签读过、结果还没算完时回 `end`，这一颗就花掉了，不要拿它来“先停一停”。** `F_product` 没写进去时只有 `finish` 和 `end`，没有 `accept` [C88]。"),
 ("多写一栏就会被拒；要写的话", "多写一栏就会被拒 [C12]；要写的话"),
 ("这一颗就没有 C，标签还在内存里也不重试。", "这一颗就没有 C，标签还在内存里也不重试 [C40]。"),
 ("标注里没有名单之外的窗，物体编号是文字。哪一件不对，这一颗就花掉，`stage` 也救不回来。", "标注里没有名单之外的窗，物体编号是文字。哪一件不对，这一颗就花掉，`stage` 也救不回来 [C43]。"),
 ("断电、重启或进程被系统结束，这一颗都救不回来。", "断电、重启或进程被系统结束，这一颗都救不回来 [C36]。"),
 ("验收输出里还可能有某一支在几个窗动作这样的个数。", "验收输出里还可能有某一支在几个窗动作这样的个数 [C30]。"),
 ("七种情形都试过 [C17][C18][C19][C20][C39]。", "七种情形都试过 [C17][C18][C19][C20][C39]。"),
 ("**第四轮的改动在 241 试跑之后。**", "**第四、第五轮的改动都在 241 试跑之后。**"),
 ("我改成带文件的 `unit23.py` 重跑。", "我改成带文件的 `unit24.py` 重跑。"),
)
(S / 'body9.md').write_text(t, 'utf-8', newline='\n')
print(sorted(set(re.findall(r'\{\{[A-Z0-9_]+\}\}', t))), len(t))
c = (S / 'claims.py').read_text('utf-8')
if 'C88' not in c:
    for a, b in (
     ("fin('unit23', 'failed=0')", "fin('unit24', 'failed=0')"),
     ("rows['C63'] =", "rows['C43'] = fin('run41_numbers', 'checks=8 failed=0')\nrows['C46'] = fin('state24_damaged', 'failed=0')\nrows['C47'] = fin('state24_gone', 'failed=0')\n"
                       "rows['C48'] = fin('state24_noroot', 'failed=0')\nrows['C49'] = fin('state24_back', 'failed=0')\nrows['C50'] = fin('state24_noC', 'failed=0')\n"
                       "rows['C88'] = ('line', 'Q:code/seed41.py', \"('finish', 'accept', 'end') if staged.kept(out.receipts, 'F_product') else ('finish', 'end')\")\nrows['C63'] ="),
     ("rows['C18'] = fin('state23_sealed', 'failed=0')", "rows['C18'] = fin('state24_product', 'failed=0')"),
    ):
        assert c.count(a) == 1, a
        c = c.replace(a, b)
    c = c.replace('state23_', 'state24_')
    (S / 'claims.py').write_text(c, 'utf-8', newline='\n')
