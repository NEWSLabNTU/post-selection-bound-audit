# 派发 CL1137：WOMD 读取程序的真实输入阶段，今晚开工的部分（无标签）：241 CPU 上用真实历史包生成 K31 历史表并计时；MTR 06 真实账本接入；报出 DenseTNT、NDPNet 账本到 241 的接收格式

Tier 1 - 判错的代价：读取程序带着只在合成窗上验过的解码和接线去读标签，三个模型的读取都可能在访问用掉之后失败；恢复途径：本件全部不用标签，可重做，开标签另有放行件和负责人签字 [N01]。
Action: run T5\cl131_post_seed2_tools\phase_b\ssh_log.py

写于 2026-12-13 23:51，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 K31 历史特征生成进度与 MTR 输入清单 r3 的会话（读取线）[C01][C02]。

SUPERSEDED-OK ssh_log.py 同目录的 ssh_log_cl447_s15.py 是已退役的副本，连接照用原件 [C03]

转发即可执行 [N01]。负责人 23:36 定：这一阶段现在就做 [C04]。**本件不批准：** 打开任何评估标签、标注文件或原始评估分片；写任何访问记录；启动正式读取；占用显卡 [N01]。

## 0 我的失误

这份派发我原先排在 12-14 20:00，理由是要先读完读取规格、定好 241 的正式根。这个理由只挡得住带标签的部分；下面甲、乙、丙三节不依赖它，本来今晚就能派。读取线因此空等了约半小时 [N01]。

## 1 已接受的交付

- K31 历史特征生成进度：接受为 PC 合成范围的结果。它自己写明真实描述符解码没有执行、241 的实际耗时给不出 [C01][C05][C06]。
- MTR 输入清单 r3：接受。O 与 O_CERT 两行我读过，与派发 CL1132 乙节相符；其余行我没有与 r2 逐行比 [C02]。
- 对 r3 的两点补充 [N01]：
  - 负责人 23:34 定：顺序对照算双算 [C07]。所以 O_CERT 是要读的那条分支，请按要读来准备；正式授权仍写在读取放行件里。
  - O 与 O_CERT 各颗签收时，要一并绑定补充件 CL1133 要求的同机逐位核对回执 [C08]。

## 2 性质（验收计划由你写，期望值由你从代码、合同和已存输出读出）

| 编号 | 性质 | 保护什么 | 必须失败的情形 [C09] |
|---|---|---|---|
| R-1 | 在 241 CPU 上，生成器用绑定的描述符真实解码历史包里的全部历史件；每个窗的身份、截止帧、对象原序与窗口表一致 [C10][C11][C12] | 真实 protobuf 解码从未执行过 [C05] | 换一份摘要不同的描述符 [N01]；改掉一个历史件的一个字节 [N01] |
| R-2 | 历史件里没有截止帧之后的帧；生成过程不打开历史包、窗口表、索引之外的任何数据文件 [N01] | 本阶段不接触标签 [N01] | 一个含第 21 帧之后数据的假历史件 [N01] |
| R-3 | 三颗共用的 K31 历史表在 241 上生成两次，两份逐位相同；进入读取的表就是这一份，或与它逐位相同 [C13] | 负责人“先核数值再跨机”的规定 [N01] | 把对象按距离重排后的表 [N01] |
| R-4 | PC 合成验收里对列、掩码、槽数的各项规则，在真实输出上逐项成立；不沿用旧十四槽特征 [C13] | 合成窗与真实窗的差别 [N01] | 一个有效位被翻转的窗 [N01] |
| R-5 | 实测并分开报：共用历史表的耗时、峰值内存、落盘字节；每颗增量。每个数标明实测、估计或未知 [C06] | 三块的日期现在都靠估计 [N01] | 无 [N01] |
| R-6 | MTR 06 的正式账本在 241 上经读取程序的 MTR 入口真实读入：片数、每片的字段类型与形状、保留编号与首个最大值的一致性、与名单按窗口键双向连接 [C14][C15] | MTR 接线只有清单，没有跑过真实账本 [C16] | 把两片互换 [N01]；删去一片 [N01] |
| R-7 | 用 PC 上的三份索引核：全集、排除、缓存三表的序号关系，以及 MTR 实际名单到它们的映射 [C17][C18] | 清单写明这一项待真实输入阶段核 [C18] | 把一个排除窗放回名单 [N01] |
| R-8 | 场景折按合同对实际名单重算，三颗同序；实测一遍无标签全程的耗时与峰值内存 [N01] | 读取工时 [N01] | 改掉一个场景编号 [N01] |
| R-9 | 报出 DenseTNT 与 NDPNet 三颗账本到 241 时你要的接收格式：整库，还是前三十帧的派生布局；各自的字节数、接收端核什么、241 上要多少空间 [C19] | 传输派发要按你的格式写 [N01] | 无 [N01] |

说明 [N01]：
- 下文说的甲节指 R-1 至 R-5（K31 历史表），乙节指 R-6 至 R-8（MTR 06 接入），丙节指 R-9（接收格式）。
- **R-9 先交。** 开工后一小时内单独交一页，不用等甲、乙。我收到就写给 DenseTNT、NDPNet 账本线的传输派发。若你认为整库与派生布局在数值上有任何不等价的可能，写明，我按整库派。
- **241 上的根。** 无标签工作根定为 `/mnt/evo/thsxw/cl1137_reader_real_inputs`，本件新建。写之前先看盘：`/mnt/evo` 上另一条链还要写约 71 GiB [C20]。你的写入做完后，剩余空间要够它写完；不够就不写，报读数。带标签的正式根不在本件，另定。
- **输入从哪里来。** 历史包、窗口表、三份索引用 PC 上的副本传到上面的根，到站后核摘要 [C10][C11][C17]。描述符 PC 上没有，从 133 只读取那两个文件，摘要按事实表核 [C12]。MTR 06 的账本和名单已经在 241 上，只读 [C14][C15]。
- **不占显卡，不让别人。** CPU 任务用低优先级跑。起跑前记下 241 的可用内存和负载；可用内存不够你估的峰值就不起跑，报读数。别人的进程不碰。
- **环境。** 用读取线在 241 上已有的环境；路径和 protobuf 版本写进交付。要装包只装在自己的环境里。
- R-3 的两次生成之间不改任何输入。两份不同是发现，停下报告，不调线程数去凑。

## 3 现在不做的，等负责人签字或另件

- 九个排除窗回原始分片核身份 [C21]。原始分片含评估标签，属于来源访问，要负责人签；我另写签字单，不挡上面三节。
- 来源、标注、转换场景的任何核对；真实的访问权限接口；241 上带标签的正式根。
- DenseTNT、NDPNet 账本的真实接入：等R-9 之后的传输。
- 每颗的 K31 几何（要该颗的 S0）：随账本到站再做，R-5 里记为未知。

## 4 交付

1. R-9 一页（一小时内）。
2. 验收计划：上表每条一行，检查脚本的路径与 SHA-256、判据及出处、一个通过例和一个故意失败例 [C09]；计划摘要在第一次运行前记下 [N01]。
3. 甲、乙的原始输出、共用历史表在 241 上的路径与摘要、实测表 [N01]。
4. 据实测更新的两个估计：DenseTNT 第一颗、MTR 第一颗各还差多少人日和机时，分开写实测与估计 [N01]。
5. 自行修复清单；访问范围记录 [N01]。

甲、乙可以分两次交，先做完的先交，交了继续做另一节。交付位置：`T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\`，每份末尾附 claims 块并通过 commit_gate [N01]。

**工程问题** [N01]：路径、环境、传输、你自己脚本和检查的毛病，自己修了接着做，逐次列出。停下来报的：要碰标签、标注、原始评估分片或访问块之外的路径；R-1、R-3、R-6 不过；原因说不清。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪些地方。出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C22]。允许用子代理和工作流；代理的结论要由保存下来的脚本重新推出才能写进交付 [N01]。

## 5 我读了什么，没读什么

读了：K31 进度全文、阶段 H 报告 r3 全文、三份输入清单全文、事实表里历史包与描述符的行 [C01][C02][C16][C19][C12]。没读：`history_k31.py` 等程序本身、读取规格 v0.3、合同全文。所以上表只写性质，不写期望值；241 上各路径的现状是各线的报告，我没有核 [N01]。

```access
READ   | pc  | T5\cl1137_dispatch_reader_real_input_stage_now
READ   | pc  | T5\cl436_womd_reader_implementation
WRITE  | pc  | T5\cl436_womd_reader_implementation\k31_cl1027\cl1137_real_inputs\*
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\post_checkpoint_executor\work
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs
READ   | pc  | T5\cl1133_supp_cl1124_cl1132_host_check_before_order_ledgers
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 241 | /mnt/evo/thsxw/cl1137_reader_real_inputs
READ   | 241 | /home/thsxw/cl436_womd_reader
READ   | 241 | /home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209/formal
READ   | 241 | /home/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/entry/scenario_descriptor_set.pb
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/entry_s08/scenario_descriptor_set.pb
FORBID | 241 | /mnt/evo/thsxw/womd_eval
FORBID | pc  | T5\cl250_womd_eval_ledger_forward
FORBID | 142 | *
FORBID | 118 | *
FORBID | 243 | *
FORBID | 139 | *
```

```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1125_k31_pc\PROGRESS_CL1125_K31_PC.md | b5a1f940f27b731846f2418ffaf14b4d0d8b57ed8cec52b8054a1e1e72cece8c
C02 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\cl1132_answer\M6_MTR_INPUTS_r3.md | 57717d401aff8c34ddae0e63c95833b66a08ae7374d2b971827650c9e1b293c6
C03 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C04 | line | T5\cl1137_dispatch_reader_real_input_stage_now\USER_INSTRUCTION_20261213_2336_READER_NOW.md | 7 | contains "现在就可以干，可以让codex去干"
C05 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1125_k31_pc\PROGRESS_CL1125_K31_PC.md | 12 | contains "已写真实描述符解码接口，未执行"
C06 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1125_k31_pc\PROGRESS_CL1125_K31_PC.md | 19 | contains "241 的实际小时数还不能给出"
C07 | line | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\USER_INSTRUCTION_20261213_2334_FOUR_RULINGS.md | 7 | contains "顺序对照算双算"
C08 | sha | T5\cl1133_supp_cl1124_cl1132_host_check_before_order_ledgers\SUPP01_CL1124_CL1132_HOST_CHECK_BEFORE_ORDER_LEDGERS.md | 90dba0e144d7daa78293d3d0a5f73fd4d5749783475e8b17b5a2b5f70ad2401a
C09 | plan | CL1137.R-1:R-9
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\FACTS_CL1118_r2.tsv | 72 | contains "native_history_stream_v1.tar	sha256 83db559aaeb17960ea9e345d8c14c1fd52449a1a7119bb7d71e3578bd71aa794"
C11 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE_r3.md | 17 | contains "P/final_evidence_r4/native/windows.jsonl"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\FACTS_CL1118_r2.tsv | 73 | contains "3b305b7c8d28dfa5ee60618d7cd48c5c91aeb5c242f633ef50392776c5bf309a"
C13 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE_r3.md | 20 | contains "进入读取的表须由 241 生成，或与其逐位相同"
C14 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\cl1132_answer\M6_MTR_INPUTS_r3.md | 20 | contains "/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209/formal"
C15 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\cl1132_answer\M6_MTR_INPUTS_r3.md | 27 | contains "/home/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209"
C16 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\REPORT_CL1114_H_r3.md | 112 | contains "MTR 还需正式字段头"
C17 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE_r3.md | 18 | contains "P/indexes"
C18 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\cl1132_answer\M6_MTR_INPUTS_r3.md | 28 | contains "MTR 实际映射和排除来源仍待真实输入阶段核"
C19 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE_r3.md | 27 | contains "241 接收根、格式及路线待定"
C20 | line | T5\cl1005_multi_object_autobot_dev\womd_port\cl1121_gpu_read\REPORT_CL1121_GPU_OCCUPANCY_241.md | 69 | contains "还要写约 71 GiB"
C21 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1125_k31_pc\PROGRESS_CL1125_K31_PC.md | 31 | contains "仍需完成九个排除窗的原始身份核对，范围另按授权"
C22 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、范围、约束、未核事项与阅读说明
```
