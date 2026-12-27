"""body39.md from body38.md (kept): supplement 05, the registration page, the two files the mainline binds, the new names."""
from pathlib import Path
F = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
t = (F / 'body38.md').read_text('utf-8')
for a, b in (('staged_r8', 'staged_r9'), ('projection33', 'projection39'), ('profile33', 'profile39'), ('endpoint36', 'endpoint39'), ('mtr_sink34', 'mtr_sink39'),
             ('check_records38', 'check_records39'), ('check_extra38', 'check_extra39')):
    t = t.replace(a, b)


def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:80])
    t = t.replace(a, b)


def between(a, b, new):
    global t
    i = t.index(a)
    j = t.index(b, i)
    t = t[:i] + new + t[j:]


sub('# MTR WOMD 首读补充件二、答复三、补充件四：合并交付', '# MTR WOMD 首读补充件二、答复三、补充件四、补充件五：合并交付')
sub('答复补充件二 [C53]、答复三 [C55]、补充件四 [C56]。', '答复补充件二 [C53]、答复三 [C55]、补充件四 [C56]、补充件五 [C80]。')
between('## 一、结果', '## 三、改了什么', '''## 一、供登记页换绑的两个文件

|文件|完整路径|SHA-256|
|---|---|---|
|投影与符号，取代 `projection33.py`|`{{PATH:projection39.py}}`|`{{SHA:projection39.py}}` [C62]|
|五个终点误差汇总，取代 `endpoint36.py`|`{{PATH:endpoint39.py}}`|`{{SHA:endpoint39.py}}` [C59]|

两个文件都是第一次交付，此后不再改写；要改就出新文件。旧的 `projection33.py` 和 `endpoint36.py` 留在原处，不再使用。

## 二、结果

- 四样都接在同一次读取里：投影与符号（只算 F）、第 12b 项（F、C 两侧）、五个终点误差汇总（只算 F）、F 和 C 日志去掉逐动作 FDE。自造数据下，三颗的完整路径走到 `complete`，登记措辞齐全 [C10][C11]。
- 最终版程序已对着登记页 [C81] 的 A2、A3、A4、B1 到 B5 逐条核过。五处不符，都已改；没有改不了的。逐条见第四节。
- 主表、补充表、C 状态、统计表与原程序逐字节相同。两份日志去掉 FDE 两列之后，其余各列也逐字节相同 [C10][C11]。
- 任何文件里都没有写下逐窗或逐动作的 FDE。每份记录里每一项的位置、类型和长度都要对得上清单，多一列、多一串逐窗的数都不过，换个名字也不过 [C70][C12]。
- 某一项报错，或写盘两次都失败时，同一个进程可以事后补算、补写，不用再读标签。补没补好，以已经写下的文件为准。补完后各文件与没出错时逐字节相同 [C12][C78]。
- 首读入口换成 `staged_r9.py`，写盘程序换成 `mtr_sink39.py`，替换上一件的 `staged_r3.py` 和 `mtr_sink31.py`。

原先要问统筹的五处，照补充件五第三节办：

1. 2,000 次均值留着，只在每颗的私有记录里，不进合并文件，不外发。
2. F、C 日志等同标签，只留私有区。放行件里不要写“日志不含真值信息”。
3. 五项都合并、合并带是 MTR 新加的，这两点登记页已写明，本件照登记页。
4. 没过门的那一颗：投影不算；第 12b 项和 E、H、Hdel 照算照存，不解读；W4、W2 没有。
5. 站点号 7、并列取最小原始编号、三处不做，都照登记页，等负责人签字。

''')
sub('## 三、改了什么\n', '## 三、改了什么\n')
sub('|五个终点误差汇总。H、Hdel 用读取程序原有的规则，把 ADE 换成 FDE；点值、窗数、标准误和合并用登记的 `womdr/endpoints.py`|',
    '|五个终点误差汇总。H、Hdel 用读取程序原有的规则，把 ADE 换成 FDE；点值、窗数、标准误和合并用登记的 `womdr/endpoints.py`。每颗的记录写下有序窗口清单的摘要，合并时比一次|')
sub('先逐窗核对再次打开的 F、C 和抽样索引是不是原来那一份|', '先逐窗核对再次打开的 F、C（每个输入的三种损失）和抽样索引是不是原来那一份|')
sub('除了核对文件头，还用数值核对各份记录是不是同一颗的|', '除了核对文件头，还用 F 日志重算表里 7 行和投影的几个计数，核对是不是同一颗|')
sub('它从三颗的封存记录把合并重做一遍，要求七个文件逐字节相同；退出记录只有写入时间可以不同|',
    '它从三颗的封存记录把合并重做一遍，要求七个文件逐字节相同；退出记录只有写入时间可以不同。该有的表和 C 侧状态另外单独点一遍，缺了就不过|')
sub('对上一件的差异见 `DIFF_staged_r9_from_r3.diff` 和 `DIFF_mtr_sink39_from_31.diff`，对原程序的见 `DIFF_staged_r9_from_original.diff`。',
    '对上一件的差异见 `DIFF_staged_r9_from_r3.diff` 和 `DIFF_mtr_sink39_from_31.diff`，对原程序的见 `DIFF_staged_r9_from_original.diff`。补充件五带来的改动见 `DIFF_projection39_from_33.diff` 和 `DIFF_endpoint39_from_36.diff`。')
sub('**放行件里请加四条。**', '**放行件里请加五条。**')
sub('4. 合并之后要调用 `beside()`。漏调时主表不受影响，验收不过 [C12]。\n', '''4. 合并之后要调用 `beside()`，并把有 C 的种子告诉写盘程序（`offered`）。漏了哪一样，主表都不受影响，验收不过 [C12]。合并后跑 `check_extra39.py`：0 和 2 是全收，2 表示有些值按小格规则留空；3 是 F 全对、某一颗没有 C；1 是有东西不对，并逐条写明。
5. 第二次打开 F、C 要用同一个读取函数。抽样矩阵按行连续存放。验收和合并用同一个解释器。
''')
between('## 四、自造数据的结果', '|要成立的|结果|', '''## 四、对登记页逐条核对

登记页是 `REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md` [C81]，还没有签字。行号是最终版文件里的。“登记原件”指 `projection_sign\\` 里逐字节照搬的文件。

|登记条目|程序的文件和行号|结论|
|---|---|---|
|A2 站点 7；S1、S5、S6、S7 同一评估集|{{L:projection39.py|SITE = 7}}、{{L:projection39.py|NOTE = (}}|**原来不符，已改。** 说明里原写“与 S1、S2 同一批场景”，依据写的是补充件二|
|A3 第 1 条，每个输入在自己留下的六路里取真实 ADE 最小|{{L:projection39.py|kept = np.take_along_axis}}|相符|
|A3 第 2 条，精确并列取最小原始编号，只用于 S7|{{L:projection39.py|best = np.where}}；登记原件没有动|相符|
|A3 第 3 条，换没有看原始编号；换入、换出另计|{{L:projection39.py|switched=(k != k[0])}}、{{L:projection39.py|entered=~}}、{{L:projection39.py|def identity}}|相符。换入换出的计数按种子给，没有三颗平均|
|A3 第 4 条，首选取全部 64 路，并列取最小编号|{{L:projection39.py|top = p.argmax(1)}}|相符|
|A3 第 5 条，只用 F，每个窗的每个删除|{{L:staged_r9.py|self.paths.add(m,a,y)}}|相符|
|A3 第 6 条，供体用第 12a 项抽到的；两版各用自己的误差方向；摘要不同就算失败|{{L:projection39.py|away = {m: K.ref.unit}}、{{L:projection39.py|if not seq['equal']}}|相符|
|A3 第 7 条，1,000 次，每颗重新起随机流|{{L:projection39.py|order, reps = K.bootstrap}}；登记原件 {{L:projection_sign/frozen/cl485_core.py|np.random.SeedSequence([20261122, 35, site_index])}}|相符|
|A3 第 8 条，四样不做，输出里写明没有|{{L:projection39.py|ABSENT = {}}、{{L:projection39.py|t.update(magnitude_motion=None}}、{{L:projection39.py|note=NOTE, absent=ABSENT}}|**原来不符，已改。** `fixed6` 的理由原写“MTR 没有定义”，登记页说这是取舍；合并文件里原先只在过门的种子下面写，现在写在最上面|
|A3 第 9 条，档位只给首要读数|登记原件 {{L:projection_sign/frozen/cl485_core.py|line = equal_seed_tier(pairs)}}|相符。首选那一版没有档位|
|A3 第 10 条，只出汇总；四窗及以下的格不写值；不写窗名和动作名|{{L:projection39.py|point = PS.publish_point}}、{{L:projection39.py|small = 0 < windows}}|相符|
|A4 种子规则、三选二标签、只有一颗过门时不读|登记原件 {{L:projection_sign/womdr/projection_sign_joint.py|label = words['two']}}、{{L:projection_sign/womdr/projection_sign_joint.py|if n >= 2 and not failed}}|相符|
|A4 档位、种子限定语|登记原件 {{L:projection_sign/womdr/projection_sign_joint.py|tier=summary['tier']}}、{{L:projection_sign/womdr/projection_sign_joint.py|qualifier_text=words}}|相符|
|A4 句式，带 L 的值|{{L:projection39.py|the MTR architecture gave}}|相符|
|A4 K、p、换与没换、供体、区间、句子 K|{{L:projection39.py|out = PJ.build}}|相符。句子 K 要的均值和范围都在文件里，句子由论文写，S1 也是这样|
|A4 读不出时写明原因；结果如何都要印|登记原件 {{L:projection_sign/womdr/projection_sign_joint.py|'reason': REASON['failed']}}；{{L:mtr_sink39.py|('projection', lambda: result.projection)}}|相符。程序给原因，整句由论文写|
|B1 3 秒 FDE，毫米；五项的定义；H、Hdel 按 FDE 重新挑；W4、W2 不重选|{{L:endpoint39.py|norm = lambda x}}、{{L:endpoint39.py|q = items18_k31.cl152_quantities}}、{{L:endpoint39.py|act, k = bool}}|相符|
|B2 第 1 条，首选取全部 64 路|{{L:K/native.py|win=p.argmax(1)}}；{{L:endpoint39.py|end = a.Y[:, FRAME]}}|相符|
|B2 第 2 条，只用 F|{{L:staged_r9.py|self.ends.add(m,a,y)}}|相符|
|B2 第 3 条，E、H、Hdel 每颗都报；W4、W2 只报过门的|{{L:endpoint39.py|if fit is not None}}、{{L:endpoint39.py|failed: archived, not interpreted}}|相符|
|B2 第 4 条，过门种子等权平均；两颗时带标签；不足两颗不合并|{{L:endpoint39.py|for s in passers) / len(passers)}}、{{L:endpoint39.py|label=TWO if}}|相符|
|B3 点值、窗数、跨场景标准误|登记原件 {{L:projection_sign/womdr/endpoints.py|'se_mm': math.sqrt}}|相符|
|B3 2,000 次均值取共用抽样的前 2,000 行；带取 0.025 和 0.975 分位|{{L:endpoint39.py|for row in M[:REPLICATES]}}、{{L:endpoint39.py|np.quantile(x, [.025, .975])}}|相符|
|B3 过门种子的有序窗口清单不同，就没有合并带|{{L:endpoint39.py|order_sha256=C.ids_digest(ids)}}、{{L:endpoint39.py|same = len(}}|**原来不符，已改。** 原来只比窗数。现在每颗写下清单的摘要，合并时比一次；不同时点值留着，带为空，写明原因|
|B4 没有状态，没有阈值，只作描述|{{L:endpoint39.py|NOTE = ('Descriptive only}}|相符。措辞由论文写|
|B5 不写单窗或单动作的 FDE|{{L:staged_r9.py|columns=['ADE','weighted64'}}、{{L:endpoint39.py|doc.update(windows=n}}|相符|
|B5 2,000 次均值只在每颗的私有记录|{{L:endpoint39.py|if k != 'replicates'}}|相符|
|B5 不超过 2,000 个窗不为零时可以解出单窗值|{{L:endpoint39.py|windows or fewer can differ from zero}}|**原来不符，已改。** 程序说明原写“少于 2,000”|
|B5 四窗及以下不写值|{{L:endpoint39.py|replicates=[] if n <= C.SUPPRESS_AT}}、{{L:endpoint39.py|EP.suppressed(n)}}|相符|
|B5 这一项失败不影响别的，不再读|{{L:staged_r9.py|doc=otherwise(}}、{{L:staged_r9.py|doc=dict(status='failed',failure=dict(stage='beside'}}|相符|

第五处不符是依据：三个程序的说明原来引补充件二和补充件四，现在写登记页的 A 部分和 B 部分。第 12b 项不在登记页里，仍引计划和答复三。

补充件五点名的三样，各有必须不过的例子：

|要成立的|不过的例子|
|---|---|
|合并带要求有序窗口清单相同|窗数相同、一颗里两个窗对调：没有带，写明原因，点值不变。少一个窗：什么都不合并 [C12]|
|2,000 次均值不进合并文件|把一串均值放进合并部分，或放进某一颗下面：验收不过 [C12]|
|没做的四样写成没有|四样逐个写成 0，放在写原因的地方或该放数的地方；或删掉其中一条原因：每颗的验收和合并的验收都不过 [C70][C12]|

## 五、自造数据的结果

写着“沿用”的几项没有受这次改动影响，照补充件五用昨晚 23:43 的结果，没有重跑。其余在最终版上重跑过，含一次三颗完整路径。两次的验收计划和脚本摘要都记在开跑之前 [C68][C69][C82][C83]。登记之前在草稿区试跑过，改掉的是测试自身的毛病。联合步骤用的文件都由 `staged_r9.py` 自己写出，没有手工拼的。每颗 25 个窗，每颗一个进程。

''')
sub('|三颗都成立，不设容差 [C60]。', '|（沿用）三颗都成立，不设容差 [C60]。')
sub('|成立 [C61]。删掉这类窗，这一项停下 [C12]|', '|（沿用）成立 [C61]。删掉这类窗，这一项停下 [C12]|')
sub('|117 格与参考程序相符 [C61]，', '|（沿用）117 格与参考程序相符 [C61]，')
sub('都拒绝并保持原样 [C12]|', '只动一个窗里的一个删除，都拒绝并保持原样 [C12]|')
sub('带挪动、换成别的字段或只用一两颗算，表里改一位数，都不过 [C12]|', '带挪动、换成别的字段或只用一两颗算，表里改一位数，都不过 [C12]。主表、补充表、统计表或 C 侧的表写不出来，也不过，并点名 [C12]|')
sub('另用 170 窗走通完整路径，三颗与原程序逐字节相同 [C79]：', '（沿用）另用 170 窗走通完整路径，三颗与原程序逐字节相同 [C79]：')
sub('另加一条耗时和内存：', '（沿用）耗时和内存：')
sub('## 五、更新后的对照表', '## 六、更新后的对照表')
sub('|**已补，只算 F。登记补充待签**|', '|**已补，只算 F。登记页 B 部分，待签**|')
sub('|**已补，只算 F**|', '|**已补，只算 F。登记页 A 部分，待签**|')
sub('## 六、还没有核实的', '## 七、还没有核实的')
sub('- 补算和合并验收没有按 5,858 窗的规模跑过。合并验收会重建一次 937 MB 的抽样矩阵。\n',
    '- `finish()` 没有按 5,858 窗的规模跑过。合并验收在这个规模上由复核者跑过一次：43 秒，内存峰值 1,153 MB，用的是这次改动之前的版本。\n'
    '- 每颗的验收里，有几样只靠文件头认种子，没有用数值核对：另外几组描述臂、折内选择、第 12a 项、执行份额、F 侧第 12b 项，以及 2,000 次均值的行次序。\n')
(F / 'body39.md').write_text(t, 'utf-8', newline='\n')
print(len(t))
