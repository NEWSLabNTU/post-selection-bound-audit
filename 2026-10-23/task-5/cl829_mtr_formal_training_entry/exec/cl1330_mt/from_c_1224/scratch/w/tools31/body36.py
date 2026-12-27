"""body36.md from body35.md: new file names, what the repair adds, the decision on the replicate means."""
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
t = (F / 'body35.md').read_text('utf-8')


def sub(old, new, n=1):
    global t
    assert t.count(old) == n, (t.count(old), old[:70])
    t = t.replace(old, new)


sub('- 任何文件里都没有逐窗或逐动作的 FDE。每份记录只许有登记过的数组，多一列就不过 [C70]。',
    '- 任何文件里都没有写下逐窗或逐动作的 FDE。每份记录只许有登记过的数组和名字，多一列、多一串逐窗的数都不过，换个名字也不过 [C70][C12]。但其中一部分可以倒推出来，见第二节第 1、2 条。\n'
    '- 某一项在内存里算错、报错，或写盘两次都失败时，同一个进程可以事后补算、补写，不用再读标签。补完后各文件与没出错时逐字节相同 [C12]。')
i, j = t.index('## 二、请统筹看的五处'), t.index('4. **没过可用性门的那一颗。**')
t = t[:i] + '''## 二、请统筹看的五处

1. **登记补充签字之前，请定 2,000 次逐次均值留不留。** 补充件四要求存这 2,000 个均值。抽样索引是公开固定的，所以它们等于 2,000 个线性方程。某一项不为零的窗少于 2,000 个时，逐窗的值可以精确解出。复核者用 5,858 个自造窗试过：有 1,500 或 1,950 个窗含六条之外的候选时，H、Hdel 的逐窗值全部解出；这样的窗有 4,500 个时，H、Hdel 解不出，W4、W2 仍能解出 [C75]。真实数据里这样的窗有多少，我不知道。
   - 甲：留着，只放私有区，登记里写明“可以倒推出逐窗值”。我建议这样，因为下一条说的 ADE 已经能给出更多，去掉它们换不来保密。
   - 乙：不存，合并带也不出，改用修订 02 自己的标准误上界。
2. **去掉 FDE 之后，两份日志仍等同于标签，只能留私有区。** 登记点名允许写的逐动作 ADE、概率加权 ADE 和顺序对照 ADE，配上已知的预测轨迹，能把一个窗的未来 3 秒整条解出来。复核者试了自造数据的两个窗，误差都小于 0.001 毫米 [C58]。这些列是登记要的，我没有动。放行件里不要写“日志不含真值信息”。
3. **终点误差的合并比签过的修订多两样，请写进登记补充。** 修订 02 只合并 `W4_FDE` 和 `W2_FDE`，也不出区间 [C57]。补充件四要求五项都合并，并出场景重抽样带。我照补充件四做了；签字文本要写明这一差别，否则两份文件对不上。
''' + t[j:]
sub('只写 MTR 不同的部分|', '只写 MTR 不同的部分|')
sub('标签流里把所需的量留在内存，流走完后计算，每颗多写 `F_projection`、`F_profile`、`F_endpoint`、`C_profile` 四份记录。读标签之前先核对登记文件，缺一份或多一个字节就停，什么都没读|',
    '标签流里把所需的量留在内存，流走完后计算，每颗多写 `F_projection`、`F_profile`、`F_endpoint`、`C_profile` 四份记录。读标签之前先核对登记文件，缺一份或多一个字节就停，什么都没读。`finish()` 在同一进程里补算、补写|')
sub('三个新成员的验收，和每颗各份记录的验收。缺什么逐条点名|', '三个新成员的验收，和每颗各份记录的验收。前者从三颗的封存记录重算一遍，要求与成员完全相等，区间和带也在内；后者核对记录是否属于这一颗、这两份日志。缺什么逐条点名|')
i, j = t.index('**放行件里请加两条。**'), t.index('## 四、自造数据的结果')
t = t[:i] + '''**放行件里请加三条。**

1. 父进程在 `unfinished(out)` 返回空之前，不能结束这一颗的进程。它列出还没存好的记录和报错的分析。
2. 它不为空时，父进程在一个新的私有文件夹上调用 `finish()`。写盘失败只需补写；标签流里报错的那一项，要把 F、C 的解码输入再打开一遍，这一步不碰标签。补不成的仍留在名单里，等人处理。
3. 合并之后要调用 `beside()`。漏调时主表不受影响，验收不过 [C12]。

''' + t[j:]
sub('|哪一段报错都不影响别的表，不要求再读|成立。投影、第 12b 项、终点误差共 14 处人为报错，写盘两次都失败也试过 [C12]|',
    '|哪一段报错都不影响别的表，不要求再读|成立。投影、第 12b 项、终点误差共 17 处人为报错 [C12]|\n'
    '|报错或写盘失败之后能补回来|成立。17 处报错逐个补算；四份、七份记录两次写盘都失败，也逐个补写。补完后与没出错的那次逐字节相同 [C12]。补算用的输入少一窗或次序不对，拒绝并保持原样 [C12]|\n'
    '|合并文件里的数就是三颗封存记录给出的数|成立 [C76][C77]。带挪动、换成别的字段或只用一两颗算，都不过 [C12]。拿错种子的记录也不过 [C70]|')
sub('途中改掉的自己的错有一处涉及数值', '途中改掉的自己的错，涉及数值的有一处')
for a, b in (('staged_r6', 'staged_r7'), ('endpoint34', 'endpoint36'), ('check_extra34', 'check_extra36'), ('check_records34', 'check_records36')):
    t = t.replace(a, b)
(F / 'body36.md').write_text(t, 'utf-8', newline='\n')
c = (F / 'claims35.tsv').read_text('utf-8')
for a, b in (('staged_r6', 'staged_r7'), ('endpoint34', 'endpoint36'), ('check_extra34', 'check_extra36'), ('check_records34', 'check_records36'),
             ('records/r6/', 'records/r8/'), ('ACCEPTANCE_PLAN_r6', 'ACCEPTANCE_PLAN_r7'), ('PLAN_DIGEST_r6', 'PLAN_DIGEST_r7')):
    c = c.replace(a, b)
old = [l for l in c.splitlines() if l.startswith('C58\t')]
assert len(old) == 1
c = c.replace(old[0], 'C58\tline\tF:records/evidence_r6/g_support3.txt\twindow 15: 219 registered numbers').rstrip('\n')
c += '''
C75\tline\tF:records/evidence_r6/e_solve.txt\tH_FDE     of each of 1950 windows
C76\tline\tF:records/r8/extraA.txt\tcommand
C77\tline\tF:records/r8/extraB.txt\tcommand
'''
(F / 'claims36.tsv').write_text(c, 'utf-8', newline='\n')
(F / 'claims36_extra.txt').write_text((F / 'claims35_extra.txt').read_text('utf-8'), 'utf-8', newline='\n')
a = (F / 'assemble35.py').read_text('utf-8')
(F / 'assemble36.py').write_text(a.replace('35', '36'), 'utf-8', newline='\n')
