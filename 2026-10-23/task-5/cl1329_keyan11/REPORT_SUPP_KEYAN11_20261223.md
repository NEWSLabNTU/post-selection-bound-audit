# 科研（11）补充报告｜补充一、补充二和三模型合并带，合成这一份
Tier 1 - 本件报告已经做完的事；写错会让负责人、主线和统筹按错的状态安排下一步，恢复途径是照所附记录更正重发。本件不发令，不开新的运行，不读受限读数；合并带和 S6 整行只写状态、有无、窗数和摘要。
Action: none

科研（11），Claude Code。2026-12-23 23:51，台北时间。给负责人，由负责人转统筹。本件回应三份要求：补充一 [C01]、补充二 [C02] 和合并带派发 [C03]，负责人的转发原话存在 [C04]。照补充二第五节，补充一和补充二的结果合成这一份补充报告 [C05]。第 8 版总报已经先交，本件不重复它。

**首读没有批** [C06]。本件不批首读，也没有起任何首读。

## 一　新的正式结果：WOMD 候选范围合并带，三个模型都取到了

三个模型各送一次，各收一次，都过了核对。三个模型都存够了数，没有哪个模型缺。

| 模型 | 编号 | 取回时刻 | 取回件摘要 | 窗数 | 候选不少于 32 的窗 | 三颗窗序 | 合并 | 核对 |
|---|---|---|---|---|---|---|---|---|
| AutoBot | #11264 | 23:36:29–23:36:44 | 4b0f9282…[C07] | 5,858 [C08] | 2,046 [C08] | 相同 [C09] | 已合并 [C10] | PASS [C11] |
| Wayformer | #11266 | 23:37:06–23:37:18 | 59cea24a…[C12] | 5,858 [C13] | 1,121 [C13] | 相同 [C14] | 已合并 [C15] | PASS [C16] |
| DenseTNT | #11267 | 23:37:21–23:37:54 | af8812ba…[C17] | 5,858 [C18] | 1,121 [C18] | 相同 [C19] | 已合并 [C20] | PASS [C21] |

各编号的取回时刻和返回码记在 ssh 日志目录里 [C22][C23][C24]。

**每颗先重现原读数。** 每颗都先用同一批逐窗数，重现了这一颗原来登记的 14 个已存量，然后才算差值 [C08][C13][C18]。

**数值放在哪里。** 数值只交主线总表，本件不写，交统筹的也只有状态、摘要和窗数 [C25]。
- AutoBot 和 Wayformer 的数值表在 `T5\cl1329_keyan11\dense_bands\MAINLINE_BANDS_WOMD_AB_WF_20261223.md`，SHA-256 3ecc488f7c542f30e70d2f1a54da1ff8df4d7a3c8983809be17504c47dfe0942 [C26]。这是给主线总表的附表，由负责人转，不是另一份报告。
- DenseTNT 的同一张表留在受限账户，放在只有本账户能开的目录 `T5\cl1329_keyan11\dense_bands\DenseTNT-bandx-r1-mainline\` 里，摘要 8d680e30…，全长见写出记录 [C27]。我没有打开过它。

两张表都只作描述，不分档，不排序，不作判读。

## 二　开始与结束

- **两份短步数整链：** 21:27:34 起跑，23:06:28 结束，历时 5,933.5 秒，两份都正常退出 [C28]。起跑记录是 #11234 [C29]，收尾的只读核对是 #11257 和 #11258 [C30][C31]。
- **DenseTNT S6 整行：** 21:44:53 送出一次，21:44:54 收回，编号 #11237 [C32]。
- **三个模型的合并带：** 23:36:29 到 23:37:54 之间各送一次，见第一节。
- **访问日志补记：** 23:43:33 追加了一次 [C33]。
- **还在跑的：** NDPNet S5。23:17 那次查看时三路都在继续 [C34]，看守照旧，S5 结束后用 receive5.py 收。

## 三　两份短步数整链（补充一第二节第 3 条；补充二第一节）

两份整链用的是同一个工具包 kit03（t1.tgz，74a520bd…）[C35]：
- r03 带增补；
- r04 不带增补，缺的正是增补那一个文件 [C36]。

两份整链里，策略训练都用 8 个线程 [C37]，钉的核都避开了 0、1、3：r03 用 12、15、17–20、22、23 [C38]，r04 用 8–11、13、14、16、21 [C39]。逐窗决策量的几个模块都已加进去，两份各记了出手标志 6 行、终点误差 4 行、逐窗量 3 行，重复导入 0 次 [C40][C41]。

| 整链 | 颗 | 开始 | 写完 | 秒 | 其中策略训练（200 步）秒 |
|---|---|---|---|---|---|
| r03 带增补 | 20261006 | 21:30:23 | 21:53:18 | 1,374.2 | 376.2 [C42] |
| r03 | 20261007 | 21:53:21 | 22:31:59 | 2,318.2 | 543.0 [C43] |
| r03 | 20261008 | 22:31:59 | 23:00:50 | 1,730.8 | 567.7 [C44] |
| r04 不带增补 | 20261006 | 21:30:24 | 21:52:37 | 1,333.0 | 415.3 [C45] |
| r04 | 20261007 | 21:52:38 | 22:32:38 | 2,399.7 | 580.7 [C46] |
| r04 | 20261008 | 22:32:38 | 23:00:32 | 1,673.5 | 543.2 [C47] |

**最后一颗写完到进程结束（合并加结果）：** r03 用了 337.6 秒 [C48]，r04 用了 355.8 秒 [C49]。

**第 07 颗慢，是主机忙。** 22:10 时 241 的一分钟负载是 67.62 [C50]。

**写出量。** 两份写出的总字节数：r03 是 1,773,598,053 [C51]，r04 是 1,773,494,432 [C52]。合并件 joint.json 两份不同：r03 是 227,408 字节 [C53]，r04 是 123,787 字节 [C54]。

**合并判读。**
- r03 通过：合并投影 complete，登记措辞在 [C55]。
- r04 不通过，类别是 unexpected_FileNotFoundError [C56]。这是设计好的不通过，因为 r04 本来就去掉了增补文件 [C36]。统筹 12-22 在本机拿掉增补文件试过一次，报的也是这个类别 [C57]。这一条证明：增补缺了，合并判读会拒。

241 上两份预演的读数，我没有看，也没有传，本机只收了状态、行数和大小。

### 内存（补充二第一节要报的数）

**带增补那一份（r03）。** 三颗走完后进程的总峰值是 15,613,388 KiB，约 14.89 GiB [C58]。第 06 颗写完时，峰值是 15,988,109,312 字节，正好等于这个总峰值 [C59]。第 07、08 颗写完时，峰值没有再升 [C59]，所以这两颗都不超过第 06 颗。但这两颗各自的峰值我量不出来：峰值计数在颗与颗之间没有清零，只能说不超过。

**不带增补那一份（r04）。** 总峰值 15,597,952 KiB [C60]，比 r03 少 15,436 KiB，差的就是增补模块。

**上限的底。** 照负责人第五项 [C61]，取带增补那一份的峰值 15,613,388 KiB 和 DenseTNT T1 实测峰值 22,372,084 KiB [C62] 中较大者，底是 22,372,084 KiB。余量由统筹定，我没有填 [C63]。

## 四　正式首读要多久（推算，不是实测）

**策略训练，每颗 21,198 秒，约 5.89 小时** [C64]。条件是 8 个线程、每种策略 25 次拟合、每次 10,000 步。G_direct 量出来每步是负数（−0.00147 秒），我按 0 计，所以这一项是下限 [C65]。

**其余部分，每颗 917.7 到 1,819.0 秒** [C66]。取的是两份整链里，每颗总时长减去它的策略训练时长。

**合计。** 每颗 22,116 到 23,017 秒 [C67]。三颗加合并共 66,685 到 69,407 秒，约 18.52 到 19.28 小时 [C68]。

**作对照。** DenseTNT T1 实测是 51,143,879,438,474 纳秒，约 14.21 小时 [C69]。

**说明。** 上面的推算假定主机负载和今晚相近；第 07 颗那样的负载如果持续，会偏长。

## 五　主表是否在策略训练之前封存（负责人第五项要我写明）

**现在跑的读本：不在。** 两份整链用的入口里没有先封一步：读本每颗先做完策略训练，然后才写盘 [C70]。

**补的一步：先封，读本一个字不改。** 新入口 entry36.py（785a348c…）[C71] 调用 seal36.py（71f3d542…）[C72]，做三件事：
1. 在策略训练开始的那一刻，把这一颗除策略对照以外的内容，写进 `<out>/early_seal/<颗>/`；
2. 正式写盘以后，逐字节比对；
3. 失败只记一行，不停，不影响后面 [C73]。

**本机自造数据上的测试，两次都通过** [C74][C75][C76]：
- 三颗都在策略训练里封上了 [C77]；
- 封存件加上策略对照，等于正式写出的那一份；24 种单字段改动都被拒 [C78]；
- 不带先封时写出的 15 份正式文件，带上先封后逐字节不变 [C79]；
- 人为让写盘报错，三颗都只记缺、不写封存件，整链照样走完，合并照样收 [C80]。

**还没做到的两件：**
1. 导出程序会不会把 early_seal 带出去，这次没有单独测。这是补充二第二节表里第五行，放行之前要补测 [N02]。
2. 这一步还没有在 241 上随整链走过。两份整链用的 kit03 里没有它 [C35]，这是补充二说好的“两份整链不等它”。

**它为什么必须上 241 走一次。** 这一步在开标签之后、策略训练之前执行，在花费之后。照放行规则，这样的步骤要先用真实入口、真实次序走一次整链（自造真值，不开标签），才能放行。

## 六　DenseTNT S6 整行（补充二第三节）

只送了一次，就收到，核对通过 [C32][C81]。取回件 rowx.json 的摘要是 8d319cc9… [C82]。

**各项都在：** 三颗各有档、换对象占比、隐藏字段、供体两侧、空池计数、带和 30 个压制标记 [C83]；合并一行另有种子限定和 K 的范围 [C84]。数值留在受限账户，本件不写。

**有一处冲突，请负责人知道。** 12-22 的回执里写着“DenseTNT 那条线归分出来的会话，你不碰” [C85]。补充二第三节写的是“负责人中午已同意把这一行补齐”，并让我做 [C86]。我照后到的补充二做了。如果本意仍是不让我碰 DenseTNT，这一行已经取过，不再送第二次。

## 七　读后按速度和 |N6| 分档：私有行够不够（补充二第四节）

**结论：** 私有行里缺一样，就是自车在第 20 帧的速度。其余几样都已经存着。

| 要报的量 | 私有行里有没有 | 出处 |
|---|---|---|
| W4、W2 | 有，每个视图各一份 | 每窗行里的 C_eval、N6、S、W4、W2、W1 [C87][C88] |
| N6 投影（取绝对值分三档） | 有 | 逐窗量模块写入的 N6_projection [C89] |
| 出手率 | 有 | N6_abstain、S_eligible [C90]，以及视图里的 S_abstain [C91] |
| 窗数 | 有 | 行数 |
| 自车在第 20 帧的速度 | **没有** | 见下 |

**速度从哪里来。** 读本从无标签输入里读 speed [C92][C93]，只拿它分描述剖面的速度档 [C94]，不写进私有行。读后要从同一份无标签输入，按窗号补这一列，不碰标签。

**还没核的一点：** 输入里的 speed 是不是第 20 帧的速度，我没核。生成这份输入的程序（cl1137）不在点名目录里。作对照：AutoBot 读本的锚点是第 20 帧 [C95]，速度取的就是这一帧 [C96]。

## 八　访问日志补记（补充一第四节）

23:43:33 在 `T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md` 末尾追加了一段，标明是补记 [C33]。日志从 10,100 字节（86b8315e…）变成 13,718 字节，新摘要 14a2f523… [C97][C98]。

这段指出了三次首读各自的访问记录在哪里：
- **AutoBot：** 每颗一件 `run/ACCESS_<颗>.jsonl`。三件的摘要都取自本机已有的终态回执 [C99]。
- **Wayformer：** 每颗目录里的 prelog、transaction、commit、wait、exit 五件，加上整轮的 internal.json。写这些件的代码见 [C100]。
- **DenseTNT：** 每颗读前的 reserve、读后的 closed，各带 .done 目录，再加结束时的 complete。写这些件的代码见 [C101]。

Wayformer 和 DenseTNT 的这些件，本机点名目录里没有逐件摘要，补记里照实写了。MTR 和 NDPNet 的首读没有批，所以没有记录。写补记时没开标签，也没连服务器。

## 九　还要多久，依据是什么

- **NDPNet T1 首读：** 没批。批了以后约 18.5 到 19.3 小时，这是第四节的推算。
- **NDPNet S5：** 还在跑 [C34]，本件不另作推算。

## 十　下一步

1. 等统筹定内存余量，写进放行件。
2. 放行件写明以下几项：8 个线程、钉的核、先封一步用 entry36，以及“导出里没有 early_seal”的补测 [N03]。
3. 带先封的入口在 241 上走一次短步数整链。依据是第五节；要统筹点头才走。
4. S5 结束后用 receive5.py 收。
5. MTR 和 NDPNet 的合并带，照派发排在以后。

## 十一　要裁定的

1. **内存余量：** 由统筹定。底是 22,372,084 KiB。
2. **带先封的入口是否在 241 再走一次整链：** 我建议走。短步数一次约 1.7 小时（两份整链实测 5,933.5 秒 [C28]）。不走的话，先封这一步第一次运行就是在正式首读里。
3. **S6 整行和 12-22 回执第三条的冲突：** 第六节已写明。

## 十二　检索范围和访问块之外的事，照实报

- **241 上只列文件名：** 为了核三个模型存够没有，在三个模型的运行目录里各做了一次（#11243）。在本机点名的 cl436 目录里也只列过文件名。
- **本机临时文件：** 本机写过一个临时文件 /tmp/ik31.py，随即删掉。
- **Wayformer 代码包：** 列过并读过 cl1328_keyan10 里的 WF21_tree.zip（点名目录），解出一份读本副本放在我自己的目录 dense_bands\wf21_tree。在这份副本里用过递归检索。用 unzip 逐个读包内 .py 的那一次循环超过 120 秒，转到后台跑完。
- **找访问记录：** 补记时在 cl436 的 s12\records 和 cl1328_keyan10（都点名）里检索过访问文件名，也在我自己的目录里检索过。
- **访问块之外：** 补记时逐个打开了 `T5\cl_mainline_next_after1328_20261218` 里的三份文件：WAYFORMER_WOMD_FIRST_READ.md、CLOSE241.txt、WF_SUMMARY_ONLY.txt。这三份是我接手记录里点名引用的。这个目录不在补充一第四节的读取范围里，在这里报一句；在那里没有做目录检索 [N04]。

```claims
C01 | sha | T5\cl1338_ndp_t1_prep\SUPP01_NDP_T1_RUNTIME_20261223.md | b26f3df4752b300329d3b2853d709765dfd2319fcd4723559bc126192f38d626
C02 | sha | T5\cl1338_ndp_t1_prep\SUPP02_NDP_T1_MEMORY_AND_EARLY_SEAL_20261223.md | ed9732bc630c5750aa820529fa13021642e0ce487d8b9f826e3c8bcecf93c005
C03 | sha | T5\cl1342_pooled_bands_womd\DISPATCH_POOLED_BANDS_WOMD_20261223.md | aed372f978e85504c66b20c2fc1ad3a9bdd99e5ef0b9199a290141b24abcd9b5
C04 | sha | T5\cl1329_keyan11\ORDER_OWNER_SUPP02_POOLED_20261223.md | 6635fed64c352e47b28beda35f2307e07f6045640789e714748e5592da34b991
C05 | line | T5\cl1338_ndp_t1_prep\SUPP02_NDP_T1_MEMORY_AND_EARLY_SEAL_20261223.md | 52 | contains "补充一和本件的结果合成一份补充报告"
C06 | ruling | T5\cl1341_mtr_first_read_prep\OWNER_FIRST_READ_ANSWERS_20261223.txt | 25 | contains "首读没有批"
C07 | line | T5\cl1329_keyan11\dense_bands\admin_band_ab_11264.txt | 4 | contains "4b0f9282efbc7ece6adfddce929f1a14f12e9776a86346232135423a96e3f961"
C08 | line | T5\cl1329_keyan11\dense_bands\admin_band_ab_11264.txt | 16 | contains "windows 5858, windows with at least 32 candidates 2046; reproduced the stored 14 keys"
C09 | line | T5\cl1329_keyan11\dense_bands\admin_band_ab_11264.txt | 15 | contains "ordered window lists the same in the three seeds: True"
C10 | line | T5\cl1329_keyan11\dense_bands\admin_band_ab_11264.txt | 19 | contains "pooled: windows 5858, windows with at least 32 candidates 2046"
C11 | line | T5\cl1329_keyan11\dense_bands\admin_band_ab_11264.txt | 20 | contains "RESULT: PASS"
C12 | line | T5\cl1329_keyan11\dense_bands\admin_band_wf_11266.txt | 4 | contains "59cea24a8c4d3f3479fabe297d25adb60a1c72f9b79a1b2de001db580ec8a31e"
C13 | line | T5\cl1329_keyan11\dense_bands\admin_band_wf_11266.txt | 16 | contains "windows 5858, windows with at least 32 candidates 1121; reproduced the stored 14 keys"
C14 | line | T5\cl1329_keyan11\dense_bands\admin_band_wf_11266.txt | 15 | contains "ordered window lists the same in the three seeds: True"
C15 | line | T5\cl1329_keyan11\dense_bands\admin_band_wf_11266.txt | 19 | contains "pooled: windows 5858, windows with at least 32 candidates 1121"
C16 | line | T5\cl1329_keyan11\dense_bands\admin_band_wf_11266.txt | 20 | contains "RESULT: PASS"
C17 | line | T5\cl1329_keyan11\dense_bands\admin_band_dt_11267.txt | 4 | contains "af8812ba40f8fd22a3146766c06647e307cf8b1d8efc807acb5785a16a555651"
C18 | line | T5\cl1329_keyan11\dense_bands\admin_band_dt_11267.txt | 16 | contains "windows 5858, windows with at least 32 candidates 1121; reproduced the stored 14 keys"
C19 | line | T5\cl1329_keyan11\dense_bands\admin_band_dt_11267.txt | 15 | contains "ordered window lists the same in the three seeds: True"
C20 | line | T5\cl1329_keyan11\dense_bands\admin_band_dt_11267.txt | 19 | contains "pooled: windows 5858, windows with at least 32 candidates 1121"
C21 | line | T5\cl1329_keyan11\dense_bands\admin_band_dt_11267.txt | 20 | contains "RESULT: PASS"
C22 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\11264_10.4.42.241\meta.json | d8efa39ceb44b7136ca39de43e38523e0ff502f902dda3e8bf415eb735c8294d
C23 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\11266_10.4.42.241\meta.json | 5f8750d2dda27368eae9cbb6800e2b1459c8cdf59834ed06bd7d15e1b2e08fac
C24 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\11267_10.4.42.241\meta.json | ac63bc848950d1ca395fc6b3b3fecc6577a05bbaddd103bb75754444cadebd2c
C25 | line | T5\cl1342_pooled_bands_womd\DISPATCH_POOLED_BANDS_WOMD_20261223.md | 41 | contains "交我的只有状态、摘要、窗数"
C26 | line | T5\cl1329_keyan11\dense_bands\render_mainline_bands_run01.txt | 1 | contains "3ecc488f7c542f30e70d2f1a54da1ff8df4d7a3c8983809be17504c47dfe0942"
C27 | line | T5\cl1329_keyan11\dense_bands\render_mainline_bands_run01.txt | 2 | contains "8d680e308e5186e33b740b30a35eb2b2e81e625526e3d66a1d156349e74fd488"
C28 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_durations_01_run01.txt | 1 | contains "start 21:27:34 end 23:06:28 elapsed_s 5933.5"
C29 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_t1s_01_call01.txt | 98 | contains "#11234"
C30 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_01_call01.txt | 3625f3267e8d5eaf68929a1eed890a59f6169ae71b023089dc94909ef2a03d97
C31 | sha | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_02_call01.txt | 0c8369dce23c5497b1a3d226fbedc930236972fbd1366ca066550f30aa768c81
C32 | line | T5\cl1329_keyan11\dense_s6row\go_row_live01.txt | 1 | contains ""n": 11237"
C33 | line | T5\cl1329_keyan11\access_log_supp\append_run01.txt | 1 | contains "time 2026-12-23T23:43:33+08:00"
C34 | line | T5\cl1329_keyan11\ndp_s5_port\l241\look_v1223231650.txt | 5 | contains "== LANE A lines=478"
C35 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_t1s_01_call01.txt | 14 | contains "74a520bd059ca410959ba5f53287432f5fcf6f068edb784b94251577fc43ab44"
C36 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_t1s_01_call01.txt | 52 | contains "ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md"
C37 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\run_t1s_01_call01.txt | 77 | contains ""policy_threads": 8"
C38 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_01_call01.txt | 6 | contains "F cpus [12, 15, 17, 18, 19, 20, 22, 23]"
C39 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_01_call01.txt | 39 | contains "F cpus [8, 9, 10, 11, 13, 14, 16, 21]"
C40 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_01_call01.txt | 18 | contains "LEN watched_imported_again 0"
C41 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_01_call01.txt | 51 | contains "LEN watched_imported_again 0"
C42 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_durations_01_run01.txt | 2 | contains "SEED 20261006 start 21:30:23 written 21:53:18 seconds 1374.2 policies_s 376.2"
C43 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_durations_01_run01.txt | 3 | contains "SEED 20261007 start 21:53:21 written 22:31:59 seconds 2318.2 policies_s 543.0"
C44 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_durations_01_run01.txt | 4 | contains "SEED 20261008 start 22:31:59 written 23:00:50 seconds 1730.8 policies_s 567.7"
C45 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_durations_01_run01.txt | 7 | contains "SEED 20261006 start 21:30:24 written 21:52:37 seconds 1333.0 policies_s 415.3"
C46 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_durations_01_run01.txt | 8 | contains "SEED 20261007 start 21:52:38 written 22:32:38 seconds 2399.7 policies_s 580.7"
C47 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_durations_01_run01.txt | 9 | contains "SEED 20261008 start 22:32:38 written 23:00:32 seconds 1673.5 policies_s 543.2"
C48 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_durations_01_run01.txt | 5 | contains "JOINT+RESULT seconds 337.6"
C49 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_durations_01_run01.txt | 10 | contains "JOINT+RESULT seconds 355.8"
C50 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_look_w1223221036.txt | 32 | contains "LOAD 67.62"
C51 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_01_call01.txt | 11 | contains "F out_bytes 1773598053"
C52 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_01_call01.txt | 44 | contains "F out_bytes 1773494432"
C53 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_01_call01.txt | 32 | contains "OUT 227408 joint.json"
C54 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_01_call01.txt | 65 | contains "OUT 123787 joint.json"
C55 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_02_call01.txt | 3 | contains "JOINT PROJECTION: complete"
C56 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_02_call01.txt | 7 | contains "category unexpected_FileNotFoundError"
C57 | line | T5\cl1329_keyan11\ndp_t1\r4\regwords\pass01\supp_first_read.txt | 5 | contains "报的正是 `unexpected_FileNotFoundError`"
C58 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_durations_01_run01.txt | 1 | contains "maxrss_kib 15613388"
C59 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_admin_01_call01.txt | 9 | contains "{"20261006": 15988109312, "20261007": 15988109312, "20261008": 15988109312}"
C60 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_durations_01_run01.txt | 6 | contains "maxrss_kib 15597952"
C61 | ruling | T5\cl1341_mtr_first_read_prep\OWNER_FIRST_READ_ANSWERS_20261223.txt | 16 | contains "按带增补那一份的峰值和 DenseTNT T1 实测峰值中较大者留余量再定"
C62 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10457_10.4.42.241\stdout.txt | 1 | contains ""maxrss_kib": 22372084"
C63 | line | T5\cl1338_ndp_t1_prep\SUPP02_NDP_T1_MEMORY_AND_EARLY_SEAL_20261223.md | 16 | contains "余量由我据这几个数定"
C64 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_durations_01_run01.txt | 15 | contains "POLICIES_PER_SEED_S 21198 hours 5.89"
C65 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\t1s_durations_01_run01.txt | 12 | contains "per_step -0.00147 per_step_used 0.0"
C66 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_estimate_01_run01.txt | 7 | contains "non_policy_range_s 917.7 1819.0"
C67 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_estimate_01_run01.txt | 8 | contains "formal_per_seed_s 22116 23017"
C68 | line | T5\cl1329_keyan11\ndp_t1\r5\l241\formal_estimate_01_run01.txt | 9 | contains "66685 69407 hours 18.52 19.28"
C69 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10457_10.4.42.241\stdout.txt | 1 | contains "51143879438474"
C70 | line | T5\cl1338_ndp_t1_prep\SUPP02_NDP_T1_MEMORY_AND_EARLY_SEAL_20261223.md | 20 | contains "全部做完才写盘"
C71 | sha | T5\cl1329_keyan11\ndp_t1\r5\entry36\entry36.py | 785a348c0c31002517dfa4cc63ac870d3fbe529af92397f340e62d5d4542c7c8
C72 | sha | T5\cl1329_keyan11\ndp_t1\r5\entry36\seal36.py | 71f3d54227f5e43151716b0b96ea326a0712f2e03f9bd8869a7a487807c86f63
C73 | line | T5\cl1329_keyan11\ndp_t1\r5\entry36\seal36.py | 25 | contains "Every step is in try/except"
C74 | sha | T5\cl1329_keyan11\ndp_t1\r5\test_seal36_01.py | fb1528fafbc2a342eda6f422d7311afa65cbd54c6e3d48ab71a2734c7c069ccc
C75 | line | T5\cl1329_keyan11\ndp_t1\r5\test_seal36_good01.txt | 16 | contains "RESULT: PASS"
C76 | line | T5\cl1329_keyan11\ndp_t1\r5\test_seal36_fault01.txt | 5 | contains "RESULT: PASS"
C77 | line | T5\cl1329_keyan11\ndp_t1\r5\test_seal36_good01.txt | 3 | contains "S1 seal ran inside policies.run for each seed ok"
C78 | line | T5\cl1329_keyan11\ndp_t1\r5\test_seal36_good01.txt | 13 | contains "S3 cases 24, caught 24"
C79 | line | T5\cl1329_keyan11\ndp_t1\r5\test_seal36_good01.txt | 1 | contains "S6 outside early_seal byte-identical to the run without the seal (15 files) ok"
C80 | line | T5\cl1329_keyan11\ndp_t1\r5\test_seal36_fault01.txt | 4 | contains "S4 the walk ended and the joint was accepted ok"
C81 | line | T5\cl1329_keyan11\dense_s6row\admin_row_11237.txt | 20 | contains "RESULT: PASS"
C82 | line | T5\cl1329_keyan11\dense_s6row\admin_row_11237.txt | 4 | contains "8d319cc9a6241bf5d1f7370247646cbbeb793f2ab6f96345868d8533b6a77ac5"
C83 | line | T5\cl1329_keyan11\dense_s6row\admin_row_11237.txt | 16 | contains "seed 20261006: tier present; switched share present"
C84 | line | T5\cl1329_keyan11\dense_s6row\admin_row_11237.txt | 19 | contains "pooled: tier present; seed qualifier present; K range present"
C85 | ruling | T5\cl1329_keyan11\ORDER_OWNER_RECEIPT_T1_20261222_r2.md | 17 | contains "DenseTNT 那条线归分出来的会话，你不碰"
C86 | line | T5\cl1338_ndp_t1_prep\SUPP02_NDP_T1_MEMORY_AND_EARLY_SEAL_20261223.md | 37 | contains "负责人中午已同意把这一行补齐"
C87 | line | T5\cl1329_keyan11\ndp_t1\walk\tree_noadd\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\basis1308.py | 9 | contains "names=['C_eval','W4','N6','W2','W1','S']"
C88 | line | T5\cl1329_keyan11\ndp_t1\walk\tree_noadd\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\basis1308.py | 20 | contains "for k in ('C_eval','N6','S','W4','W2','W1')"
C89 | line | T5\cl1329_keyan11\ndp_t1\r5\entry36\win35.py | 41 | contains "FIELDS = ('N6_projection', 'N6_threshold', 'N6_fit_mm', 'S_fit_mm')"
C90 | line | T5\cl1329_keyan11\ndp_t1\r5\entry36\flags31.py | 18 | contains "FIELDS = ('N6_abstain', 'S_eligible')"
C91 | line | T5\cl1329_keyan11\ndp_t1\r5\entry36\flags31.py | 35 | contains "v['S_abstain']"
C92 | line | T5\cl1329_keyan11\ndp_t1\walk\tree_noadd\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 79 | contains "x["speed"]>=0"
C93 | line | T5\cl1329_keyan11\ndp_t1\walk\tree_noadd\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 83 | contains "m.update(speed=x["speed"]"
C94 | line | T5\cl1329_keyan11\ndp_t1\walk\tree_noadd\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 161 | contains "r.C.speed_tier(v) for v in speeds"
C95 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl131\common.py | 13 | contains "anchor = frame 20"
C96 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl131\cache_build.py | 133 | contains "speed = float(np.hypot(t[CUR, 35], t[CUR, 36]))"
C97 | line | T5\cl1329_keyan11\access_log_supp\append_run01.txt | 2 | contains "before 86b8315ed5861efe17fc89ae675ec295a9c6dedd9855116a949ce791db3781db 10100"
C98 | line | T5\cl1329_keyan11\access_log_supp\append_run01.txt | 4 | contains "after 14a2f523f0b24bace8c59dc4779d85942c7cfe92e0175780922a7f4cd855a3d2 13718"
C99 | sha | T5\cl436_womd_reader_implementation\s12\records\cl436_formal_presign\FORMAL_TERMINAL_241.json | 200b13d1eb4fd3d6e5d7e47302a5520fb40b588459da1b5f718215eab781ac43
C100 | sha | T5\cl1329_keyan11\dense_bands\wf21_tree\wf16\supervisor.py | c1b514e447715e96f999944c351185a6076f70856f5d5f43b6f002c5a4554f94
C101 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\worker24.py | 758a3cc314b2ce863f9bab6e84d8f7dd8a7e917b71f30c137d8c802470700f40
N01 | nocode | 第四节的时长是推算：策略部分用 200 步的每步时长外推到 10,000 步，其余部分取两份整链的实测范围；不断言代码
N02 | nocode | 本句说的是一项测试没有做，不断言导出程序会怎样
N03 | nocode | 本句是下一步的安排，不断言代码
N04 | nocode | 本句报告我逐个打开了哪些文件，不断言代码
```
