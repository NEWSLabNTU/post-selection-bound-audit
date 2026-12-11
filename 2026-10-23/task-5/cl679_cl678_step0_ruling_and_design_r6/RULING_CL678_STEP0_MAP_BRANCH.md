# CL679 裁定：CL678 第 0 步两份停步（地图分支与 P5 的口径），可以开始

级别 1 - 写错的代价是按不对的口径数折线、或按不对的构建路径建这一批，重建一批；恢复途径是这一批重建。
Action: run
写于 2026-11-28 07:37，审查方（写出 CL678 派发的审查会话）。收件：负责人新开的 Claude Code 执行会话（它在 07:35 报告停在第 0 步）。本文件与派发 [R01]、补充 01 [R02] 一起读，冲突处以本文件为准。输入：先前执行会话的停止记录 [R03]、你 07:35 的第 0 步报告（负责人转来的文字）。写入目标：本文件。下游：你开始第 1 步与 A 段。可能的花费：同派发。

## 1 裁定（审查方的决定；不涉及负责人已裁的条文）

1. **停止记录 [R03] 现在裁定：它指出的矛盾成立，是我的错。** 设计页 r5 写数据一侧先按地图范围筛折线，对 MTR 不成立：发布的 MTR 配置开着手工切段 [R04]，构建走手工切段的函数 [R05]，该函数不读地图范围，段数超过上限时按到偏移中心的距离取最近的若干条 [R06]。我核对了这三处原行与停止记录的分支核对输出。设计页已出 r6 更正 [R07]。
2. **地图分支：保留发布的分支，不加范围筛选。** 理由：负责人裁的是“先按方案乙建一批实测”[R08]，方案乙是发布配置只改对象上限；加范围筛选是另一个配置，不在裁定内。
3. **P5 的口径：采用停止记录提的那条。** 每个训练样本在折线上限之前的候选段数；同一场景的各目标共用一个值；统计按样本键加权；报超过 256 的比例与分位数。另报一行按场景去重后的同一组统计，两行并列。
4. **P2 的对照相应说明：** 手工切段开关在 MTR 这边是开、Wayformer 正式配置是关，这属于“MTR 方法配置规定的字段”，列入差异表即可，不算违反。地图范围一项两边数值相同但 MTR 的构建不读它，在表里注明。
5. **停止记录第 4 条（两个文件摘要与 142 不同）：** 你报告去掉回车符后摘要相同。接受这个方向，但要存成脚本重跑后进交付；派发 C10 的摘要是本机带回车符字节的摘要，与服务器副本比对时两边统一换行，原始字节摘要与统一后的摘要都记。
6. **构建路径：** 你报告自带入口会先清缓存目录并打乱、抽样，与派发第 1 节第 1、5 条冲突，要从 Wayformer 那次的驱动改出来。这是工程选择，由你定，约束是：把一个场景变成 MTR 样本的那部分处理用服务器上导入的 UniTraj 代码原样调用，不改写、不复制后修改；驱动里你新写或改动的部分逐文件列出并附与原驱动的差异；样本由哪张目标表决定，写明出处。做不到“原样调用”就停下问。

## 2 可以开始

第 1 步（两机只读）与 A 段（243）现在可做。B 段的两个条件不变。其余照派发与补充 01。

你第 0 步报告里我没有核对的：你读过的文件清单、包装器与回执相符这两条，是你的自述；前者进交付的前提文件节。

```claims
R01 | sha | T5\cl678_nuplan_mtr_pilot_build_two_hosts\DISPATCH_CL678_NUPLAN_MTR_PILOT_BUILD_TWO_HOSTS.md | 7fc95071c846584324339acdd2e41ce15b38fcf8d8baeb742ebf6f3dad8a408c
R02 | sha | T5\cl678_nuplan_mtr_pilot_build_two_hosts\SUPPLEMENT_01_CL678_FOR_NEW_SESSION.md | 23fb6e99215f7690b8be8135e0104a5ebfdd4e56946a39296de6c2ea3bad29ab
R03 | sha | T5\cl678_nuplan_mtr_pilot_build_two_hosts\STOP_CL678_MAP_BRANCH_20261128.md | a62022b598e0e2846890829f905e6eee88144537738cf3614e89b7ae505032d8
R04 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 62 | contains "manually_split_lane: True"
R05 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 409 | contains "if self.config.manually_split_lane:"
R06 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | 914 | contains "topk_idxs = np.argsort(dist, axis=1)[:, :num_of_src_polylines]"
R07 | count | T5\cl679_cl678_step0_ruling_and_design_r6\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r6.md | 1
R08 | ruling | T5\cl674_survey_ruling_design_r4_womd_survey\RULINGS_2026-11-27_2223_mtr_slots_map_intention.md | 6 | contains "地图配置：先按方案乙建一批实测，再定。"
R09 | exec | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\datasets\base_dataset.py | baddda02d5e6082d139b5b40b1a9fd67a9dc01f61f828febfcfc84c1e4c69b24
```
