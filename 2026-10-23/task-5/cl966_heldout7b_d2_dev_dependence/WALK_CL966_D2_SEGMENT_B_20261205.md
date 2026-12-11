# WALK_CL966_D2_SEGMENT_B_20261205：D2 B 段（开发集真实标签表读一次）的真实运行逐步走查

Tier 3 - 写错的代价是一次开发集真值读取跑完却拿不到日级表，或日级表不是 θ 的分解；恢复途径是比较器在写表前拦下，再读要负责人另行授权。
Action: none
写于 2026-12-05 16:56，会话「留出线7b」。走查对象是 A 段交付的启动脚本与脚本 1 至 3 [C01][C02][C03][C04][C05]，按 B 段的真实调用：`nohup setsid bash code/run_d2.sh full <新目录> <真实表> <解锁文件> <CL231 report_P7.json>`（A 段报告第 3 节）[C06]。我逐行读了 `run_d2.sh` 全文、`d2_dayseries.py` 全文、`d2_compare.py` 全文、`d2_lib.py` 前 60 行（`load_frozen` 与常量），以及冻结 `labels.py` 的 `open_label_table` [C07]。`d2_f1.py` 没有逐行读，它只读日级表，A2 已走通，失败可单独续跑。[N01]

| 步 | 进程与代码 | 输入 | 留给下一步的状态 | 这里可能失败 | 失败的代价 | 演练覆盖 |
|---|---|---|---|---|---|---|
| 1 | 241 shell：`run_d2.sh` 第 29–36 行，输出目录必须不存在，写 `launcher.log`、`start` | 命令行参数 | 新目录；环境去掉 `CL162_REAL_LABEL_UNLOCK`，4 线程，`nice -n 19` [C08] | 目录已存在即拒绝 | 无：未读 | A1、A2（经驱动调起；B 段直接起，内部相同）|
| 2 | 子进程 python：`d2_dayseries.py` 第 67–74 行，拒绝环境变量里的解锁；`load_frozen` 从 CL231 部署代码目录导入并记模块摘要 [C09] | 冻结 cl162 v1.2 代码 | 已导入模块；`run_record` 记模块与输入摘要 | 导入失败 | 无：未读 | A1、A2 同一代码目录 |
| 3 | 同一进程：第 76–102 行，特征校验，由已存动作重建 P_del、G_direct 并与运行时 `oof_actions_sha256` 比对，不符 rc 4 [C10] | 特征目录、动作 CSV、selection | 六个动作集 | 摘要不符 | 无：未读 | A1、A2（P6 六对相符）|
| 4 | 同一进程：第 105 行，唯一一次 `open_label_table(table_real, features, real_unlock=解锁)` [C11] | 真实表、解锁文件 | 内存中的 D、Gdel、JS0、switch | 表头摘要与解锁不符、特征绑定不符：在读数组之前拒绝 [C12]；数组摘要、形状、非有限、切片绑定不符：在读数组之后拒绝 [C13] | 前一类无读取；后一类数组已读、无输出，算一次读取 | A 段走不到真实分支；CL231 用同一 `labels.py`、同一表、同一解锁文件走过 [C14] |
| 5 | 同一进程：第 110–120 行，冻结报告器对三个系统两个策略算 θ 与三系统平均 [C15] | 已开标签、动作 | 每条 θ 的点值与 `_days` | 报告器异常 | 读取已用，无输出 | A2 替身走通；同一报告代码在 CL231 真实运行中跑过这些动作与标签 [C14] |
| 6 | 同一进程：第 122–158 行，内部检查：40 天、日序列均值与独立聚合都等于点值，三系统逐日平均等于报告器平均，不过 rc 5 [C16] | 第 5 步结果 | 内部检查表 | 天数不是 40 或差超容差 | 读取已用，不写日级表 | A2 通过；CL231 记录这 12 个量的有效日都是 40（本会话核过 `report_P7.json`）|
| 7 | 同一进程：第 160–165 行，比较器对 `report_P7.json` 的 16 个点值，容差 1e-9 mm，不符 rc 3 [C17] | CL231 `report_P7.json` | 比较表 | 不符 | 读取已用，不写日级表 | A1 用同一份真实参照走过不符分支；A2 走过相符分支 |
| 8 | 同一进程：第 167–181 行，写日级表、点值、`run_record`、`DONE` [C18] | — | 日级表及其摘要 | 写盘失败 | 读取已用；/home 可用约 2.3 TB（A 段读数）| A2 |
| 9 | 241 shell：`run_d2.sh` 第 20–28、43 行，第 1 步返回 0 才起第 2 步 F1 [C19] | 日级表、事实文件 | `s2/` 结果 | F1 脚本异常 | 不需要再读：`run_d2.sh step2 <目录>` 单独续跑 [C20] | A2 |

## 检查结论

- 走过的五个可能在读取之后失败的位置（第 4 步后一类、第 5 至 8 步），两种情形 A 段都覆盖了：第 7 步的不符分支用的就是真实参照文件，相符分支在 A2；第 4 步真实分支与第 5 步在真实标签上的运行，由 CL231 用同一代码、同一表、同一解锁文件跑过 [C14]。[N01]
- 命令行里写死的 δ = 3.1852250056378315 [C21] 等于 CL231 配置的 `delta_mm`（本会话读过配置）；θ1–θ4 只由组成量经 `mean_q` 得出，不经 δ [C22]。[N01]
- 进程安排：一个 Python 进程，标签只开一次，之后没有子进程；A 段与 B 段的差别只有父进程（驱动或 nohup）、表路径、解锁文件、新输出目录四项（A 段报告第 3 节）[C06]。[N01]
- 共享资源：只用 CPU；不写 /mnt/evo；输出写 `/home/thsxw/cl131/cl966_d2/` 下的新目录。241 上 CL965 的写入目录是 `/home/thsxw/cl131/cl965_apply_entry` [C23]，与本任务不重叠。[N01]
- 没有标“未演练”而又在读取之后的步骤。[N01]

```claims
C01 | sha | T5\cl966_heldout7b_d2_dev_dependence\exec\code\run_d2.sh | 00c87c3606cb3c78cc705a05d53b799f022e9ed2ca1787aad2478f32281d9fc8
C02 | sha | T5\cl966_heldout7b_d2_dev_dependence\exec\code\d2_dayseries.py | ff0770c8e78f105bc69f4d0ba222e7b4e5c5cc645410258c453e433cebe13b3f
C03 | sha | T5\cl966_heldout7b_d2_dev_dependence\exec\code\d2_compare.py | 2a0a5bc47f7f927394b2ca5fe14a9c4368430e16e48d6f274065a503fcfdae7e
C04 | sha | T5\cl966_heldout7b_d2_dev_dependence\exec\code\d2_lib.py | 418f0f4489c4a50674409cf1590df147b29bd0b3f2b19b8d528188e73badff8b
C05 | sha | T5\cl966_heldout7b_d2_dev_dependence\exec\code\d2_f1.py | 03de7b7f54462eea32d46540de4442c8c569fe88fd8efb574e8a81208d31a1a7
C06 | sha | T5\cl966_heldout7b_d2_dev_dependence\exec\REPORT_CL966_SEGMENT_A.md | 752dd7fe661eb510b8cd5d36d10950ced606b468c4fd61b921afe8ab9e07bec6
C07 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\labels.py | 110 | contains "def open_label_table(path, feat_dir, real_unlock=None):"
C08 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\run_d2.sh | 16 | contains "env -u CL162_REAL_LABEL_UNLOCK"
C09 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\d2_dayseries.py | 69 | contains "C, LB, RP, mod_sha = load_frozen(a.code)"
C10 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\d2_dayseries.py | 102 | contains "return stop(4,"
C11 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\d2_dayseries.py | 105 | contains "lab = LB.open_label_table(a.labels, a.features, real_unlock=(a.unlock or None))"
C12 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\labels.py | 121 | contains "unlock = _check_real_unlock(hashlib.sha256(header_bytes).hexdigest(), real_unlock)"
C13 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\labels.py | 145 | contains "_check_slice_binding(header, out, unlock)"
C14 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 46 | contains "--labels /home/thsxw/cl131/cl183_seed1/table_real"
C15 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\d2_dayseries.py | 116 | contains "R, comp = rep.policy(s, acts[(s, pol)], pol, fam)"
C16 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\d2_dayseries.py | 158 | contains "return stop(5,"
C17 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\d2_dayseries.py | 164 | contains "return stop(3,"
C18 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\d2_dayseries.py | 179 | contains "with open(os.path.join(a.out, 'DONE'), 'w', encoding='utf-8') as f:"
C19 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\run_d2.sh | 43 | contains "then step2; rc2=$?; fi"
C20 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\run_d2.sh | 4 | contains "resume: step 2 only on OUT/s1/day_table.csv (opens no label table)"
C21 | line | T5\cl966_heldout7b_d2_dev_dependence\exec\code\run_d2.sh | 39 | contains "--delta 3.1852250056378315"
C22 | line | T5\cl162_policy_pipeline_code\code\cl162\report.py | 115 | contains "R['4_theta2'] = self.mean_q(comp['theta2_term'])"
C23 | line | T5\cl965_heldout7b_apply_entry\DISPATCH_CL965_HELDOUT_APPLY_ENTRY_STAGE1.md | 97 | contains "/home/thsxw/cl131/cl965_apply_entry"
N01 | nocode | 走查表的读法、出处与结论；不是对代码行为的新断言
```
