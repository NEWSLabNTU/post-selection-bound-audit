"""body11.md from body10.md: the section on the reviews written anew from the fourth round on, and what edit25 changed. {{LAST}} = the last look."""
from pathlib import Path
S = Path(__file__).parent
t = (S / 'body10.md').read_text('utf-8')
i, j = t.index('第四轮两个会话，今天傍晚才回：'), t.index('**第四、第五轮的改动都在 241 试跑之后。**')
t = t[:i] + """第四轮起，今天傍晚到晚上，专看一段：进程死了以后，怎么从已封存的记录接手。每轮换一个会话，看上一轮的改动。

- **第四轮 5 条，都已改。** 最要紧的一条：F 的记录都已封存，进程却死在算 C 的时候，这一颗原来接不回来。现在 F 能接回来；C 就没有了，要人放行才交接 [C17][C18][C19][C20][C39]。
- **第五轮 5 条，都已改。** 旁边某份记录坏了一个字节，这一颗就再也接不上；备用盘没有挂上时，程序不说就让人放行；第二次补交接时，漏报 C 没有了；一种交接文件会让合并永远起不来；没有记下来的失败次数，没有写明 [C46][C47][C48][C49][C50]。
- **第六轮 5 条，都已改。** 多数是进程死了、同时又坏了或少了一个文件：F 或 C 的主记录不见了，状态文件或日志坏了一个字母，备用盘整个没挂，第二次重算死在半路 [C65][C66][C67][C68][C69][C70]。
{{LAST}}
另有两个会话核这份正文，20 条和 16 条，都照改了。

""" + t[j:]


def change(*pairs):
    global t
    for a, b in pairs:
        assert t.count(a) == 1, (t.count(a), a[:80])
        t = t.replace(a, b)


change(
 ("请了没有参与编写的会话，分六轮看。", "请了没有参与编写的会话，分七轮看。"),
 ("**第四、第五轮的改动都在 241 试跑之后。**", "**第四轮起的改动都在 241 试跑之后。**"),
 ("我改成带文件的 `unit24.py` 重跑。", "我改成带文件的 `unit25.py` 重跑。"),
 ("|程序写明是哪一份（`STATE` 的 `changed` 一栏），要人放回话。备用盘没有挂上时，程序会先说：把盘挂好再给一次同一条命令，不要急着放行|走过 [C46][C47][C48]|",
  "|程序写明是哪一份（`STATE` 的 `changed` 一栏），要人放回话。坏的是状态文件，就跳过它、用前一份，也写明。备用盘没有挂上时，程序会先说：把盘挂好再给一次同一条命令，不要急着放行。盘真的没了，要在原路径建一个空的私有文件夹（0700），再给一次|走过 [C46][C47][C48][C66][C70]。盘真的没了那一种没有走|"),
)
(S / 'body11.md').write_text(t, 'utf-8', newline='\n')
c = (S / 'claims.py').read_text('utf-8')
c = c.replace('state24_', 'state25_').replace("fin('unit24'", "fin('unit25'")
if 'C65' not in c:
    a = "rows['C63'] ="
    assert c.count(a) == 1
    c = c.replace(a, ''.join("rows['C%d'] = fin('state25_%s', 'failed=0')\n" % x for x in ((65, 'noF'), (66, 'statekey'), (67, 'digit'), (68, 'logline'), (69, 'stages'), (70, 'mount'))) + a)
(S / 'claims.py').write_text(c, 'utf-8', newline='\n')
r = S / 'round7.py'
r.write_text((S / 'round5.py').read_text('utf-8').replace('body10.md', 'body11.md').replace('{{ROUND5}}', '{{LAST}}').replace('fifth round', 'last look').replace('round5.py', 'round7.py'), 'utf-8', newline='\n')
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/INTERFACE.md')
t = p.read_text('utf-8')
if 'passed_over' not in t:
    for a, b in (("their digest stays the one of the last STATE or of their line; spare:", "their digest stays the one of the last STATE or of their line, for the journals F and C the one in the header of their product;\n"
                  "      passed_over: STATE files that are damaged or contradict a file and its line, the one before them is used; spare:"),
                 ("Where something is open, changed or unlogged, or the acceptance refuses, it takes", "Where something is open, changed, unlogged or passed_over, or the acceptance refuses, it takes")):
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    a = "    The parent holds LOCK; a second parent ends with another_parent_is_running."
    assert t.count(a) == 1
    p.write_text(t.replace(a, a + "\n    folder_absent, folder_rights, folder from the parent: the folder above root, or spare_root. A spare disk lost for good: an empty folder of the user, 0700, at\n"
                 "      spare_root, then the same line; what lay there is named and a person is asked."), 'utf-8', newline='\n')
print(len(t))
