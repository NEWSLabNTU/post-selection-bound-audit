# CL678 第 0 步停止记录 · 方案乙的地图分支
级别 1 — 若误解 P5，折线计数可能支持错误的配置选择；由负责人确定统计含义后恢复。
Action: none

## 裁定问题

建议保留发布的 MTR 地图分支，把 P5 定义为每个训练样本在 768 上限之前的候选折线段数，并报告超过 256 的样本比例和分位数。同一个场景里的目标共用切出的候选段集合，统计时仍按样本键加权。若采用，设计页应删去该分支先按 100 米筛选的描述。若科学问题要求显式范围筛选，需另定配置与 P2 对照。两种口径可能改变 P5 的分布，本次没有观测该分布。[C01] [C02] [C03] [C04]

## 第 0 步与证据

1. 派发摘要与负责人所给一致，配套回执末行为 PASS。第 2 节的历史硬件与负载描述不要求推断本日状态；架构可能引起数值差异是待测假设。Wayformer 历史耗时与原报告一致。上游入口按核数设置工作进程，与实际选用的构建并行度有别。场景入口与所引摸查报告一致。停止点在派发所采用的设计依据。[C01] [C05] [C06] [C07]
2. r5 第 3 节称先按地图范围筛折线，再按距离取最近者。其 M15 指向 get_map_data。发布的 MTR 配置在第 62 行启用手工切段。上游基类在第 409 行根据此开关选择 get_manually_split_map_data；Wayformer 的历史配置把开关设为 false。[C02] [C03] [C04] [C08]
3. 手工分支按点间距断开、按每段点数切段，超出上限时再按各目标偏移中心选最近者。该函数没有读取 map_range；另一分支读该字段并在 x、y 两轴检查范围。已从派发绑定的 142 历史回执还原基类、比对其摘要并复核同一分支逻辑。历史代码不代替本日导入核对。[C04]
4. 原始核对输出还列有本机 MTR 配置、MTR 数据集子类与 142 历史记录的字节摘要差异。尚未判定这些差异来源。本机上游 MTR 数据集子类仅调用父类构造。[C04] [C09]

## 进度、验收计划与现场状态

按 v4 A9/C 在构建前停止。P1 样本键、P2 配置、P3 性能、P4 跨机字段、P5 折线计数与 P6 源场景传输均未运行，验收计划未冻结。两机均未连接、未创建任务目录，远端新增文件数与体积均为零；本次没有取得机器负载、两颗种子状态、场景数或 0002 的路径探测结果。142 的 B 段仍受原派发的两个条件约束。[C01] [C10]

## 前提文件与破坏性命令扫描

陈述 1 的前提为派发与回执、CL447 构建记录及 CL671 摸查；陈述 2、3 的前提为 r5、上游 YAML、基类与历史配置、142 回执中的源码；陈述 4 的前提为子类与回执。原始分支核对保存在 records/step0/branch.txt，生成工具为 map_branch.py。背景包括历史资源裁定和构建计划，调用底单为 records/step0/calls.jsonl。受保护的数据文件与远端数据未读。

Codex 扫描以用户发来本派发为起点，截在停止报告组装之前。底单记录每条工具调用及其路径参数，扫描规则检查命令位置的破坏性动词及直接 SSH；包装器是否被执行另经底单核对。截点后只有本地报告与提交门。[C10]

```text
Recorded calls 12 through session line 478
Command-position destructive or direct SSH candidates []
```

```claims
C01 | sha | T5\cl678_nuplan_mtr_pilot_build_two_hosts\DISPATCH_CL678_NUPLAN_MTR_PILOT_BUILD_TWO_HOSTS.md | 7fc95071c846584324339acdd2e41ce15b38fcf8d8baeb742ebf6f3dad8a408c
C02 | line | T5\cl677_surveys_gate_and_design_r5\DESIGN_MTR_THIRD_MODEL_DRAFT_20261127_r5.md | 42 | contains "先按地图范围筛折线"
C03 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 62 | contains "manually_split_lane: True"
C04 | sha | T5\cl678_nuplan_mtr_pilot_build_two_hosts\records\step0\branch.txt | ba7fe98059c9dffb928cdcabf0aff593294b6036eeb9747d0476401ecede7829
C05 | line | T5\cl678_nuplan_mtr_pilot_build_two_hosts\CLAIMS_DISPATCH_CL678_NUPLAN_MTR_PILOT_BUILD_TWO_HOSTS.txt | 24 | contains "RESULT: PASS"
C06 | line | T5\cl447_wayformer_train_h5_build\REPORT_CL447.md | 83 | contains "WRITE 慢约 4.8 倍"
C07 | sha | T5\cl671_mtr_design_draft_and_scene_survey\REPORT_CL671_SCENE_SURVEY_20261127.md | 6340510cdacca2b90f4c09dd92b0278d7ff5b607d43594b07b1e8ccd2c91b1fa
C08 | line | T5\cl447_wayformer_train_h5_build\evidence\inputs\wayformer_read_config.json | 16 | contains "false"
C09 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\MTR_dataset.py | 4 | contains "class MTRDataset(BaseDataset)"
C10 | sha | T5\cl678_nuplan_mtr_pilot_build_two_hosts\records\step0\scan.txt | 5bbc0950330b954aab33e8a9bc3b97b4c73fdfb01d605b68c63bc3cbc3cfbe93
```
