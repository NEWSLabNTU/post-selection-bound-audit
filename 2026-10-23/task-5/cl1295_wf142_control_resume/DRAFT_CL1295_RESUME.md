# CL1295 | 142 专用恢复入口走查及独立恢复许可草案 [N01]
Tier 3 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 20:39 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 结论与适用范围 [C01][C10][C11]
仅审查草稿。现有自动看守不能接管这次排程暂停。它按有证据的中断分类，拒绝遗留暂停请求，生成的启动副本也会继续查父请求。两处都不应靠删除父请求解决。新入口只针对 142 GPU1、MTR nuPlan 07 的首次尝试 a0001 至 a0002 单次续接，禁止沿用旧签字或作为其他异常的恢复入口 [C01][C10][C11][C53][C54][C55][C57]。

原签仅限正式留出前向，且受 7b 第 13 项和“训练结果之前决定”约束，见 C10 第 8–10 行、C11 第 13–17 行。本次时序已经改变，C15 第 7–10 行已有在跑记录。新许可须明确是为演练新增的登记外决定，允许演练先于第 13 项单独办理，只在未获知任何 07 验证或测试结果且不据损失选择轮次的情况下审理。不能把决定日期回填至训练前 [C01][C10][C11][C15][N01]。

## 草稿与证据来源 [C51][C52][C80][C81]
- C80 第 1–16、105–169 行是专用协调入口源码，C81 是针对 C55、C57、C58、C59 的逐行差异。使用原 C54 第 77–88 行渲染器和 C66 原精确核对器。原件未改动，未执行脚本、测试或训练。草稿的授权锚留空，命令行直接退出。它没有部署能力，须审完实际文件再单独放行 [C01][C52][C54][C55][C57][C58][C59][C66][C80][C81]。
- C51 第 206–209、231–249、258–259、303–306、315–316、339–340、355–366、408–409、657–675 行给出父请求、入口、计算、预算、设备、顺序及副本设置。C52 第 2–49 行给出配置、解释器、NAS、控制目录、设备与普通恢复脚本的原摘要。C13 第 10–17 行区分首启与普通续跑，C65 第 7–22、31–46 行旧草稿仅替换事由和登记校验。本版另接精确比对并保留父请求，不能直接运行旧差异 [C13][C51][C52][C53][C65][C80][C81]。
- 环境限定为 142 GPU1 整卡，按 C52 第 30、44 行与 C53 第 19–21、40–55 行核 UUID、总线、型号、MIG 关闭、占用及解释器，逐件核实际构建、Torch 与加载库及导入来源。保持 C57 第 14–22 行原 32-true、medium、批 64、梯度累积 4、顺序取样、保尾、40 轮目标和原优化器。任何未证实的版本和库不可由 Wayformer 环境反推 [C51][C52][C53][C56][C57][C59][N01]。

## 真实父链与唯一入口 [C54][C60][C80]
1. 值守先确认看守已按其 STOP 文件正常让权，WATCH_DONE 的 outcome 为 STOPPED_BY_FILE，实际退出且无竞争者、无旧 claim。保留此文件和训练的 controlled_stop.json，两件作用不同。用原 state/lock 的非阻塞独占锁交接，原看守第 358–359 行在已有终态时不能重新接管。新入口第 105–165 行在同一锁下排他登记 claim 和子目录，附着等待真实训练返回。若与旧看守争用、父子身份变化或旧任务仍在，拒绝。不得强行终止旧进程 [C53][C54][C60][C80]。
2. C58 第 300–324 行依次移名、回核、副本、发布与检查后才读暂停请求。要求真实父进程退出 12、run_end 的 controlled_stopped、实际父标识、唯一 request 与 accepted 请求相符、有效轮小于 40、末条完整发布和端点一致。C59 第 758–791、855 行及 C61 第 119–125 行另核父账已结算，结算本身不能代替父件完整性。C80 第 41–103 行还调用 C54 第 267–285 行重核同一轮的两个原始文件、唯一副本事件及对应张量回执。核对不全、父账仍活动、NAS 不可核或实际已完训都不创建子尝试 [C54][C58][C59][C60][C61][C80]。
3. 先独立审定许可原文、双卡归还、两项演练终态、确切父子资格、父账、独立的参数组有序名称表、实际构建和完整暂停证据。封装 order 时只包含子程序清单、父配置、旧号 1、新号 2、登记外事由、实际父端点、独立布局、父请求与副本等。单独的外层 release 绑定 order、所有证据和签字，最后审定的外层协调器再绑定 release。order 不回指外层脚本，避免把含自身预期值的运行库放进其自证清单。环境字段仅传递已核摘要，不能代替签名。C80 第 85–102 行只核所列材料字节，不能认定人签或实质验收，本轮尚无这些实件 [C01][C52][C65][C80][C81][N01]。
4. C55 第 49–90、92–141 行与 C81 第 1–66 行要求原登记只追加一个尝试，写新的启动配置、父根和核验根。必须保留每一父根及其全量谱系摘要、已有验证记录摘要和来源，核对 C64 第 97–126、196–269、316–351 行的分支结构与连续前缀。子应用另给输出根与暂停路径，不复用父预约。C58 第 35–39、153–184 行的科学绑定和检查点身份、C59 第 665–687 行的真实父链校验均须通过。未单独裁定登记外例外前，C57 第 99–104 行仍按原登记拒绝，不能套用基础设施中断 [C55][C57][C58][C59][C61][C64][C81]。
5. 审定版要实核原同一版 C54、C53 与修改清单。C80 第 134–162 行在新渲染副本逐字定位父请求保护，改成核父请求原摘要并要求子控制路径不存在。C53 第 53–74 行的卡、空间、配置校验与实际子进程返回仍保留。C56 第 73–124 行核解释器、环境、路径和逐文件摘要，C60 第 47–60 行核子控制位置。C55 第 129–139 行还核源绑定、完整性和预算。不得把提交程序或 SSH 的退出码当成训练成功 [C52][C53][C54][C55][C56][C60][C80][C81]。

## 恢复第一个自然批之前 [C11][C12][C66][C81]
|时点|核对及拒绝条件|位置|
|---|---|---|
|读独立父件|用独立布局对照权重、缓冲、AdamW 组与按参数名的槽和计数、学习率、LambdaLR 完整状态、轮步、无活动 AMP 缩放器及所有随机源。完整布局必须从绑定模型另行建立。缺槽、缓冲结构不符或无法独立建立即停|C66 第 63–126 行、C67 第 66–80 行、C81 第 109–135 行 [C12][C66][C67][C81]|
|迭代器之前，随机源恢复立即核|加载器生成器在设置后立即比较。其余 Python、NumPy、Torch CPU 及唯一可见 CUDA 恢复后首次使用前逐项核对，不额外抽样|C58 第 257–282 行、C66 第 128–141 行、C81 第 69–84 行 [C12][C58][C66][C81]|
|自然首批，首次训练前向之前|比实际模型与优化器对象、调度器、精度、已完成轮和步。查下一轮、批号 0、顺序取样、不丢尾、独立冻结次序的 320 个计划身份及实到前 64 个编号 0 至 63。实际字段缺失或不等均停|C59 第 390–394 行、C63 第 41–59 行、C66 第 143–178 行、C81 第 87–135 行 [C12][C59][C63][C66][C81]|
|首轮内记录|后四批 256 项只用原暴露记录事后核对，不额外预取。以暂停前末五、恢复后首五微批损失，尺度为前五绝对值中位数。尺度 ≤ 1e−8 或缺项、非有限则不判读。首尾差绝对值除尺度大于 1 或两中位差绝对值除尺度大于一半才提示。保留有符号比值，仅事后描述，不决定停续|C11 第 21–23 行、C12 第 20–24 行 [C11][C12][C59]|

C12 第 34–36 行的合成证据没有验证真实 GPU、正式模型的槽和缓冲、实际加载器包装、首批回调时序或跨轮连续轨迹。当前还缺独立参数布局、落地受信启动身份和实际导入清单、父件及现场返回证据。本次未执行任何恢复，不承诺以后训练逐位等价。若真实接口、名称、精度表示或首批形态不符，停止，不能跳过精确比对 [C12][C66][C67][C80][C81][N01]。

## 异常和下一次暂停 [C01][C10][C11][C80]
- 已有 claim、双卡交接不完整、进程或记录失联、首批前无法核对、未收到相同退出状态，一律保全现场，停止自动接续。已启动而状态不明时不得再起。首次通过后按原训练异常规则辨因，不将本草稿充作自动重试工具。旧看守已结束，需由执行方值守，后续异常恢复须有相应单独权限并按实际子身份处理 [C01][C54][C59][C80][N01]。
- 若 a0002 已使用，原签指定父子对随即不可用。正式留出前向仍要另办第 13 项。若仍在 a0002，重新提交 a0002 到 a0003 的专案；若另有获准接续则从当时真实活动根开始。新单应列出 a0001 及之后每个祖先的配置、完整谱系和核验摘要、最新登记链、现控制路径、真实尝试和已用额度、当时看守与锁、最新独占子号，另核检查点及恢复。不得回选 a0001 或复用本版。若已完训，无需暂停 [C01][C10][C11][C52][C55][C64][C80][N01]。

SUPERSEDED-OK C52 第 2–49 行指定对应版本的 auto_resume_142.py、derive_resume.py、entry_launcher.py、mtr_runtime.py、entry_checkpoint.py、train_entry.py、entry_stop.py、entry_ledger.py、mtr_ordered_data.py、lineage_check.py 与 launch_07_a0001.py，本件按这组原件出差异，exception.diff 只作旧草稿对照 [C52][C53][C54][C55][C56][C57][C58][C59][C60][C61][C63][C64][C65]。

## 现在需要负责人决定的事项 [C01][N01]
恢复许可 R 单列。建议先审这份走查，在独立布局、确切构建、签署链与轮末交接均可核后，才允许一次从唯一已提交父件恢复。拒绝或延后则不启动本次暂停，原训练继续，不损失演练占卡时间。许可 R 不授予暂停或演练权限，拟议暂停用时见 C03 第 23–26 行。当前未送执行签字 [C01][C03][C10][C11][C12][N01]。

```claims
C01 | sha | T5\cl1293_wf241_exit_archive\REQUEST_CL1293.txt | f368a3e921ab37c60d2272cc2eaefac01d184f4c9e613e917a4e5a8f827a7897
C03 | sha | T5\cl1288_wf142_pause_draft\DRAFT_CL1288_142_PAUSE.md | c2f1e29561efc25da1c0c27d658baa4252202d5145fa2d3be930118183ad325d
C10 | sha | T5\cl1217_mtr07_owner_screen\RECORD_CL1217_JOINT_SIGNATURE.md | 117599a909cbb7497ac464deeba0c7ebebfa7e328769a9207ec4d127a1ac5aa9
C11 | sha | T5\cl1217_mtr07_owner_screen\SIGN_CL1217_CL1207_ADDENDUM_r3.md | b1deae7090b1aeb629c1e43680e6740145cb676a81973a04d3c243165bdd2e97
C12 | sha | T5\cl1212_mtr07_exact_restore\GATE_CL1212_AND_SIGN_CL1207_MTR07_r5.md | f70c9e8473f499f272a2601899f779d262b61efff5a940cad484e736a1f24160
C13 | sha | T5\cl1223_mtr07_entry_and_delivery\REVIEW_CL1223_MTR07_ENTRY_r2.md | dc9c23c6a0b68feccdd56986e6e9b0c076e5afa9bad707f26b5b80c15ab4f88d
C15 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3039_10.2.15.142\stdout.txt | 89ff96f593719e20e687583c6c4547df394ca3e3a45b850977e19f18eb9a5b92
C51 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json | 395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4
C52 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\facts\FACTS_S07.json | 0f29a4490c9153d7fb439c91b89d22799bf4e31f4a012b461d8a7c9a441c53e4
C53 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\launchers\launch_07_a0001.py | 28de05b817d90ef00169612596f6d00f82f5966ad2e0c35b918892033aa0d84a
C54 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\auto_resume_142.py | 594409ad4d83473246a385f4b4fbb52227a39127bab90a124f99cac2f954736a
C55 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\derive_resume.py | decde9e5984f99ff6728e0d42b31c409dce6f625f8129dce162c4b959b08ab3e
C56 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\entry_launcher.py | f397678f654e4e553a3c2ada444dc054820b6b7fc4d28078b3c45e51fb57f746
C57 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\mtr_runtime.py | 79049d728e6cbf13a0a49c5eb5dff508016b128c1a35cf2863b4416f2d09514a
C58 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\entry_checkpoint.py | 1ebb830f4264d4da9c97247c475bffdb4957f93559fc0135fe6cfbfdde9ca3b6
C59 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\train_entry.py | 1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0
C60 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\entry_stop.py | 6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9
C61 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\entry_ledger.py | 829c778746aaa1b54842d6d4d29cb3165316c2b8a4ba81778ccd553c57c52988
C63 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\mtr_ordered_data.py | 1030aa74f788115ad897733349e283f27bb0b393592597b3b0d9c1fa1d0c0396
C64 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\lineage_check.py | 0143da89810f0b29b5606c746b82535e88f6ce921056fe651281869ba1f9c7b0
C65 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\exception.diff | eec839ae34421898d501fc469a6d12f67419c06f11c792d917ceb82e17d52654
C66 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1207_s07_one_pause_offline\cl1212_exact\exact.py | 88d94da377ca314d7682729debbd0a984a11239e4cc2729dd9cc301ab21d2a92
C67 | sha | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR.py | 260a16e5fd8a9cb6c759d6b1232f7993ff77f966837cf58179bdb68c9ed98b2c
C80 | sha | T5\cl1295_wf142_control_resume\resume_once.py | b1ad6623e1570350cfa37ae3278d36d70813a85c936e548550a1e827f270c4e4
C81 | sha | T5\cl1295_wf142_control_resume\RESUME_CL1295.diff | d6d993ef5e810731b9388072b185ef626f42d4f6a5e7e5d62b440820c3a4b01b
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Unsigned scope, estimated time allocation, scientific recommendation and pending decisions
```
