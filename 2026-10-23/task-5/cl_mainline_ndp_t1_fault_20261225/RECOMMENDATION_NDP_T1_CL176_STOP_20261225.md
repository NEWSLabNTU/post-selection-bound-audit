# 给负责人的建议：NDPNet WOMD T1 停在 CL176“正向并列须为零”，怎么处置

Tier 3 - 若判错，会在看过停止信息以后不当地改登记规则，或白白放弃已经花掉的三颗读取；负责人定之前都能改正 [N01]。
Action: none

写于 2026-12-25 10:10，主线总表（二）（Claude 对话）。依据是科研（11）的停报 [C01]。**本件是建议，不是批准；重算要等负责人定** [N02]。

## 〇　结论

1. 停下的是登记第 7 项里 CL176 这一组描述量在一对种子上的计算。登记没有让它管主表；主表没写出，是程序把扩展放在了写盘之前，不是登记的要求 [N02]。
2. 建议在旁目录、不开标签源，从盘上三颗私表重算合并：主表那一段代码不改，扩展逐块隔离 [N02]。
3. CL176 照登记口径记“因正向并列未出”；另列一份标明事后的敏感性，并核对结果是否与取哪一个并列格无关 [N02]。
4. 要披露的五件在第三节 [N02]。

## 一　登记原文与后果（统筹第 1 问）

- **规则原文。** 读取规格第 3 步：“CL176 requires zero positive ties even at L=1; CL168 deterministic tie breaking does not discharge that check” [C02]。规格第 073 至 085 行每行都写着“zero positive ties required even at L=1; failed handoff stops” [C03]。移植规格：正向并列让 CL176 失败，即使 CL168 已按它的并列规则选出了一个 [C04]。
- **这条规则的来由。** nuPlan 的原程序写明：并列时 CL176 取账本次序的第一个，CL168 取出槽号小、再按换入 ID 字节序的那个；所以原程序数并列，有就停，“那时要去比两种次序” [C05]。它是一道防两处选到不同格的闸，没有规定有并列时结论是什么 [N02]。
- **登记写到的后果。** 失败即停，不提升失败的暂存，不启动依赖它的下一步 [C06]。依赖的方向是 CL176 依赖 CL168 的两张表，先封那两张再做 CL176 [C07]；反过来不依赖 [N02]。CL176 的带不进任何读法、门槛或预测 [C08]。
- **主表与它的依赖：没有。** 合同 R3 写明无关的 W 结果不因此自动失败 [C09]。04 号补充登记写明跨种子的量不再读真值，只用各颗写出的东西 [C10]。代码上，主表各量在进扩展之前已经算完 [C11][C12]，写盘却排在合并函数返回之后 [C13]。程序自己的注释是要保住主表 [C14]，这一处没有做到 [N02]。
- **被一并带停的另外四样。** 同一个扩展调用里还有 K3a 的定向迁移（CL168，有自己登记的并列规则）[C15]、K3b 的三颗迁移比、第 11 项 [C16]、投影符号站点 S5 [C17][C18]。它们对 CL176 没有登记上的依赖。K3a、K3b 是论文第一问“事后收益的场景特异性”的跨种子证据，S5 是投影符号的扩展站点，这四样都要拿到 [N02]。

所以统筹问的“停的是整次读取，还是扩展部分”：照登记，停的是 CL176 这一组在有并列的那一对上的输出；照这次的程序，被带停的是整个合并 [N02]。

## 二　能不能不读真值重算（统筹第 2 问）

**能。** 合并的输入是盘上三颗的私表，按签过的摘要核对后载入 [C19]，不碰标签源。科研（11）已有一个在新的旁目录重做合并的程序，写明不进原目录 [C20][C21]。

**但要改一处程序。** 照原代码重算会停在同一处 [C22]，所以要把扩展从主表里隔开。04 号补充登记有一句“真值运行只做一次；中途失败即停，不改代码重跑” [C23]，这是要您明确取舍的地方 [N02]。我的读法：那一句管的是真值运行；合并照同一节第 4 条本来就是读后、不读真值的一步 [C10]。您批示里的“一次，三颗，不重试”没有被碰，因为不重读 [C24]。

我要求重算满足的性质（怎么做由科研（11）定）[N02]：

1. **主表。** 主表部分由与首读相同的代码行算出，以文件摘要和差异为证；输入三颗的摘要与首读回执相同；原目录只读。该拒的例子：任一颗私表的摘要与回执不同 [N02]。
2. **扩展逐块隔离。** CL168（每对）、第 11 项、迁移比、投影站点、CL176（每对）各自成块。一块停下只记这一块的停因，不带停别的块，也不带停主表 [N02]。
3. **CL176 的登记口径。** 有正向并列的那一对，CL176 各行记“未出：正向并列，N 窗”，不给数；没有并列的对照常给 [N02]。
4. **CL176 的事后敏感性**（另表，标明事后、非登记）。并列时分别取三种：K3a 已登记的次序（出槽号小、再按换入 ID 字节序）[C15]；账本次序的第一个，也就是现在代码取的 [C25]；账本次序的最后一个。三种取法下 CL176 各表逐值比较。相同（差不超过 1e-9）就给一份值并注明与取法无关；不同就给范围，不作读法 [N02]。
5. **先在造数上走通**，造数里要有一个带正向并列的窗，和一个并列的两格在另一颗里预测不同的窗；我读过差异再在盘上三颗上跑 [N02]。
6. 判读仍走原来的导出路径，不新开受限文件给人看 [N02]。

**无标签重复候选检查**（统筹已批）请给我这几样 [N02]：

- 每颗、每窗，替换动作里存储预测逐位相同的组有哪些 [N02]。
- 这些组是整列相同（两个换入对象对每个出槽都给同样的预测）、整行相同，还是与对应的“只删不换”动作相同 [N02]。
- 三颗之间这些组是否一致 [N02]。
- 有这种组的窗数，占可替换窗 3,247 的多少 [C26]。

它回答两件事。一是并列是不是候选构造带来的：是，就与真值无关，第 4 条的三种取法大概率给同样的值。二是 NDPNet 是不是对一部分换入对象“看不见”：是，就关系到论文怎么读它的事后上界和“实际改变输入对象”的那一问，这本身是一条该写的模型事实 [N02]。

## 三　要披露的

1. 首读的合并在扩展部分停下，主表没有在首读进程里写出；主表是事后在旁目录由同一段代码、同一批盘上私表重算的，没有再读真值 [N02]。
2. 停因是登记的 CL176 零并列闸；停下的位置带有的那一点结果信息，记在内部件里 [C27]。
3. 重算时程序改了哪一处（扩展隔离），差异公开 [N02]。
4. CL176 在 NDPNet 上照登记口径哪几对未出；事后敏感性单列并标明事后 [N02]。
5. 起跑前的走查漏了这条登记停止，无标签暴露检查是读后才做的 [C28]。

## 四　请您定的三件

1. **批准在旁目录不读真值重算合并**：主表代码不改，扩展隔离；对 04 号“不改代码重跑”那一句作第二节的读法，并披露 [N02]。
2. **CL176 的处置**：登记口径记“未出”，事后敏感性照第二节第 4 条单列。您若不要事后敏感性，就单记“未出” [N02]。
3. **访问日志的措辞**，建议：“三颗已读，各一次。合并在扩展部分因 CL176 零并列闸停下，主表未在首读进程写出。经负责人批准，在旁目录由盘上三颗私表重算合并，未再读真值。” [N02]

## 五　另一种做法，和什么会让我改主意

- 另一种做法是把 T1 记为“三颗已读、合并未出”，到此为止 [C29]。我不取：主表与这道闸没有登记上的依赖，放弃它等于白费三颗读取，NDPNet 这一格就空了 [N02]。
- 若无标签检查显示没有重复预测而并列仍然出现，并列就来自真值下两条不同预测碰巧同分。那时第 4 条的三种取法多半给不同的值，CL176 就报范围、不作读法。主表的重算不受这一点影响 [N02]。

## 六　我的错

- 12 月 24 日我答复“可以起跑”时，只读了 NDPNet 主程序与 DenseTNT 那份的差异段，没有通读，没有看到扩展调用排在主表写盘之前 [C12][C13]。
- 起跑前该把“会停下整次运行的登记停止”逐条列出，并查它的无标签暴露。这一条我自己的把关规则里写着，例子就是零正向并列；这次没有执行 [N02]。

## 七　我没有核的

- 三颗私表和受限目录里的任何文件我都没有打开。并列有多少窗、落在哪一对，不知道 [N02]。
- 扩展程序里站点那一段，和旁目录重做合并的那个程序，我没有读；差异交来时一起读 [N02]。
- DenseTNT 走同一条路为什么没有触发，没有查 [N02]。

```claims
C01 | sha | T5\cl1329_keyan11\REPORT_T1_FAULT_CL176_20261225.md | 8d507fbde6939c3b3bf3d4ac0cdeb9adebafa359b597db01063c54aead878f5a
C02 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 61 | contains "CL176 requires zero positive ties even at L=1; CL168 deterministic tie breaking does not discharge that check"
C03 | line | T5\cl430_womd_reader_spec\out\SPEC_WOMD_READER_v0_3.md | 234 | contains "zero positive ties required even at L=1; failed handoff stops"
C04 | line | T5\cl306_womd_wrapper_port_and_window_order\SPEC_CL306_v0_2.md | 82 | contains "A positive tie fails CL176 even if CL168 selected a unique winner by its tie rule"
C05 | line | T5\cl176_cross_seed_additivity\cl176_cross.py | 16 | contains "this script counts tied maxima and stops if any exists (then the two orders would have to be compared)"
C06 | line | T5\cl306_womd_wrapper_port_and_window_order\SPEC_CL306_v0_2.md | 83 | contains "never promote failed staging or start its dependent CL176"
C07 | line | T5\cl418_execution_amendments_cl306_cl308\out\AMENDMENT_01_SPEC_CL306_v0_2.md | 40 | contains "T4 before starting CL176"
C08 | line | T5\cl306_womd_wrapper_port_and_window_order\SPEC_CL306_v0_2.md | 91 | contains "Neither interval enters a reading, decision threshold or forecast"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 73 | contains "Unrelated W results do not automatically fail"
C10 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "不再读真值，只用各颗种子的进程写出的东西"
C11 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 308 | contains "basis1308.combine(P,out,M,VIEWS[0],draws)"
C12 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 309 | contains "projected.joint(name,products,matrix=M)"
C13 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 416 | contains ".write_bytes(encode(j))"
C14 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 421 | contains "Preserve the signed primary handoff even if supplemental arithmetic fails"
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 72 | contains "positive ties by smallest outgoing slot then incoming ID in UTF-8 byte order"
C16 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\projected.py | 229 | contains "cl168=summary(r),cl176=summary(r176)"
C17 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\projected.py | 284 | contains "projection=site(name,products,ids,passing)"
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 75 | contains "architecture-secondary"
C19 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 344 | contains "need(l.digest(path)==pin,"
C20 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL03_20261224.md | 42 | contains "t1_rejoin2 可在新的旁目录补做"
C21 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\WALK_NDP_T1_FINAL03_20261224.md | 227 | contains "Never into the original root"
C22 | line | T5\cl1329_keyan11\REPORT_T1_FAULT_CL176_20261225.md | 42 | contains "照原代码再算一次会在同一处停下"
C23 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 559 | contains "中途失败即停，不改代码重跑"
C24 | line | T5\cl1329_keyan11\ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md | 3 | contains "一次，三颗，不重试"
C25 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\wrappers.py | 331 | contains "hit = np.flatnonzero(flat == flat.max())"
C26 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 25 | contains "3,247 replacement-eligible"
C27 | line | T5\cl1329_keyan11\REPORT_T1_FAULT_CL176_20261225.md | 32 | contains "出错位置本身带有部分结果信息"
C28 | line | T5\cl1329_keyan11\REPORT_T1_FAULT_CL176_20261225.md | 31 | contains "这是我起跑前的漏项"
C29 | line | T5\cl1329_keyan11\REPORT_T1_FAULT_CL176_20261225.md | 57 | contains "三颗已读、joint 未出"
N01 | nocode | 分级说明
N02 | nocode | 主线总表的判断、建议与请求；或我本轮读登记与代码得出的结论
```
