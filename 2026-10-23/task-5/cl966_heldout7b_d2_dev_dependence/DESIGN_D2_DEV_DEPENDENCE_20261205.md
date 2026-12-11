# DESIGN_D2_DEV_DEPENDENCE_20261205：开发集依赖诊断 D2（含一次开发集标签表读取）

Tier 3 - 写错的代价是一次开发集真值读取产出的日级表不是 θ 的分解，D2 的方差比建在错的输入上而 7b 凭据第 2 项失真；恢复途径是 A 段在替身标签上先走通全部代码，B 段同一进程先复现 CL231 的四个 θ 点值，对不上就停、不写日级表。
Action: none
写于 2026-12-05 16:09，会话「留出线7b」。负责人 16:04 对 D2 的方向回复“同意。” [C01]；本页是读取前的设计页，批准另行请求。[N01]

1. **服务的句子。** 7b 凭据第 2 项要 D2 的执行及审定记录 [C02]；登记写明无论结果如何正式总体推断保持关闭 [C03]。论文里它是一句披露：在 40 个开发车日上，按字面车辆（日期）簇重抽相对按车日重抽，θk 的方差比为 DE，这是本重抽设计下的描述性方差比 [C04]，留出集的日级带没有计入这层依赖。最强的干净结果也只到这一句，不支持任何显著性或开门判断。[N01]

2. **对手解释。** 同一组 DE 数值还可能来自：(a) 日级序列算错（录制不等权、窗口没先在录制内平均、取了别的策略或系统），用 B 段正对照分开：日级序列按日等权的均值须复现 CL231 记录的 θ 点值 [C05]；(b) 簇映射错（车辆或日期标签错位），用映射来自不读结果的事实文件、且逐车日核对计数来分开 [C06]；(c) 重抽实现错（固定除以 N、先算簇均值），用 A 段的植入结构对照分开（第 3 条）；(d) 簇大小不均与城市构成波动本身，原文已规定不写成纯聚类效应 [C04]，本设计不分开它，只披露。[N01]

3. **对照。** 正对照（读取时）：四个 θ 的系统点值与 CL231 的已存结果相差不超过原派发的容差 [C07]。正对照（读取前）：在替身日级表里植入车辆共享效应，DE_veh 须明显大于 1；负对照：替身日级表各日独立同分布，DE 应在 1 附近，判据由执行方从 10,000 次重抽的蒙特卡洛误差推出并写进验收计划。[N02]

4. **分辨率。** 抽样单位是车日，共 40 个 [C08]；车辆簇与日期簇的个数由执行方脚本从映射文件读出，按分组计数减去跨组簇推算约为十几个车辆簇、三十几个日期簇（推断）[C06]。车辆簇少，DE_veh 本身的抽样波动大，所以只作描述，不设阈值；10,000 次重抽只压低蒙特卡洛误差，不改变这一点。[N03]

5. **结果表。** 没有登记的数值阈值，任何结果都不改变 7b 的判读规则 [C03]。

| 区域 | 论文可写的句子 | 下一步 | 我的概率（封存） |
|---|---|---|---|
| 正对照通过，DE 有限 | 上面第 1 条的披露句，填入各 θ 的 DE_veh、DE_date 与 2E 范围 | 审定并入 7b 凭据第 2 项 | 0.85 |
| 正对照通过，部分 DE 记 NA | 同一句，NA 项照原文写原因 [C09] | 同上 | 0.08 |
| 正对照失败 | 不写；不出日级表 | 停下查复算路径，读取是否重做另请负责人 | 0.07 |

两个通过区域给出同一个披露句、只差数字。负责人已裁定 D2 必须做 [C10]，16:04 又同意读取的方向 [C01]，不再另请。[N01]

另封存一个判读前的猜测：三系统均值上至少一个 θ 的 DE_veh 大于 1 的概率 0.65。[N03]

6. **最强构造。** 日级序列不重写算法，直接用 CL231 冻结报告代码的同一聚合，截取它写出前丢掉的逐日序列 [C11][C12]；动作取 CL231 的已存五折外推动作，并以运行时记录的动作摘要核对身份 [C13]。车辆与日期映射用 F1 的事实文件，不读结果。[N01]

7. **代价。** 开发集真值读取一次（按 CL231 的同一张表）；241 上只用 CPU、一个进程，读两个标签数组；不用卡、不训练。开发集真值访问日志追加一条。[N01]

结果出来后填“观察”，与上面的概率对照，在 CALIBRATION.md 加一行。

```claims
C01 | ruling | T5\cl966_heldout7b_d2_dev_dependence\OWNER_MESSAGE_2026-12-05_1604.txt | 3 | contains "同意。"
C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 289 | contains "dev 依赖诊断 D2 的执行及审定记录"
C03 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 181 | contains "无论结果如何，正式总体推断保持关闭"
C04 | line | T5\plan_2026-10-31_first_training\F1_SPEC_v1.md | 43 | contains "统一称为「本重抽设计下的描述性方差比」"
C05 | sha | T5\cl231_policy_stage_real_run\results\runs\own\report_P7.json | e6ab9d689eeaa9ac9c6090aafe93f607a910ec9cef93114b6423c978b37385e3
C06 | sha | T5\plan_2026-10-31_first_training\f1_facts\f1_cluster_structure.json | b7ad2b86f7f416c0468a6cf33f9bb18ebcaf4e821135217e8391bd2e96ff53e6
C07 | line | T5\cl966_heldout7b_d2_dev_dependence\DISPATCH_CL966_D2_DEV_DEPENDENCE.md | 26 | contains "相差不超过 1e-9 mm 才继续"
C08 | line | T5\plan_2026-10-31_first_training\F1_SPEC_v1.md | 23 | contains "dev 为 40 个 vehicle-day"
C09 | line | T5\plan_2026-10-31_first_training\F1_SPEC_v1.md | 46 | contains "下列情况相关项记 NA，并写明原因"
C10 | ruling | T5\cl93_registration_fill\RULINGS_2026-10-31_1020_C11_C12_C14.md | 11 | contains "必须在 7b 放行及 confirmation 开放前完成并绑定证据、签字"
C11 | line | T5\cl162_policy_pipeline_code\code\cl162\report.py | 84 | contains "'_days': a['day_values']}"
C12 | line | T5\cl162_policy_pipeline_code\code\cl162\report.py | 414 | contains "if not str(k).startswith('_')"
C13 | line | T5\cl224_policy_label_variants\v1_2\code\cl162\run_pipeline.py | 168 | contains "'oof_actions_sha256': r['oof'].digest()"
N01 | nocode | 设计页的论证、出处与代价；不是对代码行为的断言
N02 | nocode | 对照的设计，判据由执行方的验收计划从蒙特卡洛误差推出
N03 | nocode | 由分组计数推算的簇数与我的封存概率，标为推断
```
