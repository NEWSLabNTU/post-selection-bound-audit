# Wayformer nuPlan 留出三颗正式无标签账：总交付

Tier 2 - 错了三份账要换新根重来，约一天；标签没有动过 [N01]。
Action: none

写于 2026-12-25 21:34，「Wayformer nuPlan（142）」会话。对应派发 [C01]、放行件 [C02]、补充一 [C03]、补充二 [C04] 和负责人授权 [C05]。

## 一　结论

- **三颗正式账已算完并传到 241。** 06、07、08 每颗 4,817 窗、4,975,485 个动作，两端文件逐个相同 [C10][C11][C12]。
- **W1、W2、W3、W4 通过。W5 照原计划的写法没有通过。** 那一行在走查和正式账上都报 FAIL，我没有改它 [C13][C14]。补查 W5b 没有查到打开标签、H5 未来段或留出原件，但其中一步是推断（第三节）[C15][N02]。
- **所以正式账现在还不能算核收完成。** 补充二要求 W1 到 W5 全部通过 [C16]。要请您定第八节第 1 项。
- 套用、封存、接标签都没有做，标签没有碰 [N03]。

## 二　验收结果

|条|正式账|走查（100 个开发窗）|该拒的例子|
|---|---|---|---|
|W1 收发文件相同|PASS，8 行：去程和三份回程的文件表摘要、文件数、字节数两端相等 [C10]|PASS，含去程和三份回程 [C17]|密文改一位、少一个文件都被两端拒收 [C18]；文件表少一行能分辨，这一项在走查上做 [C17]|
|W2 与存档开发账逐位相同|不适用，没有留出存档账可比 [N04]|三颗都是 100 窗、146,358 个动作，轨迹、概率、首选没有一位不同 [C19]|一个坐标改最后一位，三颗都能查出 [C19]|
|W3 每段一次，前段不成后段不起|三颗前向各只有一次起跑，都在前一颗退出码 0 之后 [C85][C20][C21][C22]|前向和回程两组反例都 PASS [C23][C24]|前序摘要改一个字、放一份 stop，都以退出码 2 被拒，没有留下 access [C23][C24]|
|W4 窗数、动作数、两端回执|PASS，22 行 [C11]|PASS，22 行 [C17]|少一窗能分辨 [C11]|
|W5 没碰标签、未来段、留出原件|**原计划写法 FAIL**，两端各一行 [C13]；补查 W5b PASS [C15]|**原计划写法 FAIL**，同样两行 [C14]；补查 W5b PASS [C25]|留出目录、`native`、`.h5` 探针路径能被拒 [C26]；补查的 11 条假路径也都被拒 [C15]|

07、08 的走查前向先占住 28,001,173,504 字节再算，结果仍与存档逐位相同，所以占显存没有改变数值 [C19][C27]。

正式账的身份（两端相同）[C28]：

```text
           INDEX.json SHA-256                                                 142 前向 done SHA-256
20261006   8ff84493ca16d1c403e04eb1d78bcc3f58f6238811a6e212ac0ddbe6fb0ce3ee   397f60d16af7eb4a3114e966bc1fee12947ad584c179e484d7d34596124d8c6c
20261007   e50f6a951c01a6d3a8b63576398b1b6c25c387e4a9e882ca737c186f566f5276   3fadb4212ecaebd0f0f1033b55bea9d2888516c6733efbc60597997b6f1d2b53
20261008   f1cd7bde0fd810b238b5597ea698c605bcc5eb948675e51d4aed903efa03d77a   9a30b9d9f46bce201fe5312a614c088a2c95d02ccec89b1ba7b3ee40cd995fd5
241 位置   /home/thsxw/wf_nuplan_7b_241_a01/s20261006、s20261007、s20261008
142 位置   /tmp3/thsxw_wf/wf1206/s20261006、s20261007、s20261008
```

## 三　W5 为什么报 FAIL，补查查了什么

原计划写的是：打开过的路径命中禁止规则 0 条，且没有载入 `h5py`。两件都没有做到 [C29]。

1. **路径命中是误报。** 规则按 `label`、`future` 这类字样找文件名。命中的全是库的程序文件，例如 `asyncio/futures`、`label_pb2.py`、`labeled_checkbox.py`，没有一个是数据文件 [C15][C30]。
2. **`h5py` 确实载入了。** 142 三颗前向都载入了它，是模型代码里的数据集模块导入的 [C15][C31]。`h5py` 用 C 库开文件，我的打开记录只看得到 Python 层，所以不能只凭记录说它没开过文件 [N02]。

补查 W5b 是看到 FAIL 以后写的，不是事先定的 [N02]。它查到：

- 每一段的打开记录里都没有 `.pkl` 清单或 h5 文件 [C15]。
- 模型源码里只有数据集类的两个方法会调用 `h5py.File`；建这个数据集时，必须先打开 `.pkl` 清单，而那是 Python 层的打开，记录看得到 [C15]。
- 绑定代码里没有建数据集的语句 [C15]。

**观察到的**是打开记录，**推断的**是“没有打开清单，所以数据集没有建，所以 `h5py` 没有开文件”。这一步没有直接看过系统调用 [N02]。

## 四　用时

|步骤|开始|结束|用时|重传|
|---|---|---|---:|---:|
|去程（241→142）|12-22 22:25|12-22 22:43:42|1,121 秒|0 [C32]|
|等 0 号卡|12-22 22:43|12-23 15:38:51|60,950 秒|— [C33]|
|06 前向|12-23 15:39:02|12-23 20:27:05|17,224 秒|— [C20][C34]|
|07 前向|12-23 20:27:26|12-24 00:06:59|13,157 秒|— [C21][C35]|
|08 前向|12-24 00:07:19|12-24 04:11:37|14,631 秒|— [C22][C36]|
|回程空等|12-24 04:11:37|12-25 13:47:27|约 33.6 小时|— [C22][C37]|
|06 回程（142→241）|12-25 13:47|12-25 15:11:06|5,011 秒|0 [C38]|
|07 回程|12-25 15:11|12-25 16:05:34|3,259 秒|0 [C39]|
|08 回程|12-25 16:05|12-25 16:53:19|2,855 秒|0 [C40]|

- 前向用时由 142 的程序自己记下；传输用时是从换完密钥到两端退出，由电脑端记下 [N05]。
- 每份账 9,638 个文件（含对照记录），约 37.7 GB [C10]。
- **断线：正式各程没有断线，也没有重传** [C32][C86]。06 回程途中 142 有一次没有答复查询，传输没有受影响 [C41]。

## 五　走查记录

|日期|经过|
|---|---|
|12-22 20:38|第一次走查，06 前向在载入模型之前停下：我写的显卡读数解析认错了一个字段名。改好后换新根 `walk_02` 重走 [C42]|
|12-22 21:34|`walk_02` 去程和 06 前向完成；06 与存档逐位相同 [C43][C19]|
|12-22 22:04|07 前向显存不足停下。他人的 VLLM 服务占了约 34 GB [C44]。记录整套挪到 `failed_01` [C45]|
|12-22|断线试验：断 180 秒后，新程序自己接上，内容相同；改之前的程序到时限仍没有完成 [C46][C47]。真机上切断一次去程，挪开旧记录后重传成功 [C48]|
|12-22|等卡、占显存、取消等待三组试验都 PASS [C49][C50][C51]|
|12-25 13:48 至 14:29|07 前向重跑，退出码 0 [C52]|
|12-25 14:29|电脑端重启演练：07 回程传到一半，关掉电脑端程序再启动。它认出传输还在走，接着等完，没有新起一程 [C53]|
|12-25 14:30 至 15:14|08 前向，退出码 0 [C54]|
|12-25 15:17|08 回程完成，三颗走查账收齐 [C55]|

走查前向用时：06 是 3,066 秒，07 是 2,352 秒，08 是 2,635 秒 [C56][C57][C58]。

## 六　要告诉您的偏差和错误

1. **回程白等了约 33.6 小时，两次该回报的没有报。** 电脑端程序在 12-23 15:12 左右随会话停了 [N11]。前向在 142 上自己跑完，没有受影响，但回程要靠电脑端发起。06 起跑和 06 完成这两次回报都漏了；06 的进程号没有记下来 [N06]。
2. **W5 的规则写得不好。** 事先没有想到库文件名会命中，也没有查模型代码会不会载入 `h5py` [N06]。
3. **走查前向读了正式根里的模型配置文件。** 绑定清单里写的是正式根的绝对路径，所以走查也去那里读 [C60]。都是只读，但不符合补充二的“走查根和正式根互不读写” [C61]。
4. **读了派发没有点名的目录。** 查 W5 时，在 142 上只读了模型源码 `/home/thsxw/cl464/src` 和 `/home/thsxw/wf_train/entry` 里的程序文件 [N06]。
5. **12-22 误读过一次显存。** 我把别人占的约 30 GB 当成自己的，没有核对进程号；原来定的 12,000 MiB 起跑线也太低 [N06]。
6. **试挂自动重连没有成功。** 两端各试一次，连接被 NAS 关掉，各留下一个空目录；原挂载没有动 [C62][C63]。
7. **登录用的包装脚本拒绝过我几支脚本。** 里面有禁用词，包括一支想切断自己试挂连接的。它们没有执行，我去掉那几条命令后重发，没有绕开限制 [C64]。
8. **刚才在 241 上多占了一点磁盘。** 我为写本件去读三份 850 MB 的索引，当时 `/home` 的磁盘正被别的任务占满，我有一支读取命令一直在排队，包装脚本不许停进程，它读完会自己退出，不影响账本 [C65]。

没有删除任何东西。停掉的只有我自己在电脑上起的程序。服务器上挪动的只有没成的走查记录，都在 `failed_NN` 里，写了原因 [C45][C66][N07]。

## 七　程序差异

绑定清单里的源码一个字节没有改。142 的运行器每起一段都会先核对绑定源码的摘要，对不上就不起 [C67]。改的都是我自己写的程序，逐行差异在 [C68]：

|程序|统筹 12-22 读过的版本|正式跑用的版本|改了什么|
|---|---|---|---|
|`drive.py`|`de912a37`|`9111e967` [C69]|真正建出文件才换编号，读端认到同一上限|
|`phase142.py`|`c0535e75`|`42cc1113` [C70]|起跑前等卡，起跑后占住 28 GB；多一个试占用的命令|
|`run_all.py`|`ebd0bf0c`|`440c7fbd` [C71]|认得出还在走的一程；开传前先查挂载|
|`pump.py`|`aa79e788`|`0177e004` [C72]|查询断了可以续，重发不会执行第二遍；加挂载检查|
|`cards.py`、`make_formal.py`、`launch_formal.py`|见差异文件|见差异文件 [C68]|配合以上改动；签字件换成重签的那份|

起跑前检查全部 PASS，包括签字件摘要、两端空间和正式根是干净的 [C73]。

与派发、放行件对照，有一处和实际不符：放行件要求 W1 到 W5 一条不少才起正式跑，而 W5 原写法在这套绑定代码上本来就过不了，因为模型代码一定会载入 `h5py`。补充二改了次序，正式跑因此先于这个发现 [N08]。

## 八　请您定两件

**1. W5b 能不能算满足 W5？**

- 我建议算。没有查到任何一次打开标签、清单、h5 或留出原件；`h5py` 载入来自模型库的导入语句，换哪一次跑都一样。原 FAIL 留档，论文材料里照实写“由打开记录和源码推断” [N09]。
- 主要风险：C 层的打开没有直接看到 [N02]。
- 如果您要直接证据：在 142 上用走查的 100 窗重跑一颗前向，同时记录系统调用。照走查实测，前向本身约 40 到 50 分钟 [C56][C57]。142 上有没有这种记录工具还没查。正式账不用重算 [N09]。

**2. 下面这些能不能删？** 我建议删第一、二类，第三类先留 [N10]。

|类|主机和路径|内容|
|---|---|---|
|一|Lab Drive（140.112.28.100）`/home/thsxw/labdrive_home/CL1331_WF_*`，共 25 个目录，完整名单在 [C74]|四程正式密文约 121 GB，其余是走查和测试的密文；密钥只在当时的进程里，密文已没有用 [N10]|
|二|142 `/tmp3/thsxw_wf/wf1206_walk_mount_try`；241 `/home/thsxw/wf_nuplan_7b_walk_mount_try`|两个空目录 [C62][C63]|
|三|142 `/tmp3/thsxw_wf/wf1206_walk_01`、`wf1206_walk_02`；241 `/home/thsxw/wf_nuplan_7b_walk_01`、`wf_nuplan_7b_walk_02`|走查账和失败记录，合计约 8 GB；W5 定下来之前要用 [C74][C75]|

142 正式根里的三份账约 113 GB，建议留作 241 之外的第二份 [N10]。241 的 `/home` 现在用了 97%，余约 283 GB，这点请留意 [C76]。

## 九　前提清单和覆盖范围

会话扫描在 [C77]，覆盖从收到派发到本件动笔的 390 次工具调用。逐条看过标出的停止、挪动、删除类命令，结果就是第六节末段 [C78][N07]。

|前提文件|哪一条结论靠它|
|---|---|
|`records\accept_formal.txt` [C10]|第二节正式账一列|
|`records\walk02\accept_walk.txt` [C17]|第二节走查一列|
|`records\accept_w5b_formal.txt`、`records\walk02\accept_w5b.txt` [C15][C25]|第三节|
|`checks\accept.py`、`checks\side.py`、`checks\accept_w5b.py`、`checks\w5b_side.py` [C79][C80][C81][C82]|以上四份输出由它们产生；摘要在第一次运行前记下 [C83]|
|`ACCEPTANCE_PLAN_r5.md` [C84]|期望值和反例的来源|
|`records\state142_1225.txt`、`records\formal_run_01.txt`、`records\formal_run_03.txt` [C22][C32][C40]|第四节|

没有做的：正式账没有和任何留出参照比过数值；W2 只在开发窗上成立 [N04]。W1 的“少一行”反例在正式账上没有打印，因为文件表太大没有带回来 [N04]。

SUPERSEDED-OK accept.py 同名前缀的几支是各做一项的独立检查，不是它的新版本；计划第 5 版绑定的就是这支

```claims
C01 | sha | T5\cl1331_wf_nuplan_142\DISPATCH_WF_NUPLAN_142_20261222.md | 760be3e116f1096c94e4201c074cac1bee4dbfcebea8b46118eb754326bf95d6
C02 | sha | T5\cl1331_wf_nuplan_142\RELEASE_WF_NUPLAN_FORMAL_20261222.md | e2f1950fd85f4171dd37d7e27f7e9a9466014c3a349cfc6e83c831e0682ac9a2
C03 | sha | T5\cl1331_wf_nuplan_142\RELEASE_ADDENDUM_01_WF_NUPLAN_20261222.md | 5f133ba25f7f9cf1eb5eeba4aeb259254d7ad4d9d2e96f926beb77900d18a158
C04 | sha | T5\cl1331_wf_nuplan_142\RELEASE_ADDENDUM_02_WF_NUPLAN_20261222.md | 9c2a3e3f7ba1b7938fce30a86d352381977f118dd69630794053aa5b49e3a321
C05 | sha | T5\cl1331_wf_nuplan_142\exec\OWNER_WF142_01.txt | 6e1a8e7ade5b870bbf5a06ce3f180d7248c35dd4629130bc142ecb16f4e91bf7
C10 | output | T5\cl1331_wf_nuplan_142\exec\records\accept_formal.txt | regex PASS  W1 | exactly 8
C11 | output | T5\cl1331_wf_nuplan_142\exec\records\accept_formal.txt | regex PASS  W4 | exactly 22
C12 | output | T5\cl1331_wf_nuplan_142\exec\records\accept_formal.txt | regex observed=4975485 expected=4975485 | exactly 6
C13 | line | T5\cl1331_wf_nuplan_142\exec\records\accept_formal.txt | 48 | contains "RESULT FAIL W5 241: refused paths, h5py loaded; W5 142: refused paths, h5py loaded"
C14 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\accept_walk.txt | 67 | contains "RESULT FAIL W5 241: refused paths, h5py loaded; W5 142: refused paths, h5py loaded"
C15 | line | T5\cl1331_wf_nuplan_142\exec\records\accept_w5b_formal.txt | 31 | contains "RESULT PASS"
C16 | line | T5\cl1331_wf_nuplan_142\RELEASE_ADDENDUM_02_WF_NUPLAN_20261222.md | 30 | contains "W1 到 W5 全部通过，才算正式账核收完成"
C17 | output | T5\cl1331_wf_nuplan_142\exec\records\walk02\accept_walk.txt | regex PASS  W[14]  | exactly 34
C18 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\neg_channel_newdrive.txt | 10 | contains "RESULT PASS"
C19 | output | T5\cl1331_wf_nuplan_142\exec\records\walk02\accept_walk.txt | regex PASS  W2  | exactly 12
C20 | line | T5\cl1331_wf_nuplan_142\exec\records\state142_1225.txt | 72 | contains "CHILD s20261006 exit=0 2026-12-23 20:27:05"
C21 | line | T5\cl1331_wf_nuplan_142\exec\records\state142_1225.txt | 78 | contains "CHILD s20261007 exit=0 2026-12-24 00:06:59"
C22 | line | T5\cl1331_wf_nuplan_142\exec\records\state142_1225.txt | 84 | contains "CHILD s20261008 exit=0 2026-12-24 04:11:37"
C23 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\neg_w3b.txt | 26 | contains "RESULT PASS"
C24 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\neg_w3.txt | 27 | contains "RESULT PASS"
C25 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\accept_w5b.txt | 31 | contains "RESULT PASS"
C26 | output | T5\cl1331_wf_nuplan_142\exec\records\accept_formal.txt | regex PASS  W5 ...: must fail, four probe paths | exactly 2
C27 | line | T5\cl1331_wf_nuplan_142\exec\records\final\final142_c.txt | 111 | contains "kept=28001173504"
C28 | output | T5\cl1331_wf_nuplan_142\exec\records\accept_formal.txt | regex INDEX and HEADER equal on both hosts | exactly 3
C29 | line | T5\cl1331_wf_nuplan_142\exec\ACCEPTANCE_PLAN_r5.md | 13 | contains "命中 0 条，h5py 未载入"
C30 | sha | T5\cl1331_wf_nuplan_142\exec\records\walk02\w5_refused_list.txt | 57e52adf29bcf5945d6a9239cbd7901b9b4093c2de2368dae1ebef058a5eeb0a
C31 | sha | T5\cl1331_wf_nuplan_142\exec\records\walk02\w5_h5.txt | 466103c595af3e84e628fab04a4ff5035950e4c7a14775cacc40a973e70e94d0
C32 | line | T5\cl1331_wf_nuplan_142\exec\records\formal_run_01.txt | 30 | contains "after 1121s"
C33 | line | T5\cl1331_wf_nuplan_142\exec\records\state142_1225.txt | 67 | contains "waited=60950s 2026-12-23 15:38:51"
C34 | line | T5\cl1331_wf_nuplan_142\exec\records\final\timing_formal.txt | 3 | contains "17224.0s"
C35 | line | T5\cl1331_wf_nuplan_142\exec\records\final\timing_formal.txt | 4 | contains "13156.7s"
C36 | line | T5\cl1331_wf_nuplan_142\exec\records\final\timing_formal.txt | 5 | contains "14631.2s"
C37 | line | T5\cl1331_wf_nuplan_142\exec\records\formal_run_03.txt | 1 | contains "2026-12-25 13:47:27"
C38 | line | T5\cl1331_wf_nuplan_142\exec\records\formal_run_03.txt | 10 | contains "after 5011s"
C39 | line | T5\cl1331_wf_nuplan_142\exec\records\formal_run_03.txt | 18 | contains "after 3259s"
C40 | line | T5\cl1331_wf_nuplan_142\exec\records\formal_run_03.txt | 26 | contains "after 2855s"
C41 | line | T5\cl1331_wf_nuplan_142\exec\records\formal_run_03.txt | 9 | contains "no answer yet from 142 show"
C42 | line | T5\cl1331_wf_nuplan_142\exec\records\final\final142_c.txt | 32 | contains "ValueError  @ phase142.py:88"
C43 | line | T5\cl1331_wf_nuplan_142\exec\records\final\final142_c.txt | 86 | contains "CHILD s20261006 exit=0 2026-12-22 21:34:48"
C44 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\220603_142_stop07_01.out0.txt | 24 | contains "34034 MiB, VLLM::EngineCore"
C45 | line | T5\cl1331_wf_nuplan_142\exec\records\final\final142.txt | 35 | contains "wf1206_walk_02/failed_01"
C46 | line | T5\cl1331_wf_nuplan_142\exec\records\outage\new_180.txt | 1 | contains ""content_equal": true"
C47 | line | T5\cl1331_wf_nuplan_142\exec\records\outage\old_180.txt | 1 | contains ""content_equal": false"
C48 | line | T5\cl1331_wf_nuplan_142\exec\records\walk01\drill_resend_r2.txt | 17 | contains "second leg ok: True"
C49 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\card_wait.txt | 14 | contains "RESULT PASS"
C50 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\card_hold.txt | 11 | contains "RESULT PASS"
C51 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\card_cancel.txt | 12 | contains "RESULT PASS"
C52 | line | T5\cl1331_wf_nuplan_142\exec\records\final\final142_c.txt | 113 | contains "CHILD s20261007 exit=0 2026-12-25 14:29:49"
C53 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\pc_restart_drill.txt | 81 | contains "RESULT PASS"
C54 | line | T5\cl1331_wf_nuplan_142\exec\records\final\final142_c.txt | 119 | contains "CHILD s20261008 exit=0 2026-12-25 15:14:09"
C55 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\pc_restart_drill.txt | 77 | contains "15:17:32 leg finished s20261008"
C56 | line | T5\cl1331_wf_nuplan_142\exec\records\final\timing_walk.txt | 3 | contains "3065.8s"
C57 | line | T5\cl1331_wf_nuplan_142\exec\records\final\timing_walk.txt | 5 | contains "2351.9s"
C58 | line | T5\cl1331_wf_nuplan_142\exec\records\final\timing_walk.txt | 7 | contains "2634.5s"
C60 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\w5_callers.txt | 24 | contains "/tmp3/thsxw_wf/wf1206/code/20261006.json"
C61 | line | T5\cl1331_wf_nuplan_142\RELEASE_ADDENDUM_02_WF_NUPLAN_20261222.md | 38 | contains "走查根和正式根互不读写"
C62 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\214328_142_mount_try142.out0.txt | 4 | contains "mount rc 1"
C63 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\214332_241_mount_try241.out0.txt | 5 | contains "mount rc 1"
C64 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\214252_142_mount_try142.out0.txt | 1 | contains "REFUSED: denied word"
C65 | line | T5\cl1331_wf_nuplan_142\exec\records\final\disk241.txt | 28 | contains "849767795"
C66 | line | T5\cl1331_wf_nuplan_142\exec\records\final\final241_c.txt | 18 | contains "wf_nuplan_7b_walk_01/failed_01"
C67 | line | T5\cl1331_wf_nuplan_142\exec\prog\phase142.py | 209 | contains "digest(CODE / rel) == h, 'source ' + rel"
C68 | sha | T5\cl1331_wf_nuplan_142\exec\records\final\PROGRAM_DIFFS.patch | ca9166923b386f0c155eb45c9876649819c0a0cd735c65445db2fe00ef5ed4a2
C69 | sha | T5\cl1331_wf_nuplan_142\exec\prog\drive.py | 9111e967bc5bd637d51d041545a268059bb319d7022ad2068485ae9ec936747b
C70 | sha | T5\cl1331_wf_nuplan_142\exec\prog\phase142.py | 42cc11139a4a1024f7f4cad2dcd33a1963647817086247cfdf1be45fb429c005
C71 | sha | T5\cl1331_wf_nuplan_142\exec\prog\run_all.py | 440c7fbded957bf9810551cf12ee55abffa5426f768a5b96dac531363490b806
C72 | sha | T5\cl1331_wf_nuplan_142\exec\prog\pump.py | 0177e0044459b9daa162bd06f5aae55c935644e6f974afa063aa5716c7f84552
C73 | line | T5\cl1331_wf_nuplan_142\exec\records\launch_check_r2.txt | 22 | contains "2026-12-22 22:24:32 RESULT PASS"
C74 | output | T5\cl1331_wf_nuplan_142\exec\records\final\final142_c.txt | regex /home/thsxw/labdrive_home/CL1331_WF_ | exactly 25
C75 | line | T5\cl1331_wf_nuplan_142\exec\records\final\final241_d.txt | 9 | contains "3559063552"
C76 | line | T5\cl1331_wf_nuplan_142\exec\records\final\final241_c.txt | 25 | contains "97% /home"
C77 | line | T5\cl1331_wf_nuplan_142\exec\records\final\session_scan.txt | 6 | contains "tool calls from the marker: 390"
C78 | sha | T5\cl1331_wf_nuplan_142\exec\records\final\session_scan.txt | 4b27379363932c533d8f6d3817d43272b4d2c815a2af5477ddad1265d3fe2ce3
C79 | sha | T5\cl1331_wf_nuplan_142\exec\checks\accept.py | b94de833ae248a4159df511c8d3fc16bd0be4151e7a20229f03dbf558ec8bc64
C80 | sha | T5\cl1331_wf_nuplan_142\exec\checks\side.py | bc3199af5ce85d77506e60944f10ad9aca51c6a3ff4c31f54542651f41863ac7
C81 | sha | T5\cl1331_wf_nuplan_142\exec\checks\accept_w5b.py | 63304d6d21569678659788ceff77ec9b63d33f347157b9a6c8e1e204ad9d3012
C82 | sha | T5\cl1331_wf_nuplan_142\exec\checks\w5b_side.py | d53efe1f726fadbbb9fc5484750cf63d883a9caeba420b8976f061fd3ad3fb38
C83 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\digests_before_1225.txt | 11 | contains "63304d6d21569678659788ceff77ec9b63d33f347157b9a6c8e1e204ad9d3012"
C84 | sha | T5\cl1331_wf_nuplan_142\exec\ACCEPTANCE_PLAN_r5.md | a65d41be56848edf5106415ad0358521b2e34969e8c9a53f75f079c88f342a38
C85 | output | T5\cl1331_wf_nuplan_142\exec\records\state142_1225.txt | regex START s2026 | exactly 3
C86 | output | T5\cl1331_wf_nuplan_142\exec\records\formal_run_03.txt | regex "retries": 0 | exactly 12
N01 | nocode | 分级、用途和代价的说明
N02 | nocode | 方法界限：Python 审计钩子看不到 C 层的打开；W5b 写于看到 FAIL 之后
N03 | nocode | 范围说明，按派发和授权的止点
N04 | nocode | 验收范围的说明
N05 | nocode | 用时口径的说明
N06 | nocode | 执行方自述的错误和偏差，来自本会话经过
N07 | nocode | 执行方读会话扫描后的归类
N08 | nocode | 执行方的对照判断
N09 | nocode | 执行方的建议和理由；用时按走查实测估
N10 | nocode | 执行方的建议和估算，字节数由传输记录和站上读数相加
N11 | nocode | 依据是电脑端最后一份查询记录的文件时间，12-23 15:12:42
```
