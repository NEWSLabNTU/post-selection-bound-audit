# 给科研（11）的补充指令｜243 最小无标签复放：NDPNet 零幅两类异常
Tier 1 - 判错的代价是 243 的卡白用几小时，或把一次复放读错；恢复途径是重算，本件只写新目录、零幅度、不读标签。
Action: run T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\n0_ledger_r5.py

写于 2026-12-19 17:37，主线总表（Claude 接手）。收件：科研（11），即交付 `T5\cl1329_keyan11\REPORT_ROUND_K6_A03_MERGED_KEYAN11_20261219.md` 的会话 [C04]。接在 `T5\cl_mainline_supp_243_20261219\SUPP_KEYAN11_243_NDPNET_MTR_20261219_r2.md` 第三节之后 [C01]。

**负责人转发本件，即批准第 2 节所列的复放，范围以第 2 节为限。** HP07-a05 的状态、K6 a03 的对照与发号排在本件之前，本件只用你等待的时间。243 的卡现在空着，条件齐就起，不必再问。

## 1 为什么做，回答哪一个问题

- 上一件写明：旧证据分不开两种会改变后续处置的解释时，才考虑复放 [C02]。你下午读完检查记录后报告，日志里没有能定论的记录 [C05]。条件已经满足。
- 这件事服务的是 NDPNet 在 WOMD 上的噪声对照和数值可复现性说明，属于辅助实验。NDPNet 的无噪声主读不等本件。
- **只回答一个问题：原批里出现异常的那些行，在原条件下再算几遍，重放彼此之间会不会自己散开到同样的量级。**

## 2 复放范围（批准的全部内容）

对象照上一件的指定：轨迹漂移取 N2 06 的第 17 片，首选变化取 N1 08 的第 18 片 [C03]。

| 组 | 做什么 | 遍数 |
|---|---|---:|
| A | N2 06 第 17 片整片，用原片的窗口清单和原顺序 | 3 |
| B | N1 08 第 18 片整片，同上 | 3 |
| C | 每片只取两窗：一个异常窗，加同片一个没有异常行的窗 | 各 3 |

- 每一遍是一个新进程，命令行照原作业对该片的调用，只换输出目录；C 组另换窗口清单 [C08]。
- 一次只起一个进程。原批 N1、N2 曾并行，这一点与原批不同，报告里照写。
- 顺序是 A、B、C。先在原片上下文里重放，再只改“片内其他窗是否在场”这一个因素。
- 做完这十二遍就停。不加遍数，不换对象，不因为结果不如所想再跑。

估时（推算，非承诺）：N1 08 最长的一片 47.7 分钟，N2 06 最长的一片 162.0 分钟 [C17] [C18]。两片各三遍，卡时上限按这两个最长值相加。实际用时请报。

## 3 科学约束（不可改）

1. 不读标签、真值、私表和封存件。幅度为零，不启正幅，不扩 N2 的种子。
2. 入口用原字节，摘要与原配置所记相同 [C06]。解释器、Torch、权重、输入目录、设备与卡，都按该片原作业的记录取。不换机，不换库，不改精度，不加确定性开关。
3. 原账、原检查产物、原反例只读，一个字节不动。本件的产物只写新目录，不替换、不并入任何原账。
4. 判线不动：首选不同照记；坐标差沿用 1e-3 m 和 1e-4 m 两条原有读数线 [C15] [C14]。本件不放行闸 R、闸 V，不改判据。判据修订另案送负责人。
5. 只报同键差值、分数差、首选是否相同、前二分数间距和计数。不外发逐行坐标。

## 4 读数与两种结果

对每一遍，在异常行和对照行上各记四个量：全 60 帧最大单坐标差，前 30 帧最大单坐标差，分数差（以 2^-24 为单位），首选是否相同。再记该行原批的前二分数间距。比较三种配对：重放对原批同键行，重放对 S0，重放彼此。

- **重放自己散开：** 任一对重放在原异常行上首选不同，或全 60 帧差超过 1e-3 m。这支持“同条件下数值不定”的解释。后续是按实测分布修订零幅判据，送跨家族复核，再由负责人批。
- **未复现：** 十二遍在原异常行上彼此首选全同、全 60 帧差都不超过 1e-4 m，却与原批仍有原来的差。这说明原生产那一次另有原因。NDPNet 的后续读取前要先查清，照报，不解释成通过。
- 介于两者之间的，照实报分布，不归类。

对照行用来看同片里没有异常的窗是否同样安静。只在对照行上散开、异常行不散开，也照报。

## 5 验收性质

脚本、期望值、该过和该不过的例子由你写进验收计划，先记摘要再跑。

| 性质 | 防什么 | 该不过的例子 |
|---|---|---|
| 每遍的键集合与原片同一组键相同 [C19] | 漏行、错片 | 少一行 [C20] |
| 权重、入口、输入、幅度零与该片原记录相同 [C21] | 拿错种子或入口 | 换成另一颗的权重 [C22] |
| 产物只落在本件的新目录 [C23] | 改到原账 | 审计里出现新目录以外的写 [C24] |
| 配对比较的脚本在两份相同输入上读数为零差，在人为移动一帧的输入上读出该差 [C25] | 比较脚本读错列或读错帧 | 第 45 帧移 2e-3 m 而读数不变 [C26] |

## 6 交付

先回一句实际启动或卡点。做完后并进下一次正常的 Markdown 总报，用一小节写：十二遍各自的退出与用时，上一节的读数表，属于哪一种结果，哪些没查到。不另做一套材料，不做 PDF。做完就停，卡空出来照报。

## 7 授权与防错

- 工程问题在上述约束内自己解决，事后列出。先看卡：空闲显存够原配置的每进程用量即可起，不必等别人的进程退出 [C10]。不碰别人的进程，不用 sudo，不删任何文件。
- 单遍沿用原包的时限 [C11]。到时限未完就停下来报。
- 停下来报的：要读访问块以外的路径；身份或键对不上；原片的清单、配置或原批产物找不到；任何一遍非零退出且原因不明；要改第 3 节任何一条。
- 要防的做法：改检查直到通过；用多跑几遍换一个想要的结果；把整片最大差当作某一行的差；把十二行同窗的变化当成十二个独立场景。看不懂的地方停下来问，不猜。
- commit_gate 对你自己未交付草稿的拒绝，只涉及标注的，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下。
- 检查纪律照 v4：`T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C27]。

第一步的只读核实（一并回报）：N2 06 第 17 片与 N1 08 第 18 片的原窗口清单、原作业配置和原批产物在 243 上的实际路径 [C28]；异常窗与对照窗的窗号，从你已获准只读的检查记录里取 [C29]。

```access
READ | pc | T5\cl_mainline_supp_243_replay_20261219
READ | pc | T5\cl_mainline_supp_243_20261219
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl1329_keyan11
WRITE | pc | T5\cl1329_keyan11\*
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ | 243 | /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
READ | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
READ | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
READ | 243 | /mnt/disk1/thsxw/cl1167_ndpnet_repeat243
WRITE | 243 | /mnt/disk1/thsxw/k11_ndp_replay_20261219
```

```claims
C01 | sha | T5\cl_mainline_supp_243_20261219\SUPP_KEYAN11_243_NDPNET_MTR_20261219_r2.md | 5c11103615f386bd6f937424ebb61166b728dfdf42699fc846800112a0adde0f
C02 | line | T5\cl_mainline_supp_243_20261219\SUPP_KEYAN11_243_NDPNET_MTR_20261219_r2.md | 38 | contains "仅当旧证据无法区分两种会改变后续处置的解释时再考虑复放"
C03 | line | T5\cl_mainline_supp_243_20261219\SUPP_KEYAN11_243_NDPNET_MTR_20261219_r2.md | 40 | contains "首选变化优先取 N1 08 的 s18 异常窗，轨迹漂移优先取 N2 06 的 s17 代表键"
C04 | sha | T5\cl1329_keyan11\REPORT_ROUND_K6_A03_MERGED_KEYAN11_20261219.md | c79e3d06e9374783a8d36f22dc234265a7a72b3605fe886d8ac926551b0fe101
C05 | line | T5\cl1329_keyan11\REPORT_ROUND_K6_A03_MERGED_KEYAN11_20261219.md | 61 | contains "没有能定论的记录"
C06 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\n0_ledger_r5.py | f45a3def497181f2259ee707661d1ae6ce7912550c324bc628a3e19101a9636a
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 7bdb5287434469b8328818766450bcdf871784c5f1b3f7d460e6341d64558c70
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 147 | contains "'--windows', f'{J}/shards/{n}.txt', '--device', C['device']"
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\config_N1.json | b6c1351b10b0ad3ec1a2592309ae572399566988be9ec7340edf5cd59c7fa948
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\config_N1.json | 18 | contains "need_mib"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\config_N1.json | 30 | contains "limit_s"
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 8531edf9ce3cc947cb52b136d8898da5a7c341674db722c588ee4f35bc74bca4
C13 | sha | T5\cl1180_dispatch_243_next_ndpnet_zero_n1\DISPATCH_CL1180_243_NEXT_NDPNET_ZERO_N1.md | 375cdb490de0605ec562b301a8c2229af6c2af819d82fe7882dd98ac45a6b688
C14 | line | T5\cl1180_dispatch_243_next_ndpnet_zero_n1\DISPATCH_CL1180_243_NEXT_NDPNET_ZERO_N1.md | 74 | contains "超过 1e-4 m 的要查明原因"
C15 | line | T5\cl1180_dispatch_243_next_ndpnet_zero_n1\DISPATCH_CL1180_243_NEXT_NDPNET_ZERO_N1.md | 68 | contains "门限 1e-3 m 不动"
C16 | sha | T5\cl1329_keyan11\ndp243\RECEIPT_243_02.txt | f79bca71b4f253d458bac7d895023d7b9c37c748ca92308b7080fe8da802efaa
C17 | line | T5\cl1329_keyan11\ndp243\RECEIPT_243_02.txt | 82 | contains "longest 47.7"
C18 | line | T5\cl1329_keyan11\ndp243\RECEIPT_243_02.txt | 109 | contains "longest 162.0"
C19 | plan | A1.P1
C20 | plan | A1.F1
C21 | plan | A2.P1
C22 | plan | A2.F1
C23 | plan | A3.P1
C24 | plan | A3.F1
C25 | plan | A4.P1
C26 | plan | A4.F1
C27 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C28 | server | paths on 243 of the original shard lists, job configs and products of N2 06 shard 17 and N1 08 shard 18 | executor verifies in step 1
C29 | server | window numbers of the anomalous and control windows, from the check records under the granted read | executor verifies in step 1
```
