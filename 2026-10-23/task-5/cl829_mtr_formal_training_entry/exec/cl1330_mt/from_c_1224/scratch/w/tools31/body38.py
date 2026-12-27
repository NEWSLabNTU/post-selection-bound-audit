"""body38.md, claims38.tsv, claims38_extra.txt, assemble38.py from the 36 files (kept)."""
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
t = (F / 'body36.md').read_text('utf-8')
def sub(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:60], t.count(old))
    t = t.replace(old, new)
sub('任何文件里都没有写下逐窗或逐动作的 FDE。每份记录只许有登记过的数组和名字，多一列、多一串逐窗的数都不过，换个名字也不过 [C70][C12]。',
    '任何文件里都没有写下逐窗或逐动作的 FDE。每份记录里每一项的位置、类型和长度都要对得上清单，多一列、多一串逐窗的数都不过，换个名字也不过 [C70][C12]。')
sub('- 某一项在内存里算错、报错，或写盘两次都失败时，同一个进程可以事后补算、补写，不用再读标签。补完后各文件与没出错时逐字节相同 [C12]。',
    '- 某一项报错，或写盘两次都失败时，同一个进程可以事后补算、补写，不用再读标签。补没补好，以已经写下的文件为准。补完后各文件与没出错时逐字节相同 [C12][C78]。')
sub('首读入口换成 `staged_r7.py`', '首读入口换成 `staged_r8.py`')
sub('|`staged_r7.py` [C05]|', '|`staged_r8.py` [C05]|')
sub('`finish()` 在同一进程里补算、补写|', '`finish()` 在同一进程里补算、补写，先逐窗核对再次打开的 F、C 和抽样索引是不是原来那一份|')
a = t.index('|`check_extra36.py` [C07]')
b = t.index('\n', a)
t = t[:a] + ('|`check_records38.py` [C08]|每颗各份记录的验收。F 和 C 分开给结论，C 没到也不影响 F。除了核对文件头，还用数值核对各份记录是不是同一颗的|\n'
             '|`check_extra38.py` [C07]|合并文件的验收。它从三颗的封存记录把合并重做一遍，要求七个文件逐字节相同；退出记录只有写入时间可以不同|') + t[b:]
sub('对上一件的差异见 `DIFF_staged_r7_from_r3.diff` 和 `DIFF_mtr_sink34_from_31.diff`，对原程序的见 `DIFF_staged_r7_from_original.diff`。',
    '对上一件的差异见 `DIFF_staged_r8_from_r3.diff` 和 `DIFF_mtr_sink34_from_31.diff`，对原程序的见 `DIFF_staged_r8_from_original.diff`。')
sub('**放行件里请加三条。**', '**放行件里请加四条。**')
a = t.index('2. 它不为空时，父进程')
b = t.index('3. 合并之后要调用 `beside()`')
t = t[:a] + '''2. 它不为空时，父进程在一个新的私有文件夹上调用 `finish()`。写盘失败只需补写；标签流里报错的那一项，要把 F、C 的解码输入再打开一遍，这一步不碰标签。再打开的必须是原来那一份，不是就拒绝，原状不变。这时内存多用约 220 MB。补不成的仍留在名单里，等人处理。
3. 结束这一颗的进程之前，先跑 `check_records38.py`。退出码 0 是全收；3 是 F 可收、C 没到；1 是有东西不对，并逐条写明。
''' + t[b:].replace('3. 合并之后要调用 `beside()`', '4. 合并之后要调用 `beside()`', 1)
sub('联合步骤用的文件都由 `staged_r7.py` 自己写出', '联合步骤用的文件都由 `staged_r8.py` 自己写出')
a = t.index('|报错或写盘失败之后能补回来|')
b = t.index('|统计代码、随机流、分母、主表数值不变|')
t = t[:a] + '''|报错或写盘失败之后能补回来|成立。17 处报错逐个补算；四份、七份记录两次写盘都失败，也逐个补写。补算出来又写不进去的，仍算没补好，第二次再补 [C12]。另把写盘失败、报错和各种不对的输入随机排成 64 串，每一步都拿文件核对，没有出错 [C78]|
|补算用的输入不对就拒绝|成立。少一窗、次序不对、换了种子、F 和 C 拿反、抽样索引不同，都拒绝并保持原样 [C12]|
|合并文件里的数就是三颗封存记录给出的数|成立 [C76][C77]。带挪动、换成别的字段或只用一两颗算，表里改一位数，都不过 [C12]|
|每份记录属于这一颗|成立。整份换成别的种子、只换里面的数、各列对调、错开一窗，都不过 [C70]。C 缺了，F 里的损坏照样逐份点名 [C70]|
|正常但少见的文件不误拒|成立。几乎全是小格、邻车很少、只有一颗过门、没有 C，都收 [C12]|
''' + t[b:]
sub('|C 对 F 的四个终点|`staged_r7.py` 的 `paired`|', '|C 对 F 的四个终点|`staged_r8.py` 的 `paired`|')
sub('- 正式的父进程、私有存储和放行检查还没有写。它们要认得三个新成员和四份新记录。',
    '''- 正式的父进程、私有存储和放行检查还没有写。它们要认得三个新成员和四份新记录，还要能收下 `F_product_3` 这样的补写名字和另一个新文件夹。
- 真的 F、C 输入能不能不碰标签就再打开一遍，要等父进程写好才能试。做不到时，标签流里报错的那一项补不回来，主表不受影响。
- 补算和合并验收没有按 5,858 窗的规模跑过。合并验收会重建一次 937 MB 的抽样矩阵。''')
assert not any(x in t for x in ('staged_r7', 'check_extra36', 'check_records36', 'r3.py`') if x != 'r3.py`')
(F / 'body38.md').write_text(t, 'utf-8', newline='\n')
c = (F / 'claims36.tsv').read_text('utf-8')
for a, b in (('staged_r7', 'staged_r8'), ('check_extra36', 'check_extra38'), ('check_records36', 'check_records38'), ('ACCEPTANCE_PLAN_r7', 'ACCEPTANCE_PLAN_r8'), ('PLAN_DIGEST_r7', 'PLAN_DIGEST_r8')):
    c = c.replace(a, b)
c = c.rstrip('\n') + '\nC78\tline\tF:records/r8/finish_streams.txt\tchecks=\n'
(F / 'claims38.tsv').write_text(c, 'utf-8', newline='\n')
(F / 'claims38_extra.txt').write_bytes((F / 'claims36_extra.txt').read_bytes())
(F / 'assemble38.py').write_text((F / 'assemble36.py').read_text('utf-8').replace('body36', 'body38').replace('claims36', 'claims38').replace('assemble36', 'assemble38'), 'utf-8', newline='\n')
print(len(t))
