"""CL436, CL567 ruling (3a9ba98a6a2ddbb825ef2292e7e74487978fa9bb1c72d5e6a06a9aee3ab2c886), points 1 and 2.

Builds, exclusively (never overwriting):
  src/SECTION_12_ITEMS_A_TO_F_r5.md   from r4: the version number in the title, one supersede line, and the three changes
                                      the ruling approved ("all imports" sentence; joint walk order gains 274, 285;
                                      "the only restart case" sentence). Nothing else.
  check/s41_cl559_points_r2.py        from s41: the expectation of item J 3 gains lines 274 and 285 (and the docstring line
                                      that states it); a revision note at the top of the docstring. Nothing else.
  records/D18_items_r4_to_r5.diff, records/D19_s41_to_r2.diff
Every input is checked against its digest first; every anchor must occur exactly once. Nothing is run.
"""
import difflib
import hashlib
import pathlib
import sys

S = pathlib.Path(__file__).resolve().parents[1]


def need(cond, what):
    if not cond:
        print('STOP:', what)
        sys.exit(1)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def edit(text, pairs):
    for old, new in pairs:
        need(text.count(old) == 1, 'anchor %d times: %r' % (text.count(old), old[:60]))
        text = text.replace(old, new)
    return text


def write_new(p, text):
    need(not p.exists(), 'exists ' + p.name)
    with open(str(p), 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)


R4 = S / 'src/SECTION_12_ITEMS_A_TO_F_r4.md'
R5 = S / 'src/SECTION_12_ITEMS_A_TO_F_r5.md'
C1 = S / 'check/s41_cl559_points.py'
C2 = S / 'check/s41_cl559_points_r2.py'
D18 = S / 'records/D18_items_r4_to_r5.diff'
D19 = S / 'records/D19_s41_to_r2.diff'
need(sha(R4) == 'f80be5e21588d86feeee3e212c485f4d4c9f82bc6013e1efb44d76c27a694556', 'r4 digest')
need(sha(C1) == 'a1c849b90d64702fe53da824bf0b4712fa005f4f4b2e8933cc881ca88d961228', 's41 digest')
L01 = S / 'records/L01_ast_imports_joint_main.txt'
need(L01.is_file(), 'L01 present')

OLD_SUP = '第 4 版取代第 3 版（`e6e25c521fbc97bd2dd3a093061a10832c3409ed61149c62c27621b2c26080e0`，未交付）'
line4 = [x for x in R4.read_text(encoding='utf-8').split('\n') if x.startswith(OLD_SUP)]
need(len(line4) == 1, 'supersede line of r4')
SUP5 = ('第 5 版取代第 4 版（`f80be5e21588d86feeee3e212c485f4d4c9f82bc6013e1efb44d76c27a694556`，未交付）：按 CL567'
        '（`3a9ba98a6a2ddbb825ef2292e7e74487978fa9bb1c72d5e6a06a9aee3ab2c886`）改三处，除标题里的版本号外其余逐字不变：'
        'C 段“全部导入”一句改成闭包的说法；导入核对里 joint 子进程的顺序补上 `joint_main.py:274, 285`；D 段“唯一的重启用例”'
        '一句改成提到 `attempt_consumed` 的两处。joint 的导入行按 CL567 第 4 条用语法树列出'
        '（`s12\\records\\L01_ast_imports_joint_main.txt`）。')
items = edit(R4.read_text(encoding='utf-8'), [
    ('## 5 CL549 第 5 节要的六项（第 4 版；', '## 5 CL549 第 5 节要的六项（第 5 版；'),
    (line4[0] + '\n', line4[0] + '\n\n' + SUP5 + '\n'),
    ('joint 不导入 `seed_main`：`joint_main.py:9-23` 与第 218、236、289、308 行是它的全部导入，所以 `seed_main.py:44` 轮不到 joint。',
     'joint 不导入 `seed_main`：joint 进程导入的包内模块（静态闭包 14 个，S41 的 J 项）里没有 `seed_main` 与 `provider`，'
     '也没有一处碰 `sys.path`，所以 `seed_main.py:44` 轮不到 joint。'),
    ('再按 `joint_main.py:218, 236, 289, 308` 的顺序导入', '再按 `joint_main.py:218, 236, 274, 285, 289, 308` 的顺序导入'),
    ('- 唯一的重启用例是：已完成的种子再启动被拒，状态不变（`standin/harness.py:368-378`）。',
     '- `standin` 里提到 `attempt_consumed` 的只有两处：已完成的种子再启动被拒，状态不变（`standin/harness.py:368-378`）；'
     '提供者层面，同一运行根里已有 ACCESS 之后，新建的提供者被拒（`standin/rehearse_real.py:345-350`）。'
     '两处都不是访问之前被拒之后的再启动。'),
])
check = edit(C1.read_text(encoding='utf-8'), [
    ('"""CL436: re-derive what the CL559 additions',
     '"""Revision 2 (CL567, 3a9ba98a6a2ddbb825ef2292e7e74487978fa9bb1c72d5e6a06a9aee3ab2c886, option A). Only the\n'
     'expectation of item J 3 changed: lines 274 and 285 added. It was changed after seeing the first output\n'
     '(s12/records/S41_cl559_points.txt, 1 of 204 failed on this item). The other 203 items are unchanged. Run once, on\n'
     'items r5, gap table r6, process order r3; both outputs are kept.\n\n'
     'CL436: re-derive what the CL559 additions'),
    ('every import line of joint_main.py is in 9-23 or 218, 236, 289, 308.',
     'every import line of joint_main.py is in 9-23 or 218, 236, 274, 285, 289, 308.'),
    ('9 <= k <= 23 or k in (218, 236, 289, 308)', '9 <= k <= 23 or k in (218, 236, 274, 285, 289, 308)'),
])
write_new(R5, items)
write_new(C2, check)
for out, a, b, an, bn in ((D18, R4, R5, R4.name, R5.name), (D19, C1, C2, C1.name, C2.name)):
    d = ''.join(difflib.unified_diff(a.read_text(encoding='utf-8').splitlines(True),
                                     b.read_text(encoding='utf-8').splitlines(True), an, bn, n=0))
    write_new(out, d)
    print('#', out.name, sha(out))
    print(d)
for p in (R4, R5, C1, C2, L01):
    print(sha(p), p.relative_to(S).as_posix())
