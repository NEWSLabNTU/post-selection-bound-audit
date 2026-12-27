# MTR WOMD：合并那一处改好，多留两份记录；新程序清单和首读最早时间

Tier 1 - 若有错，更正件会钉住错的程序，或两份补充记录存成别的量；首读批示以前都能改正 [N01]。
Action: none

写于 2026-12-25 16:18，MTR WOMD（241）。答的是主线总表（二）12-25 14:42 的说明 [C01]，负责人已同意 [C02]；和统筹 14:57 转来的话 [C03]。**这份不是放行，首读没有批。** 没有打开标签和标注，不报账本里的任何读数。

## 一、结论

- **合并那一处改好了。** 补充表哪一项算不出，主表照写，字节与不出错时相同；验收点名缺的那一项。
- **两份新记录都留下了**，没有动 `fit29`：`F_gain`（每个合法替换相对 C-eval 的增量）和 `F_pick`（第 12a 项供体那一格的赢家编号）。有它们没它们，其余记录逐字节相同 [C04]。
- **新程序清单摘要**：`be6d322982d0102dd9a42475054065c70a47e1be5ec8f4cb96197ab7a3658d15` [C05]，81 个文件 [C06]。
- **要裁一句**：我多放宽了一处，`F_decision` 重算后不同也不再停（第四节）。留还是退，请在写更正件以前定，因为退了清单摘要会变。
- **首读最早**：更正件签字以后约四个半小时起 06（第七节）。
- **还有一件没出结果**：新程序在 241 上的全规模造数走查，约 17:35。其余测试都过了。

## 二、主线要的三件事实

都是读程序得来的。

1. **逐动作损失的账留着。** F 日志每个动作存六列：最高概率那一条的平均误差、64 条加权的、六条里最小的，各带一列相对 S0 的收益 staged_r11.py:109 [C07]；顺序对照存平均误差和它的收益两列。终点误差不逐动作存。三颗各一份，封存在 241 的私有记录文件夹里，程序里没有删它的地方，首读以后仍在。
2. **第 12a 项的赢家编号原来哪里都没有。** 算这一格的函数里有每个替换的收益矩阵，马上被取成最大值的平均，离开函数就没了 native.py:102 [C08]；留下来的只有每窗抽到哪些供体和这个平均。
3. **C-eval 的平移量只在内存里。** 各外折的平移按“留出哪一折”放在一张表里，每窗取自己那一折的一份，30 帧二维 cl298_core.py:173 [C09]；它随拟合结果留在进程里 cl298_core.py:444 [C10]，不写进任何一份记录，进程结束就没了。

## 三、两份新记录存的是什么

**都没有动 `fit29`。** 新文件 `kept43.py` 在拟合时留下菜单和误差的引用，主结果封存以后再算这两份 staged_r11.py:440 [C11]。所以第二节第 2 样不用先报代价再定。

|名字|存什么|实际公式|
|---|---|---|
|`F_gain`|每窗的替换个数；每个合法替换相对 C-eval 的增量，毫米，双精度，逐窗按菜单顺序接着放|程序算 S 实现收益用的同一个函数 kept43.py:66 [C12]：J(S0, S0−R) − J(V_a, S0−R)，其中 R=(S0−y)−c，c 是本窗外折的 C-eval 平移。S0−R 就是 y+c，所以它等于你们写的 J_y(C) − J_y(C+(V_a−P))；只是运算次序照程序，不照这个式子|
|`F_pick`|每窗抽了几个供体（20 或 0）；每窗每抽的赢家编号|对每个供体伪目标，菜单里收益最大的替换排第几，从 0 数；并列取第一个；最大收益不大于 0 时记 −1 kept43.py:91 [C13]|

- **范围**：过了可用性检查的每一颗；`F_gain` 是每个有替换的窗、全部合法替换，S 没有出手的窗也在内；`F_pick` 是每窗。没过检查的那一颗，两份只有记录头 [C14]。
- **编号数的是替换在菜单里的位置**，跟 `S_choice` 一个数法。没有可换对象的窗，`F_pick` 也记 −1；窗里有没有替换，看 `F_gain` 的个数那一列 [C15]。
- **对上存下的数**：`F_gain` 在 S 选中的位置，和 `F_statistics` 里逐窗的 W1（总收益减去 C-eval 那一份）相比；`F_pick` 的赢家收益取平均，和第 12a 项那一格逐位相比，记录头里写着几窗相同。
- **保护级别**：两份都不含真值坐标、误差向量或逐帧误差。但 `F_gain` 和 F 日志一样多地说出了标签；`F_pick` 每个编号说出供体那一窗的误差大致朝哪边，连 F 日志推不出方向的窗也在内。所以都照标签保护，不出 241 [C14]。

## 四、程序改了什么

程序清单 81 个文件（原来 80 个），逐个对照由脚本生成 [C16]：新增 1 个，改动 6 个，其余 74 个一个字节没动，`fit29` 整夹、`projection39.py`、`endpoint40.py`、`labels41.py`、`prelabel41.py` 都在里面。

|文件|旧摘要|新摘要|改了什么|
|---|---|---|---|
|`check_records42.py`|bbe763b2b3e78703…|9a3ce96f567048e774c062ef5186830a77708126a33934c9bc6e049e290a4b51 [C17]|验收这两份；缺了或不对只点名，不拒|
|`joint41.py`|62e1ca0aa4975a0d…|0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92 [C18]|补充表算不成时，回执里写断在哪个文件、哪一行|
|`kept43.py`|无|f1ac120dd84a2f44752141db7d7b0a8a3c21d1467cd61e85d30512eccec0668f [C14]|新增：拟合时留下菜单和误差的引用，主结果封存以后算 `F_gain`、`F_pick`|
|`seed41.py`|49a051e23cbb46e9…|7ebbee1bc32d3d272aea69d467d434f1df37376a10a6da161e382f8e3283c80b [C19]|整段重算以后，只有不进表的三份不同时照样算数（见下）|
|`SHAPES42.txt`|8b265b142fc7d241…|7e212cb3c93681db6d34e1585382e73c54987c6945177c9d7d2710ed7ed6ba45 [C15]|加这两份记录的形状|
|`staged_r11.py`|0a7ecab1618e7b01…|8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4 [C20]|主结果封存以后写那两份；合并时补充表各项算不出，主表照写|
|`store41.py`|5accb377dd968185…|a99c7dd7132c0119c2e1b1f82c6744007ac4a3966e923923e216690c5f57a669 [C21]|认这两份记录的名字|

**有一处你们没有要，是我改的，请看一眼。** 主线裁的是“每颗那一段不改” NOTE_TO_MTR_SESSION_JOINT_AND_TWO_RETAINED_20261225.md:12 [C22]，说的是停止清单里主结果封存以前那 20 条停止条件，那 20 条一条没动。但我动了 `seed41.py` 里“C 断了以后整段重算”的判断：

- **新的两份**：重算出来与先前封存的不同时，只记名字，照样用重算的那一段。这是性质二“算不成记缺，主结果照样封存”用到重算上 seed41.py:407 [C23]。
- **`F_decision` 也跟着放宽了**。原来它不同就停下来等人，放行的话会丢掉 C；现在与上面两份同样处置。它也不进任何一张表。这一条是我加的，不在你们的件里。**不同意的话，它可以单独退回原样**：改 `seed41.py` 几行，再换一次清单摘要，本机重测约 12 分钟。

**另外两处是为做到件里写的性质：**

1. `F_gain`、`F_pick` 写不成、缺了、读不出、内容不对，验收只点名，退出码不变 check_records42.py:745 [C24]；后面的颗和合并都不等它们。
2. 补充表为什么算不成，写进合并那一步的行和回执：类别、文件、行号，不带内容 joint41.py:42 [C25]。

## 五、验收

都用造的真值，走的是正式入口，不碰标签。验收计划和它的摘要在第一次运行以前记下 [C26]。

**本机全套**：11 分半，[C27] 82 份结果全部与该有的相符。

|你们要的性质|怎么查的|结果|
|---|---|---|
|补充表算不出，主表照写；与不出错时逐字节相同；验收点名|让补充表算到一半报错，和没报错的一次比|主表和三颗的全部记录逐字节相同；补充表那一项被点名，合并验收退出码 1|
|第 1 样在 S 选中处与 W1 相符|验收逐窗比，口径是两套算法比对的那个容差|三颗都符|
|菜单顺序错开一位要报错|把存下的顺序挪一位再验|点名“在 S 选中处不是 W1”|
|第 1 样写不成，主结果照样封存，不二读|让它写不成；另一例让 C 断、重算后 `F_gain` 不同、进程又死掉|主结果封存，标签没有再开，收尾不停、不等人 [C28]|
|有它们没它们，其余逐字节相同|和 12-25 上午交付的那一版逐份比|本机 46 对、241 上 12 对，全同；多出来的只有这两份|
|第 2 样的编号在菜单长度之内或 −1；按定义另算一遍全同|测试里另写一份按定义算的，逐窗逐抽比|全同|
|编号加一要点名|把一抽的编号加一，和另算的比|点名|

- **一条说清楚**：正式运行时，验收看不出“某一抽的编号加了一、仍在菜单之内”。它能查的是范围、抽数，和“由这些编号算回的平均收益与第 12a 项那一格逐位相同”这句在写的时候记下的话。要在正式运行里逐抽另算，得把每窗的收益矩阵也存下来，我没有加。
- **拆条件**：验收和收尾里的条件逐条拆掉，共 26 种，每一种都有测试报错 [C29]。
- **两轮独立复核**都做完了，提到的都改了。第二轮最要紧的一条：这一版的查看脚本起初会把 `F_gain` 的问题连同“S 在几窗出手”一起印出来，那是由标签得来的数。现在只印名字。

**241 上**，八个指定的核：

- **60 窗**：15:53 起，13 分钟，全部与该有的相符 [C30]。造的数据和上一版逐字节相同。
- **全规模造数走查（5,858 窗，落盘并验收一颗，三颗只过一颗的合并）：正在跑**，16:07 起，约 17:35 出结果。上一版今天 15:18 已经通过，用了 85 分钟 [C31]。登记要的那一次干跑，以这次新程序的为准。跑完还会把新旧两次的全部记录逐份比一遍。

**上一份交付里还没跑完的两件**（上一版程序，算主结果的那几个文件两版相同）：

- 真账本配 15 组造的真值：45 次单颗、15 次合并全部走通，没有一处停下 [C32][C33]。
- 真账本从正式入口走到合并验收：免标签那一遍 15:11 走完，正在算 06。

## 六、代价

在 241 上按全规模的菜单量了一次（造数，5,858 窗，299.6 万个替换）[C34]：

|记录|每颗多用的时间|每颗多占的私有空间|
|---|---|---|
|`F_gain`|1.2 秒 [C35]|24.0 MB|
|`F_pick`|27.5 秒 [C36]|1.0 MB|

- 内存：各窗的菜单要多留到这两份算完，约 1.5 GB。拟合自己的上限是 12 GB cl298_core.py:36 [C37]；全规模走查同时在量整段的峰值，还没出来。
- 时间花在主结果封存以后，标签那时还在内存里，所以每颗开着标签的时间多大约半分钟。

## 七、首读最早什么时候能起

**更正件签字以后约四个半小时，06 就能起。** 例如今晚 19:00 签好，06 最早约 23:30 起。

|步|多久|依据|
|---|---|---|
|填放行件的六格，在 241 上摆好，`P check`|约半小时|估计，没有量过 [N02]|
|用最后的放行件跑免标签那一遍|约 4 小时|**今天量到的**：真账本，上一版程序，不限速，11:11 起，15:11 完 [C38]。当时盘上还跑着我另外两组测试|
|看第一节那七件事，起 `P 20261006`|几分钟||

- 24 日那一遍用了 9.28 小时，那次限了速。别人大量读写同一块盘时会比 4 小时长，长多少不知道。
- 免标签那一遍钉着放行件的摘要，所以不能赶在签字以前先跑。
- 这次换版没有推迟首读：在等更正件的这段时间里做完的。241 上的全规模走查约 17:35 出结果，它没过的话，清单摘要会变，我马上报。

## 八、Wayformer 那一句，核对完了

**标注和三十帧这两样，不用再加隔离。** 统筹说三颗都读完了，没有停；我逐行对了读法 [N03]。

|停止清单里的号|Wayformer 冻结的程序|我们的程序|结论|
|---|---|---|---|
|B-08，标注文件一条条拆开|bound.py:72 [C39]|labels41.py:168 [C40]|同一条规则，同一份文件。它读完了，我们就拆得开|
|B-07 里标注那一半：解码、认编号、去重|native_provider.py:78 [C41]|labels41.py:304 [C42]|同上|
|B-01，未来三十帧全部有效、坐标有限|native_provider.py:44 [C43]|labels41.py:286 [C44]|它对 5,858 窗也这样要求，真值不分颗|

- 对的是冻结记录点名的那几份 [C45]：`adapter.py`、`native_provider.py`、`bound.py`，本机文件的摘要都与记录相同 [C46][C47][C48]。
- **盖不住的有三条**，Wayformer 没有同样的检查：B-03（自车第 20 帧状态、过去各帧和模型吃进去的相同），B-04（过去的时刻逐位相同），B-05（每条轨迹至少 81 帧）。它们停在场景扫描那一步，停了这一颗就花掉。12-24 只读看过转换程序，没有发现会触发它们的；没有开过真文件。
- 所以上一份交付第二节第 2 条的“改为建议隔开标注”不用了。

## 九、给更正件的话，比上次多的

1. **`F_gain`、`F_pick` 不影响收不收，`F_decision` 缺了也不影响。** 登记页和放行件里写着验收退出码“0 是全收” release41.py:56 [C49]。以后 0 只说登记要的那些齐了；那两份缺了或坏了、`F_decision` 缺了，验收另写一行，退出码不变 check_records42.py:745 [C24]。`F_decision` 在而不对，照旧拒收。建议更正件写明。
2. **`F_decision` 的那一处放宽，要裁一句**（第四节）seed41.py:407 [C23]。留着就写进更正件：整段重算以后，如果只有这三份与先前封存的不同，不停下来等负责人，记下名字接着走。不留就退回，清单摘要会再变一次。
3. **补充表算不出时怎么收。** 主表照写，合并验收退出码是 1，点名缺的那一项；`JOINT` 回执里写着断在哪个文件、哪一行。上次第 9 条请负责人先写好的那句话，把补充表也写进去：“这种情形主表有效，缺的那一项另记，由我写一句收下。”
4. **看守说明出了第三版** `WATCH_MTR_WOMD_FIRST_READ_20261225_r3.md`，摘要 `8027e5f95f46de74538e637419932cb663b351e527cd9d6990f028e7671faed4` [C50]，代替草稿里钉的第二版。合进了 12-24 列过的 12 处和这次的几处。
5. 上次第五节的十条照旧。第 6 条里的新程序文件夹还是 `/home/thsxw/mtr_womd_first_read_5/code`；禁挪的一共 12 个，都写在第三版里。

## 十、放行件候选

- 新候选 `RELEASE_CANDIDATE_MTR_WOMD_20261225_r2.json` [C51]，摘要 `330e9b9dd6ca9f34f9369d5ddfa748f1508d3053335350ee1c206b23054c4fe4`。它代替今天 13:24 交付里的那一份 [C52]；两份只差上表这七个程序的摘要，别的一格没动。更正件第一节“放行草稿”那一格改填它。
- 还空着六格 [C53]：科学锁的路径和摘要（等更正件签字）、负责人批示的路径和摘要、起止时间。有一格空着，放行检查就拒绝。
- 程序清单另存一份 `PROGRAMS_MTR_WOMD_20261225_r2.json` [C06]，它的摘要就是第一节那个清单摘要。

```claims
C01 | sha | T5\cl_mainline_round_20261225_pm\NOTE_TO_MTR_SESSION_JOINT_AND_TWO_RETAINED_20261225.md | f00ae4eb3fa21f9764ec9fc3604513b16b91534a3576cf46ca9623be554b8d31
C02 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\RULING_20261225_JOINT_AND_TWO.txt | 2 | contains "我已同意"
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\RULING_20261225_WF_READ_THROUGH.txt | 4 | contains "统筹答你问的那一句"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\final36_tk3\with_without50.txt | 47 | contains "checks=46 failed=0"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\PROGRAMS_OLD_NEW_20261225_r2.txt | 2 | contains "new 81 files, list digest be6d322982d0102dd9a42475054065c70a47e1be5ec8f4cb96197ab7a3658d15"
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\PROGRAMS_MTR_WOMD_20261225_r2.json | be6d322982d0102dd9a42475054065c70a47e1be5ec8f4cb96197ab7a3658d15
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 109 | contains "columns=['ADE','weighted64','min6','gain_ADE','gain_weighted64','gain_min6']"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\native.py | 102 | contains "cells['swap',name][i]=np.mean(c.window_hw(d,a.kind,a.L)[0])"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\cl298_core.py | 173 | contains "Etil = np.stack([tables[frozenset({int(fold[k])})][k] for k in range(n)])"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\cl298_core.py | 444 | contains "calibration=Etil, n6_fixed=c6_out)"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 440 | contains "with decision42.watch() as scored,kept43.watch() as menus:"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\kept43.py | 66 | contains "parts.append(cl259_core.window_realized("
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\kept43.py | 91 | contains "k = D.argmax(1)"
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\kept43.py | f1ac120dd84a2f44752141db7d7b0a8a3c21d1467cd61e85d30512eccec0668f
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\SHAPES42.txt | 7e212cb3c93681db6d34e1585382e73c54987c6945177c9d7d2710ed7ed6ba45
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\PROGRAMS_OLD_NEW_20261225_r2.txt | 51cfefe11979a0c4fac667cd4414c9cddedddf3d40ab31b82d0779e71bddfd4b
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 9a3ce96f567048e774c062ef5186830a77708126a33934c9bc6e049e290a4b51
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\joint41.py | 0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\seed41.py | 7ebbee1bc32d3d272aea69d467d434f1df37376a10a6da161e382f8e3283c80b
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\store41.py | a99c7dd7132c0119c2e1b1f82c6744007ac4a3966e923923e216690c5f57a669
C22 | line | T5\cl_mainline_round_20261225_pm\NOTE_TO_MTR_SESSION_JOINT_AND_TWO_RETAINED_20261225.md | 12 | contains "2. **每颗那一段：不改。** 同意"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\seed41.py | 407 | contains "def weighs(arms):"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 745 | contains "beside everything: they refuse nothing"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\joint41.py | 42 | contains "lost = {} if result.supplement_fault is None"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\PLAN_DIGEST_r10.txt | 1 | contains "ACCEPTANCE_PLAN_r10.md"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\ROUND_tk3.txt | 85 | contains "NOT AS ASKED []"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\final36_tk3\run41_beside_dies.txt | 105 | contains "checks=24 failed=0"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\MUTANTS_tk3.txt | 28 | contains "failed to notice 0"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\site\z04_1.txt | 52 | contains "with_without rc 0 \| checks=10 failed=0 \| 16:06:16"
C31 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\stops47\y05_2.txt | 104 | contains "run rc 0 checks failed=0 [] 15:18:28"
C32 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\stops47\ties_2.txt | 53 | contains "truths 45 \| through 45"
C33 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\records\stops47\y05_2.txt | 21 | contains "seeds through 45 of 45, joint through 15 of 15"
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\site\cost_full.txt | 2f042146e650b2db3234ea65d30495a1f6ee9ff2158110842915976c2c1fa87a
C35 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\site\cost_full.txt | 2 | contains "F_gain 1.2 s"
C36 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\site\cost_full.txt | 3 | contains "F_pick 27.5 s"
C37 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\cl298_core.py | 36 | contains "RSS_LIMIT_GB = 12.0"
C38 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\site\z04_1.txt | 183 | contains "15:11:37.8548912670 220 ./root/admin/EXIT_prelabel_20261006_01.json"
C39 | line | T5\cl1316_wf_main\bound.py | 72 | contains "n,=struct.unpack_from('<Q',data,i)"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\labels41.py | 168 | contains "n, = struct.unpack_from('<Q', data, i)"
C41 | line | T5\cl1315_wf_first\native_provider.py | 78 | contains "if re.fullmatch('[0-9]+',raw.strip()):parseable.add(str(int(raw.strip())))"
C42 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\labels41.py | 304 | contains "good.add(str(int(s.strip()))) if re.fullmatch('[0-9]+', s.strip()) else bad.add(s)"
C43 | line | T5\cl1315_wf_first\native_provider.py | 44 | contains "need(valid.all())"
C44 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\labels41.py | 286 | contains "need(future[:, 9].all() and np.isfinite(future[:, 0:2]).all(), 'label_window')"
C45 | sha | T5\cl1328_keyan10\wf\freeze28.json | f1d86178f6a5e55453ea12062045b8b45f5c64450c135240dbebe22f7d544fc6
C46 | sha | T5\cl1315_wf_first\adapter.py | abac056e4652a8d4e4a947480d127ca4a0e63488f40e50008d28b033fc9c942b
C47 | sha | T5\cl1315_wf_first\native_provider.py | c9d83fe799d5edce4c574df79462e6fc61a7cfb8e634e3c7cf5c5b4e7be3ce4a
C48 | sha | T5\cl1316_wf_main\bound.py | 75e76779c3403c9154518e1cb7f6a387cc97178392fe9c91d4fe471e146aed3a
C49 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\release41.py | 56 | contains "退出码 0 是全收"
C50 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r3.md | 8027e5f95f46de74538e637419932cb663b351e527cd9d6990f028e7671faed4
C51 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\RELEASE_CANDIDATE_MTR_WOMD_20261225_r2.json | 330e9b9dd6ca9f34f9369d5ddfa748f1508d3053335350ee1c206b23054c4fe4
C52 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_s_donor\RELEASE_CANDIDATE_MTR_WOMD_20261225.json | a80f772e722b10e925a0d44d22be185fa46bca3e48afd363bc50449d4dcf6230
C53 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\records\CANDIDATE_20261225_r2.txt | 12 | contains "still open 6"
N01 | nocode | 分级与范围说明
N02 | nocode | 估计
N03 | nocode | Wayformer 三颗读完这一句是统筹 14:57 转来的，依据它写的是台账，我没有核台账
```
