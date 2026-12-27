# CL1311 独立复核｜怎样更早拿到第二、第三个模型的论文结果
Tier 2 - 排程判断失误会影响正式对照。按原始记录重算，异常只影响相应阶段。
Action: none

2026-12-16，台北时间。139、241、118 主表采至 21:39，末次复查 21:42，另三机 21:31。仅查本机文件、代码、行政计数和进程，未打开预测实件、训练私表、真值或标签，未操作作业。本次核对本机 r4 的 109 条来源绑定、索引 111 项及压缩包 10 件，摘要与字节相符，未另查云端。[C01] 第 5–7 行，[C02][C03][C04][C05] 第 1–6 行。[C06] 为离线复算脚本。

**结论**　07 已在 139 提前开跑，与 241 上的 06 真正并行。08 已获条件许可，尚未启动。Wayformer 训练校正表已收到，DenseTNT 新主账还没生产，AutoBot 留出尚未打开历史锚。CL1311 新增第二、第三模型正式收益数字均为零。[C01] 第 15–21、33–41、53–57 行，[C04] 第 535–634 行。

**21:42:24 增量核验**　07 F 已到 2,078 窗、1,183,441 动作（37.56%）。06 C 的三类提交数已从 3,050 增至 3,052，1,698,769 动作（53.92%）。这段时间新增两窗共 4,262 动作。更新速度 5.319 动作/秒，推至 12/20 01:31，比 139 顺序计算估计晚 16.3 小时。118 仍为 188 片。后文保留较早切片与估算，结论不变。[C54] 第 1–7 行及随附原始命令输出。

## 先处理会影响出数的事

| 主线 | 现在可以推进的工作 | 到哪一步才能报论文数字 |
|---|---|---|
| Wayformer WOMD | 先接通训练表受限路径、真实资格和正控，排好三颗顺序对照 WF-O。缺口一次列齐，主读不等噪声和曲线。 | 三颗 O 及回读、主读准入、正式评估及独算通过。训练侧收货不提供评估收益。[C01] 第 39 行，[C23] 第 162–166 行 |
| DenseTNT WOMD | 118 放卡即按已批条件选生产顺序。同步备妥 118 导出、241 接收和下游读取的对应关系，按实际产物一次提交分项决定。 | 统一主账和校正收齐，再完成转运、读端绑定、切源及正式读数。若 241 长时间共卡，DenseTNT 有机会先出数，接收和读端仍可能限速。[C21] 第 6–13 行，[C37] 第 13–22 行 |
| MTR WOMD | 07 原流程继续，现在就给 08 准备 NVMe。07 两臂通过后直接接 08，无须再等 06。241 同步补齐训练侧预测与配对准备。 | 三颗配对验收、训练校正和正式读取各自闭合。06 与 07、08 的用途一起判，不能按结果择账。[C07][C08] 第 9–25 行，[C01] 第 19、47、51 行 |
| AutoBot 多对象留出 | 先落实 HP07 的内存、隔离和计次，平行修复后续 Q6 的登记顺序。 | HP07 只核数值摆放。真正的多对象收益须由另一次获准的正式追加评估给出。[C01] 第 53–55 行，[C39] 第 11–32 行 |

**本次不建议追加审批。** 不重签已批准的接续、盘位选择或已追认的训练表收货。科研（10）下一次汇报优先报真实收货、剩余的科学疑点和改变排程的事实。以下为独立判断，未签发或调整执行令。[C01] 第 61–65 行，[C07][C21][C27]

## 139 的 08 是否值得现在与 07 共卡

**建议先按原顺序接续。** 从科学上，查到的是每颗先 F 后 C 的要求，未查到两颗之间必须串行的科学条款。实际执行有两个约束。[C16] 第 263–267 行，[C08] 第 9–23 行。

1. 负责人批准的是“07 先行、08 达标接续”。08 入口会核 07 正常退出、两臂各自生产与回读、摘要、诊断以及共性问题。07 的父进程在 F 和 C 各自开始生产前还会检查 GPU 利用率为零、无计算进程。强行插入 08 可能使 07 转入 C 时失败。保持在跑程序和原证据不动。[C07] 第 2–3 行，[C09] 第 10–25、38、46–55、107–108 行，[C10] 第 74–79、92–108 行。
2. **显存有空间，净提速仍未知。** 139 的 07 正式配置 a0008，08 为 a0004，均取第 40 轮、同卡同构建、highest。07 在 20:56:58 发出，21:10 已有 571 窗，21:39 达 1,912/5,858 窗、1,084,729/3,150,786 动作（34.43%）。现场仍为 F，未见 08 运行目录。两段 1 秒间隔共 182 个 dmon 采样，SM 均值 51.72%，44 次达到 90% 以上。进程显存观测约 6.52–6.54 GiB。按 [NVIDIA 的利用率说明](https://docs.nvidia.com/deploy/nvidia-smi/index.html)，该比例不能直接换算成第二进程可用算力。[C08] 第 11、19 行，[C12] 第 5–14 行，[C13] 第 1–7 行，[C14][C15][C46][C47][C48]，[C04] 第 5–307、535–561 行，[C05] 第 7–18 行。

F 是每窗连续 128 动作加真实尾批，C 是单行。按 20:58 和 21:10 起算的两段 F 速度，F 计算约 22:58–23:01 完成，随后还有原回读。历史同机小样每动作 F 3.953、C 30.754 毫秒，C 占两臂纯前向约 88.6%。本次没量过 C 共卡，不能从 F 推断 C。小样中的轨迹差异也不等价于收益。[C08] 第 23 行，[C17] 第 8–20、31 行，[C05] 第 17–20 行。

### 何时重算并行价值

| 条件估算，均只到计算端 | 结果 |
|---|---|
| 139 从发出起沿用 30.83 ＋ 29.42 卡时 | 07 约 12/18 03:47，08 约 12/19 09:12。另计读写、回读、交接与验收。旧表仅取成本，授权以 CL1311 为准。[C18] 第 3–4 行，[C07][C05] 第 20 行 |
| 241 的 06 C，从重启首个新增窗之后至 21:27:04 | 26,825 动作 / 5,035.788 秒，5.327 动作/秒。累计 3,050 窗、1,694,507 动作，53.78%。按此约 12/20 01:23，晚于 139 约 16.2 小时。恢复旧速 23.98 则约 12/17 14:19。[C19] 第 1–7 行，[C20] 第 29 行起，[C05] 第 22–25 行 |
| 241 截至 21:39:07 | 两个进程仍在，最近一次窗口提交仍在 21:27。把这段未提交时间也计入只有 4.66 动作/秒，外推约 12/20 12:29。窗大小不一，不能凭这一段认定停跑或稳定降速。[C04] 第 308–345、463–500、562–599 行，[C05] 第 28 行 |

**重评条件（推算）**　按 21:39 剩余量，06 持续快于约 6.8 动作/秒就可能赶上 139 的顺序排程，或 07 的 C 真实速度明显低于历史值。届时用实际剩余量重算。只有 139 成为等待点且共卡能提高合计吞吐才值得改顺序。在相同工作量下，两颗若各保留单跑一半速度，合计刚好持平。还应计入 I/O、复核和已有进程跨阶段的风险。这个阈值只用于排程，不是科学判据。没有证据表明并行本身必然改变数值。[C05] 第 19–28 行，[C09][C10]

**08 现在能做的提速工作**　21:39 139 系统 NVMe 可用 47.51 GB，07 F 未写主要数组约 35.36 GB。预计剩约 12.16 GB，08 F 的 NVMe 准入需 64.92 GB，估算还需约 52.76 GB，另计实际开销。优先在原授权内核清并转移已不用的本组冷数据，核副本后释放空间，不碰 07 及活跃输入。若空间仍不足，原代码可将输出放同机 /home，输入和运行库仍在 NVMe，需计入速度差异。133 不拆入 139 的配对。[C04] 第 535–561 行，[C05] 第 21 行，[C10] 第 95–108 行，[C11] 第 6、26–45 行，[C01] 第 45 行。

## 正式出数还差什么

### Wayformer WOMD

P7 的 39 个封存记录逐项核过控制台摘要和退出事件，原记录取 #9472、#9479、#9480 [C51][C52][C53]。WF-T 的 100 根按序核得 48,379 场景、486,484 条记录、36,854 条纳入。科学 v0.6 的本机登记凭据显示 20:46:24 完成核验。训练私表 20:54:57 接收早于 20:59:17 核实原 shell 零退出，21:10:58 已按负责人追认补记，保留原 HOLD，六件仍在 142，未放行下游。无需补跑或重复接收。[C24] 第 7–11 行，[C25] 第 2–4 行，[C26] 第 2–20 行，[C27] 第 7–11 行，[C29][C30][C31] 第 8–15 行，[C32][C49][C05] 第 29–30 行。

WF-O 的 #9609 仅核元数据，预约及启动均为零。读取器已区分 recording_id 和 window_id，人工键通过，尚缺真实资格、九项排除对账、正控、独算与最终读取。241 要等 06 验收并实际释放。HP07 未就绪且不受影响时执行 O，三颗生产与回读分开。若两项均已就绪仍按 HP07 优先。假定 06 在 12/20 01:23 算完、HP07 立即接续，按 30.38 或 56.88 卡时，O 要到 12/21 07:46 或 12/22 10:16 才轮到，另计两者的 CPU、读写、验收和交接。O 自身 0.182 卡时仅前向约 11 分钟。若届时只差 O 即能开正式主读，再合并提出一次调序，当前先消掉其余缺口。[C28] 第 2–15 行，[C33] 第 34–35 行，[C34] 第 1–5 行，[C21] 第 1–5 行，[C22] 第 16–20 行，[C01] 第 39、61 行，[C05] 第 26 行。

### DenseTNT WOMD

118 原子集从 184 到 188/288 片（96、92、0），只有 06 总检已见成功。44 条绑定、B1/B2 两包 14/19 个成员与本机摘要吻合。按最近 4、8 片完成间隔，剩 100 片约 12/17 12:40–12:51 算完。原队列全部总检、退出、放卡后若无等待，加理想 14.39 小时约 12/18 03:03–03:14 到生产端，尚有新增读写、转运和正式验收。不能将此时间当作论文结果日。[C01] 第 21 行，[C04] 第 600–634 行，[C38][C05] 第 31–34 行。

按 21:39 盘量及每颗 1,442,593 / 1,856,661 行、每动作 5,845 字节，扣三套、整窗偏差、分配取整、临时区和 B2 预算，条件下界约 40.16 / 25.18 GB，第二盘足 20 GB。放卡时复测配额、峰值和 inode，仍成立就先做三颗 B1 再 B2。若 B2 启动会受影响，按原许可先 B2 或分批。先保留 CL1205。B3 导出与接收、B4 和训练表使用、B5 与切源各自结论分明，可同一轮组织，避免做完一项再开始准备下一项。[C36] 第 13–24 行，[C37] 第 13–22 行，[C21] 第 6–13 行，[C05] 第 34 行。

### AutoBot 多对象留出

HP07 的代码核验没有替代历史锚内容核验、隔离与计次实证。21:39 的 241 可用内存减 74,832,956,439 字节底数还有 41.49 GB，仍要扣十项预算和三颗 CPU 重叠量。三颗 CPU 先核 H 的布局、键与投影。O、U 各 9,446,433 行，重选最多再加 36,729 行。H→O 反映历史复现，O→U 才隔离摆放，H→U 为总变化。无标签只能约束点值偏移，不能给出实际收益、双带结论或替代正式追加评估。[C01] 第 53–55 行，[C39] 第 11–22 行，[C40] 第 50–91 行，[C05] 第 27 行。

**独立发现一处需要改正的接线说明。** HANDOFF 第 28 行称调用在读取器之前。其 C26 指向的旧父程序第 288–290 行先构造读取器，292 行才调用外置 accounting.start。构造时第 240 行已有本地日志 begin，但 242 行已读取 H5 算摘要，245 行才返回。q6_link 只在被调用时登记。单接这个适配器会使外置登记晚于首次内容读。正式入口目前仍关闭，未发现本次已发生越序访问。[C39] 第 28–32 行，[C41] 第 23–34 行，[C42] 第 288–293 行，[C43] 第 238–245 行。

复用 CL1294 已有的最小顺序修正，在首次内容读前通过 begin 完成唯一外置登记，去掉构造返回后的重复调用。用现有离线替身确认登记失败时没有内容读、成功仅登记一次。沿用桌面计次，不重建服务，不把此项塞进 HP07。正式 S_k−N6 与 S_k−S 仍分别回答相对不换对象及相对单次替换的增量。[C44] 第 11–24、38–44 行，[C45] 第 14–16 行，[C01] 第 55 行。

## 论文判读与旁线

正文保留两套基线。按 ADE 减少为正，B 是评估域校准对原生，W4 是 N6 对该校准，B＋W4 是 N6 对原生。W2 才是 S(F0) 在 N6 上的额外收益，W1＝W4＋W2。W3 单列训练校正，不能顶替 B。由此能分辨校准、方向修正、换对象三段平均贡献。按模型列明 WF/MTR 的 F0-36 和 K31 的 F0-29，跨模型差距不能单独归因于架构。事后上界仍不能单独说明决策时可以实现多少收益。集中性和同出手窗口对照仅随合法产物推进。[C23] 第 100–117 行，[C33] 第 69–120 行，[C35] 第 56–81 行，[C01] 第 7、41 行。

142、243、133 的 21:31 进程快照见 [C04] 第 380–435 行。142 整卡训练为 MTR nuPlan 07，与 139 的 WOMD 不同，nuPlan 08 不恢复。243 的 NDPNet 沿用原队列和 V 暂停，无噪声主账身份另判。133 三进程在卡。各队列细分进度沿用 r4 的有时点记录，不从显存反推。Wayformer nuPlan 的受限事项单列，不挡 WOMD。[C01] 第 22–25、59 行，[C50]

---

复核目录内的 [观测](observations.json) 按次保留命令、PC 起止时间、主机时钟、返回及计数。139 比 PC 慢约 217 秒，跨次速度统一用 PC。241 速度用同机提交时间。每个估计是条件情景，未拟合统计区间。容量用十进制 GB，显存用 GiB。脚本只读取本机原件与固定观测，运行方式见 [复算结果](results.txt) 第 1 行。初稿对 P7 行政汇总表的文件名引用被校验工具拒绝，本版改引三个原始控制台回执与 WF-O 交接计数。下列 C 号均为本报告内部编号，T5 对应 D:\Codex\2026-10-23\task-5。[C04][C05][C06]

```claims
C01 | sha | T5\cl1311_keyan10\SUMMARY_CL1311_r4.md | 924cf7f53e31d0f0b0279ba8228449e054c23c99082dd94ca38eef04dd384ab8
C02 | sha | T5\cl1311_keyan10\INDEX_CL1311.tsv | 8473bf3602f77378e8bf915c5be7973b49a1b4fb58891df09a926933bbc6760e
C03 | sha | T5\cl1311_keyan10\CL1311_20261216.zip | 81b152deb085395a4c4fb109c37acb4abd8ce36bf4cfc1ca7729d4753f808498
C04 | sha | T5\cl_mainline_review_1311_20261216\observations.json | 43961f8d69fbf6b2652708c75421c4a1b95be3d3a70d60597cf8d862aa262aec
C05 | sha | T5\cl_mainline_review_1311_20261216\results.txt | 34d46145602f2d6dda5a8b96de83b6905b2624e248fbfe6c283c976161ba07b2
C06 | sha | T5\cl_mainline_review_1311_20261216\recheck.py | 50e0fcfd6793ece7683415926fb5f3e8b6cdbcb58dea157fb380323d2653ddac
C07 | sha | T5\cl1311_keyan10\OWNER_139_CL1311.txt | 102b2e2d7b88b521983c347d86fdc05e9ffbadfca384f126f1b8b23b7448acae
C08 | sha | T5\cl1311_keyan10\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\control.py | 756da731da80f99d1e48e3ae1d21129e7f9fc70e8dffda58b23ba3901f747390
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\site139.py | 63511c25f031363ba6bb3619e8465b4b9a2688982680198697808e316c052afd
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\placement.py | fea32006bf0e96873a9c4aa3c9f712a0d0a30a1af69923a9f9048a3360bd6412
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\REPORT_CL1311_07_START.md | b302949a8c677627739f2155d737db4ac898c17bc5b7010af9e85955d8638eca
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\collect07a07.out | 4fea8291e166adf68b1b5cd99480f8b558a9ae7997b6c41a465a88fd931e794b
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\PACKAGE.sha256 | b0fd73f4b0f228be0cd7aca7fe7d439b5901aee80c73a33cb49a5af171cb7965
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\CHAIN.sha256 | 8462138db24ff7d5bbaf32e2015e0361e9489e5815115dc8a62aed5a737381a0
C16 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C17 | sha | T5\cl1266_mtr_womd_highest_139\REPORT_CL1266_READOUT_139.md | 76aae6f046a7db8a091414cd3942dbe8c7cec9c7779ffdd09429d1f81937d134
C18 | sha | T5\cl1307_keyan10\mtr\AFTER06.tsv | aba579e4785d636af4fd66bd4d9547916ef2fe80fa6c3846a0cd50a9e25e1af4
C19 | sha | T5\cl1311_keyan10\PROGRESS_9613.txt | 048e691b9ec6d402759436c85b4632133b46472430580ff60bade2bf5dca1248
C20 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9613_10.4.42.241\stdout.txt | abc3151cfcb009d06a2376fb3d807812847c5b5642124ece102d8bed15e29b0b
C21 | sha | T5\cl1307_keyan10\OWNER_NEXT_CL1307.txt | b24cf9247928eaad8b6341e24e3c1d9f8fec8171f1a439c47022777cbb0e65e5
C22 | sha | T5\cl1307_keyan10\REQUEST_NEXT_CL1307_r2.md | ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec
C23 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C24 | sha | T5\cl1311_keyan10\FREEZE_WF_CL1311.md | 1cb79c731bb68b36619530ca02a5e4e39025860b212bb6a5833ad3fa23a26fbb
C25 | sha | T5\cl1311_keyan10\work\reg2_verify.txt | 6697340f488e01a72ec2346d778340fffd627ac0197e1d1447e6e6544e10ff22
C26 | sha | T5\cl1311_wf_table_ops\SUPPLEMENTARY_DISPOSITION_CL1311.json | 0800808ebd5841ba3634ed513c716caaeb16a4dc171a62a38464c3be5e5e0635
C27 | sha | T5\cl1311_keyan10\WFTABLE_RECEIVED_CL1311.md | a5f8fe94c809ceac8b665f0002c72667b59f0c466eae5f79e4c0c0116f54d551
C28 | sha | T5\cl1311_wf_origin\WFO_POSTBOOT_9609.json | 40d2cc2b01c36a2a7fa0a42ecb3f1477cd1159eb98c9479622e145fe542fd5af
C29 | sha | T5\cl1307_wf_womd_origin\a01\public.json | 033e8066c8214ed5ff543d0afa2850bc6bfed2b8fde9ea69dde63b1ad3357914
C30 | sha | T5\cl1306_keyan10\wayformer\ROOTS.tsv | f954732f842c03020f597de55f0e030416f050ce681bb1d969aec5d1c5b06be9
C31 | sha | T5\cl1311_wf_origin\WF_O_HANDOFF_CL1311.json | 11ad960fa3e6cea76d2ab288bb6316165f54f377c0819af62613a6113030159f
C32 | sha | T5\cl1304_keyan10_execution\work\p7.refs | c070c90c0121fce959726b0ec586495872271b810a4fe06fdeb3a9e4172d35b7
C33 | sha | T5\cl1311_keyan10\reading\r2\same_pass.py | ca6a1f34fb8b3013810d8f97f00fc6869f155dfa15fc606d237bd7f9b920cf21
C34 | sha | T5\cl1311_keyan10\reading\r2\WIRING.txt | 219f8ae073f7405687ef353e164e87bf116fc6cf2f38eb6e5a88a2d8082824a5
C35 | sha | T5\cl1309_keyan10\k31\r2\paper1309.py | b5131c09da4522c27622458d7ff6a30297c2aaaca6f2e9625d1a5b725c65bcf2
C36 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1311_118\PLAN_CL1311_118.txt | 2bbd5c43e9d85c592c55efa10f32864ddd1b4e3706d397c3b81ad53ec2a05b6c
C37 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1311_118\CLOSE_CL1311_118.txt | 6e5be8539dcc4c3e558b5b88d5abe2bfb491c089e39f1c0734dbc86179678e9e
C38 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1311_118\RECEIPT_CL1311_118.md | f7ec0974665aea4a1f9ed6e03a6e913eed55517514faac1d194f6f6299014130
C39 | sha | T5\cl1311_hp_origin\HANDOFF.md | 110118ff5d8240bd4d4ebf4123476d40de121bad9a0547af61ea5d3440ab8ad8
C40 | sha | T5\cl1311_hp_origin\activation.py | 783b4eb8a408301df8aa459f009b8b76150a1fd41f5e9a60731bd3a2d421b036
C41 | sha | T5\cl1311_hp_origin\q6_link.py | 0ef747e649f0853e2b01473fa36e809f4308c10061ea49a25973e3f59dab141b
C42 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1260_main\ho_label.py | e93511be76e366ec5eb2fa378c98dab4aee6dfeebe1380ee1e1327fa4066747c
C43 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\code\v2\ho_reader.py | 1c86cd8ef89e1339a6270cdb56910468db3ab55a8bf2268c280e699bb912d85f
C44 | sha | T5\cl1294_autobot_service\ENTRY_CL1294.diff | 20a13c89ef34296e31950bb57841da7100e3cc418a5658f1358d245ef59bbd99
C45 | sha | T5\cl1294_autobot_service\REPORT_CL1294.md | 8601964c419258a8b4a3da8b204dd35ffe4f5df4f819e47e9bc15e226bb84f32
C46 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\collect07a06.out | aa93294f02f3fc8905a95e11a6e1d90d76b457518990183fd69e1d5bff0dafca
C47 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\collect07a06.status | 8f21271b596ca11f580dbfad029e8b6c8107af0241d5c3cf7db85cf479ac440b
C48 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1311_mtr139_r2\collect07a07.status | 6daa1934cffc14bfeb54f644a8d3bcb9c8f1240f27283ac972a4c8b8b47c9ee4
C49 | sha | T5\cl1311_wf_table_ops\POST_ACCEPT_SHELL_3235.json | 3766d8374dde15b0a2a5b6dacffbfd613f4d9a33f1db332281d0f2f9e44d73e5
C50 | sha | T5\cl1311_keyan10\work\obs142c.txt | 41c2a545eaecfda74c366e3c0061bb986f02680f07c1c6efa4143e5f5dea0625
C51 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9472_10.4.42.241\stdout.txt | bff5dd565bd711cca7617b8be0b858ebffbae3ce1c20d5ff2214422f659745e0
C52 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9479_10.4.42.241\stdout.txt | 4dd80bac825cd72540b937c03dc16fe54298ccb21392ce576b7ef0231ff092c2
C53 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9480_10.4.42.241\stdout.txt | 763864126ea90fac30a94939351df51b6f8de81f89bd6fa2c9e0915dd7e5dc5d
C54 | sha | T5\cl_mainline_review_1311_20261216\final_check.txt | b455c3fd9299f526d185665c43d074ec32fba40b2ba7304129b0051d7d681681
```
