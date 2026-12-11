# 补充 01（CL966）：D2 第 2 步 A 段——写日级复算与 F1 诊断脚本，在替身标签上按真实次序走通，不读真值

Tier 1 - 本段只在替身标签与已存无标签文件上运行，可重做；写错的代价是 B 段那一次开发集标签表读取跑在没走通的代码上。本件不放行任何真值读取。
Action: run
写于 2026-12-05 16:09，会话「留出线7b」。收件方：交付了 `T5\cl966_heldout7b_d2_dev_dependence\exec\REPORT_CL966_STEP1_STOP.md` 的会话「D2诊断」[C01]。本件补充派发 CL966 [C02]，派发其余各节不变；你的第 1 步停止报告已把关 [C03]。[N01]

## 0 现在定了什么

负责人 16:04 对读取开发集标签表、只为 D2 的方向回复“同意。” [C04]。读取前的设计页见 [C05]。第 2 步分两段：[N01]

- A 段（本件）：写复算脚本与诊断脚本，在 241 的临时目录里用替身标签表按 B 段的真实次序跑通，并跑通 B 段要用的比较器。不打开真实标签表、不用任何解锁文件。[N01]
- B 段（另发补充 02）：我按你交付的脚本写 WALK 与 EVIDENCE，负责人批准后，你用同一启动方式只把标签表路径与解锁文件换成真的，读一次。B 段不在本件授权之内。[N01]

## 1 A 段要做的

1. 日级复算脚本：对每个系统 s20261006/07/08，用 CL231 已存的五折外推动作（`results\runs\own\actions\` 下 P_del、G_direct 各 3 个 CSV）、开发集特征与标签表，经冻结 cl162 代码的同一聚合得到四条逐车日序列：θ1 取 P_del 的 U，θ2 取 P_del 的 theta2 项，θ3、θ4 取 G_direct 的 F_excess 与 F [C06][C07][C08]。序列直接取报告代码 `mean_q` 产出的 `_days`，在写出 JSON 丢掉它之前截下 [C09][C10]；不改任何冻结文件，不另写一套聚合。输出每个系统的日级表（车日 × 四列）与每列的点值、有效日数。[N02]
2. F1 诊断脚本：照派发第 2 节与 F1 规格第 3 至 6 节，在日级表上做 2A、2B、日级参照三种重抽与 2E [C02][C11]。车辆与日期的簇映射取自 F1 事实文件 `f1_facts\` 或特征目录的无标签索引，不取任何结果文件 [C12]。[N02]
3. B 段的比较器：读 `report_P7.json` 中三个系统的 θ1–θ4 点值，与日级复算的点值逐个比较，按派发第 2 节的容差判定 [C13]；不一致就以非零返回码结束并且不写日级表。[N02]
4. 走通：在 241 的 `/home/thsxw/cl131/cl966_d2/rehearsal_a/` 下造一张带合成标记的替身标签表，形状与 CL231 记录的 D、Gdel 等数组相同 [C14]，按 B 段将用的同一启动脚本、同一进程安排依次跑 1、3、2。脱离终端，留开始、结束与返回码文件，断线能续跑。[N02]

## 2 验收性质（加在你的验收计划里，摘要在第一次运行前记下）

- P6 动作身份：从 CSV 重建的动作集，其摘要等于 CL231 运行时记下的五折外推动作摘要（selection 文件的 `oof_actions_sha256`）[C15]。应失败的情形：载入别的系统的 G_direct 文件。[C21]
- P7 日级序列与点值一致：替身标签下，每列日级序列按日等权的均值等于同一调用的点值；另用你单独写的一段聚合（窗口先在录制内平均、录制在车日内等权）复算四个点值，与冻结代码相差不超过派发第 2 节的容差 [C13]。应失败的情形：车日内录制按窗口数加权。[C22]
- P8 比较器会拦：替身标签下比较器对 `report_P7.json` 必须判不一致、返回非零、不写日级表。应失败的情形：比较器在替身标签下判通过。[C23]
- P9 重抽实现：两张替身日级表，一张各日独立同分布，一张植入车辆共享效应；前者的 DE 落在你从 10,000 次重抽的蒙特卡洛误差推出的 1 附近区间，后者的 DE_veh 超出该区间。应失败的情形：车辆方案实际按车日抽。[C24]
- P10 B 段输入清单：列出 B 段将读的每个文件及其期望摘要的来源（标签表各数组的摘要取 CL231 配置中的记录 [C14]，特征与代码取 CL231 报告第 2 节的绑定表 [C16]），A 段先核对其中不涉及真实标签表的部分。应失败的情形：清单漏掉解锁文件或表头。[C25]

派发原有的 P1 至 P5 照旧，在 B 段之后的真实日级表上验收 [C02]。[N01]

## 3 科学约束（不可改）

1. 不打开 `/home/thsxw/cl131/cl183_seed1/table_real` 与 `policy_real_cl231/unlock`，不用任何真实解锁文件，不设真实解锁的环境变量。P10 中涉及真实标签表的项只列不核。[N03]
2. 不碰留出集、confirmation 或 sealed 的任何东西；不打开开发集 H5。[N03]
3. 不前向、不训练、不重拟合；不改任何已有文件。[N03]
4. 方案、次数、种子、SE、方差比与 NA 规则照 F1 原文与派发第 2 节，不因走通结果调整。[N03]

## 4 交付与停止

交付放 `T5\cl966_heldout7b_d2_dev_dependence\exec\`：三个脚本与启动脚本的摘要、验收计划及其摘要、P6 至 P10 的观察值与期望值、241 上走通的原始记录、SSH 记录编号、用时，以及一段“B 段与 A 段的不同”：逐项列出 B 段相对 A 段要换的参数；我的设想是标签表路径与解锁文件两项，若还有别的，逐项写明理由。报告带声明块并过提交检查。交付后停下，等补充 02。工程问题在第 3 节约束内自行解决并记入报告；看不懂的地方停下问。SSH 经包装器 [C17]，只连 241，只用 CPU，`nice -n 19`，线程不超过 4。[N01]

SUPERSEDED-OK ssh_log.py 同目录较新的 ssh_log_cl447_s15.py 是 CL447 专用的变体，不是取代关系，理由同 CL900、CL949 与 CL966 派发
```access
READ   | pc  | T5\cl966_heldout7b_d2_dev_dependence\DISPATCH_CL966_D2_DEV_DEPENDENCE.md
READ   | pc  | T5\cl966_heldout7b_d2_dev_dependence\GATE_CL966_STEP1_STOP.md
READ   | pc  | T5\cl966_heldout7b_d2_dev_dependence\DESIGN_D2_DEV_DEPENDENCE_20261205.md
READ   | pc  | T5\cl966_heldout7b_d2_dev_dependence\OWNER_MESSAGE_2026-12-05_1604.txt
READ   | pc  | T5\plan_2026-10-31_first_training\F1_SPEC_v1.md
READ   | pc  | T5\plan_2026-10-31_first_training\RULINGS_2026-11-02_1440_D1_D2.md
READ   | pc  | T5\plan_2026-10-31_first_training\f1_facts\*
READ   | pc  | T5\cl231_policy_stage_real_run\REPORT_CL231.md
READ   | pc  | T5\cl231_policy_stage_real_run\results\*
READ   | pc  | T5\cl162_policy_pipeline_code\code\*
READ   | pc  | T5\cl224_policy_label_variants\v1_2\code\cl162\*
READ   | pc  | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | pc  | T5\cl966_heldout7b_d2_dev_dependence\exec\*
READ   | 241 | /home/thsxw/cl131/policy_real_cl231/runs
READ   | 241 | /home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code
READ   | 241 | /home/thsxw/cl131/policy_pipeline_v1_0/features
WRITE  | 241 | /home/thsxw/cl131/cl966_d2
FORBID | 241 | /home/thsxw/cl131/policy_real_cl231/unlock
FORBID | 241 | /home/thsxw/cl131/cl183_seed1/table_real
FORBID | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1/0.h5
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```
```claims
C01 | sha | T5\cl966_heldout7b_d2_dev_dependence\exec\REPORT_CL966_STEP1_STOP.md | 45db23741a59718d7c0b02dc86d2194d8f55cb45feea57d14b7b00a9563bfa2f
C02 | sha | T5\cl966_heldout7b_d2_dev_dependence\DISPATCH_CL966_D2_DEV_DEPENDENCE.md | 5058c8f3048dd75e3a2c8f106f54a37fa9109e9ca39bcb34181d4d8895451202
C03 | sha | T5\cl966_heldout7b_d2_dev_dependence\GATE_CL966_STEP1_STOP.md | 2239c913f0bd69acfceebd83f2a555ee4683dc55f81b42c189848b1e50b477f2
C04 | ruling | T5\cl966_heldout7b_d2_dev_dependence\OWNER_MESSAGE_2026-12-05_1604.txt | 3 | contains "同意。"
C05 | sha | T5\cl966_heldout7b_d2_dev_dependence\DESIGN_D2_DEV_DEPENDENCE_20261205.md | c019de96093cca69d03d1139027946a417ac9439b3cb5bb0a2094db9e84366b5
C06 | line | T5\cl162_policy_pipeline_code\code\cl162\report.py | 114 | contains "R['4_theta1'] = R['1_U']"
C07 | line | T5\cl162_policy_pipeline_code\code\cl162\report.py | 115 | contains "R['4_theta2'] = self.mean_q(comp['theta2_term'])"
C08 | output | T5\cl966_heldout7b_d2_dev_dependence\exec\records\s02_code_confirm_241.out | regex 'theta3': m_gd\.get\('4_F_excess'\), 'theta4': m_gd\.get\('4_F'\) | exactly 1
C09 | line | T5\cl162_policy_pipeline_code\code\cl162\report.py | 84 | contains "'_days': a['day_values']}"
C10 | line | T5\cl162_policy_pipeline_code\code\cl162\report.py | 414 | contains "if not str(k).startswith('_')"
C11 | sha | T5\plan_2026-10-31_first_training\F1_SPEC_v1.md | ece4f5c3ad3d80915e44f498bada5e1872fc3b500ce5ebddb3e7ffaef61fd9e0
C12 | sha | T5\plan_2026-10-31_first_training\f1_facts\f1_cluster_structure.json | b7ad2b86f7f416c0468a6cf33f9bb18ebcaf4e821135217e8391bd2e96ff53e6
C13 | line | T5\cl966_heldout7b_d2_dev_dependence\DISPATCH_CL966_D2_DEV_DEPENDENCE.md | 26 | contains "相差不超过 1e-9 mm 才继续"
C14 | sha | T5\cl231_policy_stage_real_run\results\runs\own\CONFIG.json | b21ff536a89af4bba91791c07f3b20e5d19026baa4cac3ade1923e4b9bd34592
C15 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 168 | contains "'oof_actions_sha256': r['oof'].digest()"
C16 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 24 | contains "851b774a…0149"
C17 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C21 | plan | CL966.P6
C22 | plan | CL966.P7
C23 | plan | CL966.P8
C24 | plan | CL966.P9
C25 | plan | CL966.P10
N01 | nocode | 本会话的安排、范围与交付要求；不是对代码行为的断言
N02 | nocode | 对执行方要写的脚本的要求，实现由执行方定
N03 | nocode | 科学约束：对执行方脚本的要求
```
