# 补充 02（CL966）：A 段把关通过；P7 应失败情形改到日等权这一层；B 段读开发集真实标签表一次

Tier 3 - 本件授权一次开发集真值读取，读了就收不回；写错的代价是读取跑完拿不到日级表，或拿到的不是 θ 的分解；恢复途径是比较器在写表前拦下，再读要负责人另行授权。
Action: truth-read [C01]
写于 2026-12-05 16:59，会话「留出线7b」。收件方：交付了 `T5\cl966_heldout7b_d2_dev_dependence\exec\REPORT_CL966_SEGMENT_A.md` 的会话「D2诊断」[C02]。本件补充派发 CL966 [C03] 与补充 01 [C04]，其余各节不变。负责人 16:04 同意读开发集标签表、只为 D2 的方向 [C05]；读取前的设计页、走查与证据清单见 [C06][C07][C08]。负责人转发本件，即批准按本件读一次。[N01]

## 1 A 段把关

- 走通、六对动作身份、比较器拦截、重抽的两张替身表、B 段输入清单，我按报告第 2 节逐行与 `fetched_a` 下的原始输出对过，接受 [C02]。验收计划的摘要记在第一次运行之前 [C09]。[N01]
- 三次内联 python 与一次解码返工：记入本会话的把关记录，不影响结论，不要求返工。[N01]

## 2 P7 应失败情形：采纳你的建议

- 事实：开发集每个车日内各录制的评估窗口数相同 [C10]，所以“车日内录制按窗口数加权”与录制等权逐位相同，原变体在这份数据上不能失败；同样的结构也意味着这类错误改变不了 B 段的任何数。[N01]
- 决定：应失败情形上移一层，改为“车日按其窗口数加权”，检查的是日等权这一层。新增一个只读替身数据的自检文件，在 B 段之前对 A2 的替身日级表运行，必须判出差异；脚本 1 至 3 与启动脚本不动。原变体在报告中记为“本数据结构下不可判”，P7 的正向部分照旧有效。[N04]
- 被否的做法：只记“不可判”而不换变体。那样日等权这一层就没有一条能失败的检查。[N01]

## 3 B 段的步骤（按此次序，一次走完）

1. P7 新自检：照第 2 节在 A2 替身日级表上跑，记脚本摘要与输出；不过则停。[N02]
2. 启动前只读复核：按 `P10_B_INPUTS.tsv` [C11] 再核一遍不涉及真实表的各项，另核 241 上解锁文件的摘要等于本机副本 [C12]、`report_P7.json` 的摘要等于本机副本 [C13]。不符则停。[N02]
3. 开发集真值访问日志：在发起第 4 步命令之前追加一条，写明日期时刻、读者「D2诊断」、用途“D2（F1 规格 D-dev 部分）开发集标签表复算日级 θ”、表路径与表头摘要、解锁文件摘要、输出目录、批准依据（本件的路径与摘要）；条目的措辞须在运行成功、失败或被拒时都仍然属实（不写结果）。追加前后各记一次日志摘要与末条编号，不读其他条目的内容。[N02]
4. 启动一次：`nohup setsid bash code/run_d2.sh full /home/thsxw/cl131/cl966_d2/b_real /home/thsxw/cl131/cl183_seed1/table_real /home/thsxw/cl131/policy_real_cl231/unlock/REAL_LABEL_UNLOCK_v1.json /home/thsxw/cl131/policy_real_cl231/runs/own/report_P7.json`，nohup 输出写在新目录之外（A 段报告第 3 节）[C02][C14]。经 SSH 包装器 [C15]，只用 CPU。[N02]
5. 等到 `rc` 文件出现再读状态，中间不轮询。[N02]
   - `s1=0 s2=0`：取回全部输出（日级表、点值、各检查表、`run_record.json`、`s2/`），本机逐个核摘要。[N02]
   - `s1` 非零（2 或 4 表示未开表，3、5 或其他表示开表之后停下）：停下报告，不重跑、不换目录再起；是否再读由负责人另定。[N02]
   - `s1=0` 而 `s2` 非零：F1 一步不读标签，按工程问题修正后用 `run_d2.sh step2 <同一目录>` 续跑 [C16]，修改与重跑记入报告。[N02]

## 4 验收（B 段之后，在真实日级表上）

- P1：比较表 16 行全部在容差之内 [C17]，否则不会有日级表。[N02]
- P2 至 P5 照原派发 [C03]；P6、P7 照补充 01 [C04]，P7 的应失败情形用第 2 节的新变体。[N02]
- 运行记录中开表时的四个数组摘要等于 CL231 配置所记 [C18]。[N02]

## 5 科学约束（不可改）

1. 真实标签表只在第 4 步那一个进程里打开一次；不复制、不写出数组，不落盘逐窗口收益 [C08]。[N03]
2. 不碰留出集、confirmation、sealed，不打开开发集 H5。[N03]
3. 方案、次数、种子、SE、方差比、NA 规则与容差照原文，不因结果调整。[N03]
4. 第 3 节第 5 步之外不重读。[N03]

## 6 交付

报告放 `exec\`：第 3 节各步的时刻与输出、访问日志新增条目编号与前后摘要、P1 至 P7 的观察值与期望值、F1 结果（每个系统与三系统均值）、SSH 记录编号、用时。三系统均值这个范围是本会话加的，负责人尚未确认，照算照报 [C19]。报告带声明块并过提交检查。交付后停下，把路径与摘要给负责人，由他转给「留出线7b」。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同 CL900、CL949 与 CL966 派发
```access
READ   | pc  | T5\cl966_heldout7b_d2_dev_dependence\*
READ   | pc  | T5\plan_2026-10-31_first_training\F1_SPEC_v1.md
READ   | pc  | T5\plan_2026-10-31_first_training\f1_facts\*
READ   | pc  | T5\cl231_policy_stage_real_run\REPORT_CL231.md
READ   | pc  | T5\cl231_policy_stage_real_run\results\*
READ   | pc  | T5\cl231_policy_stage_real_run\REAL_LABEL_UNLOCK_v1.json
READ   | pc  | T5\cl224_policy_label_variants\v1_2\code\cl162\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl966_heldout7b_d2_dev_dependence\exec\*
READ   | 241 | /home/thsxw/cl131/policy_real_cl231/runs
READ   | 241 | /home/thsxw/cl131/policy_real_cl231/unlock
READ   | 241 | /home/thsxw/cl131/cl183_seed1/table_real
READ   | 241 | /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
READ   | 241 | /home/thsxw/cl131/policy_pipeline_v1_0/features
WRITE  | 241 | /home/thsxw/cl131/cl966_d2
FORBID | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```
```claims
C01 | exec | T5\cl966_heldout7b_d2_dev_dependence\exec\code\run_d2.sh | 00c87c3606cb3c78cc705a05d53b799f022e9ed2ca1787aad2478f32281d9fc8
C02 | sha | T5\cl966_heldout7b_d2_dev_dependence\exec\REPORT_CL966_SEGMENT_A.md | 752dd7fe661eb510b8cd5d36d10950ced606b468c4fd61b921afe8ab9e07bec6
C03 | sha | T5\cl966_heldout7b_d2_dev_dependence\DISPATCH_CL966_D2_DEV_DEPENDENCE.md | 5058c8f3048dd75e3a2c8f106f54a37fa9109e9ca39bcb34181d4d8895451202
C04 | sha | T5\cl966_heldout7b_d2_dev_dependence\SUPPLEMENT_01_CL966_STEP2_SEGMENT_A.md | 040c223be3ca14f5f3be4be05e07e9f5ffdd21249577f0e66de7a8c7d041ed9b
C05 | ruling | T5\cl966_heldout7b_d2_dev_dependence\OWNER_MESSAGE_2026-12-05_1604.txt | 3 | contains "同意。"
C06 | sha | T5\cl966_heldout7b_d2_dev_dependence\DESIGN_D2_DEV_DEPENDENCE_20261205.md | c019de96093cca69d03d1139027946a417ac9439b3cb5bb0a2094db9e84366b5
C07 | sha | T5\cl966_heldout7b_d2_dev_dependence\WALK_CL966_D2_SEGMENT_B_20261205.md | 7a198f23b39f15f30c706002cd3ffce18376664086d4abd34f38fa33ae8b1048
C08 | sha | T5\cl966_heldout7b_d2_dev_dependence\EVIDENCE_CL966_D2_SEGMENT_B_20261205.md | ab2a171c25ee3fbe46f1ed2b44e9ccf392ce6221381e82f1c37c9512a60d1767
C09 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\records\acceptance_plan_digest.txt | 1 | contains "8bedcfcf2d42ca625d475469a2df6e94b5d563dbf62a4779d26255170b7f7c61"
C10 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\REPORT_CL966_SEGMENT_A.md | 11 | contains "145 个各有 20 个评估窗口"
C11 | sha | T5\cl966_heldout7b_d2_dev_dependence\exec\P10_B_INPUTS.tsv | 2169eea501d18dd0359954eaca17d2641ae23b4a07b293b2b3d7cdecd6eb723e
C12 | sha | T5\cl231_policy_stage_real_run\REAL_LABEL_UNLOCK_v1.json | ca2992dbcd681d4cf53576b54c542bdf33e08bfea0835597b97250a9d8f29342
C13 | sha | T5\cl231_policy_stage_real_run\results\runs\own\report_P7.json | e6ab9d689eeaa9ac9c6090aafe93f607a910ec9cef93114b6423c978b37385e3
C14 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\run_d2.sh | 32 | contains "refused: $OUT exists"
C15 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C16 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\run_d2.sh | 46 | contains "refused: no completed step 1 in $OUT"
C17 | line | T5\cl966_heldout7b_d2_dev_dependence\DISPATCH_CL966_D2_DEV_DEPENDENCE.md | 26 | contains "相差不超过 1e-9 mm 才继续"
C18 | sha | T5\cl231_policy_stage_real_run\results\runs\own\CONFIG.json | b21ff536a89af4bba91791c07f3b20e5d19026baa4cac3ade1923e4b9bd34592
C19 | line | T5\cl966_heldout7b_d2_dev_dependence\DISPATCH_CL966_D2_DEV_DEPENDENCE.md | 25 | contains "原文没有写三系统均值，这是本会话加的"
N01 | nocode | 本会话的把关结论、决定、批准方式与交付要求；不是对代码行为的断言
N02 | nocode | B 段步骤，对执行方的要求
N03 | nocode | 科学约束：对执行方的要求
N04 | nocode | 验收性质的应失败情形，由执行方新增的自检文件落实
```
