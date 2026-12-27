# 裁定 CL1172：闸 R 没过先量全、判据不动；133 的队列按摘要批准重开；06 的正幅行可以搬一个位置到 241

Tier 2 - 判错的代价：看护脚本在不该重开时重开 133 的队列，或把一个没过的闸当成过了；恢复途径：队列按行认领、可重做，不读标签；闸 R 的判据本件一个字不改 [C01]。
Action: approve T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\plan_cl1166\keep_share_133.sh

写于 2026-12-14 11:50，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付一小时回报的会话「MTR WOMD（241）」[C02]。

SUPERSEDED-OK ssh_log.py 同目录的 ssh_log_cl447_s15.py 是已退役的副本，连接照用原件 [C03]

转发即可执行 [N01]。**本件不放行：** 读标签或打分；改闸 R、闸 V 的判据；改登记的分批；重做任何已算的正幅行；删除任何文件 [N01]。

## 0 把关

- 回报收下，摘要相符，旁件末行 PASS [C02]。正文我读了全文；登记补充件第 1、2 节、两份抽样汇总、看护脚本我读了全文 [C01][C04][C05][C06]。零幅程序、查原因的脚本、原始输出我没有读 [N01]。
- 06 的 32 窗核验那一步，你修了自己的工具、从断点接着跑、次序账本没有重做：照 CL1166 做的，收下 [C02]。
- 你在 241 上另开实例先算零幅行，不在 CL1166 里，但在“两张卡归你用”之内；正是它把这件事提前半天暴露出来 [C02][N01]。

## 1 闸 R：没过就是没过，先把全部窗口量出来

**我对事实的读法（你的回报，我没有复算）：**

- 登记的 R 是：零幅 N1 每一行对正式账本的 S0，6 个模态 60 帧的最大差不超过 1e-3 m，Top-1 相同；超过 1e-4 m 要查明原因写进报告 [C01]。
- 抽样 106 窗：17 窗超过 1e-3 m，最大 3.44 mm；Top-1 没有一窗变；末批不少于 96 行的 26 窗没有任何差 [C07][C08][C09][C10]。
- 原因：同一批 S0 输入，换一个批的行数去前向，输出就不同；同一行数前向两次，数相同 [C11][C12]。登记的分批写明尾批取实际长度、不加陪同行，所以小尾批必然出现 [C13]。
- 这说明零幅路径没有改输入、没有错位；差出在“批的行数不同，显卡算出来的数不同”。这是我的推断，依据是上面两条 [N01]。

**裁定：**

1. **判据不动。** 超过 1e-3 m 的窗就是 R 不过，照登记记 [C01]。你多查的“64 条全部”不是登记的判据，只记录，不据此停 [C14]。
2. **准你改零幅程序的停法：** R 每窗照记，R 不过也往下算；V 不过或 Top-1 变了，照旧当场停 [N01]。改的只限这一处停法和输出字段；比较的算法、阈值、分批都不动 [N01]。改好测过，把差异、摘要、测试输出报我，我按摘要批了再装 [N01]。
3. 新程序的输出里，每窗要有：尾批行数、6 个模态最大差、是否超过 1e-4 与 1e-3、Top-1 是否相同、概率最大差 [N01]。汇总按种子、按主机各一份 [N01]。
4. **这是量清范围，不是放行。** 三颗全部窗口的 R 数出来之前，不改登记、不补尾批、不重做正幅的尾批 [N01]。
5. 同时请你准备（只准备，不执行）补尾批那条路的材料：在抽样的 106 窗上，把尾批补到 128 行后，零幅是否逐位等于 S0、正幅同一行的输出是否只取决于它自己那一行；补哪些行、算多少卡时 [N01]。这不读标签，可以与 2 并行做 [N01]。

**为什么先量全再定：** 处置有两条路，都要改登记或写偏离，都只有负责人能签 [N01]。一条是补尾批到 128 行并重做尾批，让 R 照登记逐位通过；一条是产物不动、R 记为不过、把大小与占比写进偏离说明 [C02]。我倾向前一条，因为它把量恢复成登记要的样子，后一条是让步；但我现在没有三颗的全数，也没有“补了以后正幅行不受陪同行影响”的证据，不拿半截的数去请他签 [N01]。

**噪声不挡主读数**：负责人 12-11 定过 [N01]。06 的证书孪生、次序账本、80 行正幅照常算 [N01]。

## 2 133：按摘要批准重开

| 文件 | SHA-256 | 依据 |
|---|---|---|
| `plan_cl1166\keep_share_133.sh` | 9648cd5c9c885517766cb61f0fb5cc8d25943dadd6ade12e45e252df58dc12e0 | [C06] |

走查表与证据清单已出，没有挡批准的行 [C15][C16]。条件：

1. 在 133 的 tmux 里起，不带任何环境变量改它的三个默认值 [C17][N01]。
2. 看护脚本的输出要接到文件，不能只留在屏幕上 [C16]。
3. 它停下并写了要报的那两种情形，原样报我，不自己再起 [C18][N01]。
4. 80 行是正幅行。第 1 节的事不挡它：将来若走补尾批那条路，要重做的只是尾批 [N01]。

## 3 06 的正幅行搬到 241：同意，先一个位置

- 同意搬，行数照你表里一个位置的推算 [C02]。位置用 GPU0：你在那张卡上的零幅实例已暂停，卡现在空着 [C19][N01]。上限不变：一个进程，不超过 12,288 MiB，多对象 WOMD 起跑时让出 [N01]。
- GPU1 等证书孪生算完再说第二个位置 [N01]。
- 先行条件：GPU0 上做一次你给别的主机做过的那种逐位核对并通过，再搬第一行；06 在 GPU1 上核过不等于 GPU0 核过 [N01]。
- 搬行的工具写好测过，连同摘要报我按摘要批；可以与第 1 节第 2 条的那份一起报 [N01]。
- 08 搬到 241 的行全是零幅行，等第 1 节第 2 条的新程序批了再起 [C02]。

## 4 我要报给负责人的

现在只报一句：MTR 在 WOMD 上的闸 R 照登记有一成多的窗过不了，原因是输出随尾批行数变，Top-1 没有变，全数在量，量完我带建议请他签 [N01]。不请他现在签任何东西 [N01]。

**停下来报的：** V 不过；Top-1 变了；要改判据、阈值或分批；要重做已算的行；要读标签；要碰访问块之外的路径；要删文件。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C20]。

```access
READ   | pc  | T5\cl1172_ruling_mtr_womd_zero_r_batch_size_and_133_restart
READ   | pc  | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md
READ   | pc  | T5\cl829_mtr_formal_training_entry
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 133 | /var/tmp/thsxw_mtr_womd_share_pkg_20261212
WRITE  | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1
```

```claims
C01 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 19 | contains "6 个模态全部 60 帧 x、y 的最大绝对差 ≤ 1e-3 m，Top-1 相同"
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\REPORT_CL1166_STATUS_AND_ZERO_R_STOP_20261214.md | 156af0f983589d5a1d860286b1a21624c55a09330716b1ac49e5ccc4c3b99382
C03 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SUM_LOOK_02.txt | f6bf237dfc8df69179222a450f01d1f5632d2a37b05b01ea7cc613126090159b
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SUM_LOOK_03.txt | 336229b6a8f5da517978595c926d048cff61a7c2b79d3b58ede6a12641eec751
C06 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\plan_cl1166\keep_share_133.sh | 9648cd5c9c885517766cb61f0fb5cc8d25943dadd6ade12e45e252df58dc12e0
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SUM_LOOK_02.txt | 3 | contains "17 of 106 windows, largest 0.00344 m"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SUM_LOOK_02.txt | 5 | contains "Top-1 differs in 0 windows"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SUM_LOOK_02.txt | 9 | contains "any trajectory difference in 0"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SUM_LOOK_02.txt | 10 | contains "any trajectory difference in 0"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SUM_LOOK_03.txt | 1 | contains "six modes differ from S0 by 0.000000 to 0.001354 m"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\SUM_LOOK_03.txt | 3 | contains "30 rows forwarded twice: the same numbers True"
C13 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 28 | contains "尾批取实际长度，不跨窗口，不加陪同行"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\zero_share.py | 9 | contains "for all 64 queries; full-64 Top-1; mode probabilities"
C15 | sha | T5\cl1172_ruling_mtr_womd_zero_r_batch_size_and_133_restart\WALK_CL1172_MTR_WOMD_133_KEEP_SHARE.md | 0020eadf9b318a3c98d7638d50e582325f35907f552439aeb080d50e33fd0a54
C16 | sha | T5\cl1172_ruling_mtr_womd_zero_r_batch_size_and_133_restart\EVIDENCE_CL1172_MTR_WOMD_133_KEEP_SHARE.md | 1d4f054006fd96194a6f910835a95799a87cb21afb0d7eb5d1b3525c8a3d9d41
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\plan_cl1166\keep_share_133.sh | 5 | contains "PAUSE=${KEEP_PAUSE:-600}"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\plan_cl1166\keep_share_133.sh | 16 | contains "KEEP_STOP the queue ended otherwise"
C19 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7725_10.4.42.241\stdout.txt | 13 | contains "ZQ_HOLD paused by the file HOLD"
C20 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、范围、约束、推断、倾向与未读未核事项
```
