# CL1295 | 142 GPU1 轮末暂停申请 P · 修订待审稿 [N01]
Tier 3 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 20:46 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 决定边界 [C01][C10][C11]
本页仅拟申请一次为主线 Wayformer 入口演练而让卡的登记外暂停。限辅助训练 MTR nuPlan 07、142 GPU1、a0001 首次尝试仍在，尚未出现任何 07 验证或测试结果，不以已产生的训练表现决定时点。必须在签字前核实验证和测试时序，只按就绪后的首个可提交轮末安排。写明本次决定在训练已开始之后作出，不能借用 C10 第 8–10 行、C11 第 13–17 行对未来正式前向的原签。需明示新用途、可否在正式第 13 项前单独办理、看守交接及登记外披露。演练 E 和恢复 R 分开审签，本页不含正式前向、留出第 13 项、真实访问、08 或后续自动恢复权限 [C01][C03][C10][C11][C15][C86][C93][N01]。

## 实测与最早窗口 [C15][C16]
- 台北时间 2026-12-15 20:28:19 的 C16 第 1–10 行，142 的 GPU0 为 A100 的 7g.40gb，空闲显存 40,443 MiB，所列计算进程中没有 GPU0 条目。GPU1 为同型号整卡，空闲 16,772 MiB，PID 2751054 使用 23,662 MiB。C15 第 1–10 行于 17:38:10 标记同一卡、同 PID、同进程显存为我方 07。后一次记录本身不含命令行和训练轮号，因此不能单凭两张快照确认父身份或当前轮次。该时点没有已证实可用的双卡窗口 [C15][C16]。
- 最早起点 T 是单独许可、实际父链、互斥和双卡窗口均核妥后，最近一次有效轮末停妥且发布和副本证据通过、卡已交接的时刻。现无实时批号，也不能预留他人的空闲卡，因此不能给出确定的钟点。若等自然结束，C14 第 33–39 行旧单跑情景约 12 月 20 日 12:27 或 12 月 21 日 11:47。它以旧进度和两种速度估算，未计后续竞争与等待，不能当本次实测终点或承诺 [C01][C14][C15][C16][C58][N01]。
- 轮末等待估算。C17 第 3–43、64–65 行与 C18 第 9–25 行对应 C19 第 4 行，每轮按 11,029 微批，若已确认最后完成的零基微批号 b，则剩余微批为 11,028−b。乘 C19 的 06 后续轮均速约每批 0.99947 秒或 07 首轮前段约每批 1.19487 秒，发布和交接暂以 06 平均轮间约 46 秒另计。完整一轮情景按 (11,029×每批秒数＋46)/60，约 184 或 220 分钟。46 秒涵盖历史轮间活动，不是本次停止时长实测。错过轮末请求采样点要另等一轮，完训时请求无效。C19 第 5–8 行显示额外读盘会显著拖慢训练，以上均非上限 [C14][C17][C18][C19][C58][C60][N01]。

## 不停训可完成的准备与临场条件 [C01][C03][C86][C93]
|顺序|责任与动作|当前证据和缺口|
|---|---|---|
|现在|入口维护方定副本逐行差异、演练清单、合成构造和独立前序，锁住 C21 的开发名单，不碰实际开发输入。补新头交接验收，分别复核用途|C89 第 18–42 行、C93 第 11–31 行。静态清单可先审，现场依赖未绑 [C01][C21][C89][C93]|
|现在|训练维护方审专用入口、独立参数布局、原始签署时序、核验项目、互斥与值守。独立审查方复核授权与不可变版本。执行端先备审核模板，不能预填动态轮号、父 SHA 或实收件|C86 第 13–37 行，等待实际构建、实签材料和动态证据 [C01][C10][C11][C12][C80][C81][C86]|
|三项分别核准之后|值守核双卡 UUID、布局、驱动、可用显存、其他进程占用情况、时间窗口、挂载与余量，确认代码和已批输入均备妥，GPU1 只有原 07，GPU0 覆盖 B 同时段。原训练预算 64 GiB 加保留 20 GiB 只约束恢复本地余量，演练另核|C16 第 3–10 行、C51 第 303–306 行、C53 第 40–58 行、C54 第 153–172 行。未获共同窗口不发请求，不清退他人 [C01][C16][C51][C53][C54][N01]|

## 许可 P 拟限的实际轮末交接 [C01][C54][C60]
1. 核 C51 第 206–209 行的请求地址，C52 第 2–49 行的现用配置、状态和锁，C53 第 34–38、69–75 行的 PID、boot_id、启动时钟、命令和实际父配置，当前活动 run、branch、root 及尝试均与申请相符。不存在其他已受理请求、claim、自动续接或已占用子号。身份不明或出现其他尝试，申请作废 [C01][C51][C52][C53][C54][N01]。
2. 先由值守按 C54 第 174–176、199–217、378–382、424–430 行办理看守 STOP，等 WATCH_DONE 明确 STOPPED_BY_FILE、看守退出且能独占同一把锁。保持旧件，不杀进程。明确本次交接会结束旧自动看守，直至恢复和首轮对账由专人值守。若看守已结束或现场状态不合，训练保持原状，报告无人自动接管窗口，不强行继续 [C52][C54][C80][C86][N01]。
3. 同锁下重核父身份与卡位，按 C60 第 20–24、111–123 行的五字段格式准备当前尝试、run_id、branch_id 和唯一 request_id，单次原子独占提交到原控制路径，不覆盖。训练仅在 C58 第 300–324 行完成检查点移名、摘要、副本、谱系与预算后采样。C60 第 137–161 行遇不合请求不生效，目标末轮照常结束。未被接受、不明或失联即记录并停止交卡，不重发，不另挑检查点 [C51][C54][C58][C60][N01]。
4. 核唯一受理事件、退出 12、真实末轮、controlled_stopped、原件及 NAS 副本、张量回执、完整父链和账务终态。只在原训练及所有子进程确实退出、设备归还和双卡窗口仍满足时，向演练值守交接。保留原 STOP、WATCH_DONE 和训练请求。后续以原锁和同一交接单转给 R，原看守不得重挂。若等待期间 GPU0 被占、归还不清或发生异常，停报，不擅自从中断点恢复或延长演练 [C53][C54][C58][C59][C60][C61][C80][C86][N01]。

## 交接排程推算 [C03][C28][C93]
以 T 为交卡结束后起算，GPU1 单独运行 A 至 T＋120 分钟，GPU1 和 GPU0 同时运行 B 预留 T＋120 至 T＋135 分钟。GPU1 总计 135 分钟，GPU0 总计 15 分钟，合计 150 卡分钟。A 若提前结束，只有在确认双卡同时空闲才可将 B 前移。交接、回核和恢复合计另预算 15 分钟，拟按初次交接 5 分钟及归还和恢复 10 分钟规划，因此从训练停妥至恢复目标约 150 分钟。该分配为排程假设，检查点归档、加载与首批核对未测，超时不跳过核验，不自动加跑，不强停。轮末等待另计，实际训练恢复以 R 的首次自然首批核验和首轮记录为凭 [C01][C03][C27][C28][C86][C93][N01]。

若使用 a0002，原限 a0001 到 a0002 的正式前向暂停条件不再适用。后续如需让卡，必须据实际在跑父根、完整祖先谱系、核验记录、当时控制路径、看守状态、已用额度和真实下一号另签。具体见 C86 第 35–37 行。若已完训则无须新暂停 [C01][C10][C11][C55][C64][C86][N01]。

## 现在需要负责人决定的事项 [C01][N01]
建议对暂停 P 仅作原理审查，保持原跑。待确认演练与恢复能分别落实、时序和实际父链可核，再分别决定 E、P、R。选择不暂停可避免新增训练轨迹差异和看守交接风险，但需等待自然窗口。选择暂停预计多占两卡合计 150 分钟，且即使恢复状态逐项相等也不能承诺后续权重与原连续轨迹完全相同。任何决定均不含第 13 项与正式留出 [C01][C10][C11][C12][C28][C86][C93][N01]。

```claims
C01 | sha | T5\cl1293_wf241_exit_archive\REQUEST_CL1293.txt | f368a3e921ab37c60d2272cc2eaefac01d184f4c9e613e917a4e5a8f827a7897
C03 | sha | T5\cl1288_wf142_pause_draft\DRAFT_CL1288_142_PAUSE.md | c2f1e29561efc25da1c0c27d658baa4252202d5145fa2d3be930118183ad325d
C10 | sha | T5\cl1217_mtr07_owner_screen\RECORD_CL1217_JOINT_SIGNATURE.md | 117599a909cbb7497ac464deeba0c7ebebfa7e328769a9207ec4d127a1ac5aa9
C11 | sha | T5\cl1217_mtr07_owner_screen\SIGN_CL1217_CL1207_ADDENDUM_r3.md | b1deae7090b1aeb629c1e43680e6740145cb676a81973a04d3c243165bdd2e97
C12 | sha | T5\cl1212_mtr07_exact_restore\GATE_CL1212_AND_SIGN_CL1207_MTR07_r5.md | f70c9e8473f499f272a2601899f779d262b61efff5a940cad484e736a1f24160
C14 | sha | T5\cl1250_mtr142_mig_io_readiness\GATE_CL1250_MIG_IO_AND_FINISH_r3.md | a93254c699595b9950c90fd1593f45343aa3c6a032b891c878dd196cd1940ac4
C15 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3039_10.2.15.142\stdout.txt | 89ff96f593719e20e687583c6c4547df394ca3e3a45b850977e19f18eb9a5b92
C16 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3040_10.2.15.142\stdout.txt | 9845fb4c46480c9800b574810d4a0b3b613dccf729695875567cae6195d9e428
C17 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3033_10.2.15.142\stdout.txt | eedea5f0c72e91503260d78a3ef5fbbfddf2f810ead6e8f1d4ea4164591ffdb9
C18 | sha | T5\cl1250_mtr142_mig_io_readiness\forecast.py | 9a95d6f4b65ed18406d9457418ce42c9c6671479e467a7d97c3628f60240ae8d
C19 | sha | T5\cl1250_mtr142_mig_io_readiness\FORECAST.txt | d58a45b55bd858b6af0ba53ab6bc3f6e931918ac1bf7f77d127b948282ce1bb0
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\subset41.json | d05d409a2a011e1f6e81ae22d40f0ffb8e6a72645afdc7553167fde5ec751026
C27 | sha | T5\cl1288_wf142_pause_draft\estimate88.py | 77c432a1bc27a84079593aee36522fd0b46b897524790da40c82336e2b8f38ad
C28 | sha | T5\cl1288_wf142_pause_draft\ESTIMATE_CL1288.txt | 85bcd08a09f1c2b854761bde3a900f7edb996bb944b474256076ce87417ca688
C51 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json | 395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4
C52 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\facts\FACTS_S07.json | 0f29a4490c9153d7fb439c91b89d22799bf4e31f4a012b461d8a7c9a441c53e4
C53 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\launchers\launch_07_a0001.py | 28de05b817d90ef00169612596f6d00f82f5966ad2e0c35b918892033aa0d84a
C54 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\auto_resume_142.py | 594409ad4d83473246a385f4b4fbb52227a39127bab90a124f99cac2f954736a
C55 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\derive_resume.py | decde9e5984f99ff6728e0d42b31c409dce6f625f8129dce162c4b959b08ab3e
C58 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\entry_checkpoint.py | 1ebb830f4264d4da9c97247c475bffdb4957f93559fc0135fe6cfbfdde9ca3b6
C59 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\train_entry.py | 1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0
C60 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\entry_stop.py | 6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9
C61 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\entry_ledger.py | 829c778746aaa1b54842d6d4d29cb3165316c2b8a4ba81778ccd553c57c52988
C64 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\lineage_check.py | 0143da89810f0b29b5606c746b82535e88f6ce921056fe651281869ba1f9c7b0
C80 | sha | T5\cl1295_wf142_control_resume\resume_once.py | b1ad6623e1570350cfa37ae3278d36d70813a85c936e548550a1e827f270c4e4
C81 | sha | T5\cl1295_wf142_control_resume\RESUME_CL1295.diff | d6d993ef5e810731b9388072b185ef626f42d4f6a5e7e5d62b440820c3a4b01b
C86 | sha | T5\cl1295_wf142_control_resume\DRAFT_CL1295_RESUME.md | 9d7b5a15c17c17dc517f95d71dde35e67e5413c8025c946b02565e6650c20970
C89 | sha | T5\cl1295_wf142_control_resume\REVIEW_CL1295_ENTRY_r2.md | d3ea03c3318835e552afbe3d07fc13020da63c81e833cd6ce041cac973f786a6
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C93 | sha | T5\cl1295_wf142_control_resume\DRAFT_CL1295_REHEARSAL.md | e3321b287d53c3947f5c5f30f30908b14d2ae0f146c67c598897dc7beccef69e
N01 | nocode | Unsigned scope, estimated time allocation, scientific recommendation and pending decisions
```
