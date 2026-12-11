# CL162 进度记录（2026-11-13 21:05 +08:00 暂停；REPORT_CL162.md 尚未写，SHA 尚未报）

## 已完成
- 开工核对：派发 450e72a4…fe0de 与 6 个依据文件（v1.0 3e59ed99、补充说明 1 1deccd58、上位 9bc95cf8、policy_features.py 978469e1、folds.csv 7eba2e8a、stat_inference.py f102a34b…，以及 train_select.py 9a20d4d2）全部一致。另用了切分文件 `development_v2_matched_recordings.csv`（fcbe0c2d，与 SHA256SUMS 一致）作 B*。
- 代码（本机 `code\cl162\`，241 `…/policy_pipeline_v1_0/code_s2/`，tar 55c17427…5751）：features_v1.py aed1535f、labels.py 3580845f、core.py 44d0ecd4、report.py 96f85996、run_pipeline.py bc484b34、compare.py f35703fa、probe.py 614341e4、tests/test_cl162.py 6ca09fa4。
- 单元测试 14 项（T1、T2、T3、T7、标签门、夹具级 T4/T6）本机与 241 都通过。
- 241 新目录 `/home/thsxw/cl131/policy_pipeline_v1_0/`：
  - 特征 v1.0（`features/`）：2,455 个可替换窗口，x(o,i) 1,647,996 × 111，x(o) 34,370 × 43；四项机械核对全部成立；ego 锚点帧无效 0 个；列清单 `columns_v1_0.csv`。用时 2:15，峰值 1.56 GB。
  - 合成标签 noise / planted / heavy（种子 162000）。
  - 冒烟运行（预算 2,3,4）rc 0，21:44。
  - 阶段 2（CPU，预算 10,20,40，6 线程）全部 rc 0：
    - **T6** noise 跑两遍：74 个文件逐字节相同。
    - **T4** 打乱折 2 的标签：全部策略、三系统，折 2 的 540 个窗口动作 0 变化；其余折有变化（如 G_direct 456/614/438）。通过。
    - **T5 噪声**：嵌套 OOF U 三系统平均 G_direct 0.147、P_del 0.161、H_cv 0.811、G_rank 0.159、R_swap 0.037 mm（带都含 0；Δ = 11.20）。
    - **T5 植入**：G_direct 11.85 [9.90, 13.79]、P_del 1.64 [1.08, 2.21]、G_rank 10.31，明显为正；阳性对照 pass。**"嵌套 ≤ 选择后未嵌套"按系统并不都成立**（G_direct 系统 1、3，P_del 系统 2，G_rank 系统 1、3 嵌套略高），三系统平均几乎相等（G_direct 11.846 对 11.850）。T5 不在停工清单内，如实报告；T8 全规模会再给一组。
    - heavy：各策略 U 在 0 附近或为负，阳性对照 fail（符合设计）。
    - **裁剪**：clip 5.0 与不裁剪在缩小预算下除 CONFIG 外全部输出逐字节相同（梯度范数可能从未超过 5）；全规模是否有差别待 T8 之后另测或在报告里说明。
- 用户裁定（11-13 19:4x）：GPU1 上只有 Xorg 显示进程视为空闲，可用于 T8。

## 正在运行（不依赖本机连接，nohup setsid）
- **T8**：241 GPU1，planted 标签，全规模（预算 1000/3000/10000，批 8192），全部策略、三系统、嵌套 + 最终拟合 + P7/P8。20:09:30 启动，PID 3650805，输出 `runs/T8_planted_gpu1/`，日志 `logs/T8.stderr`、`logs/T8.time`、`logs/T8.timing.json`，结束后自动写 `logs/cmp_T8.json`、`logs/T8.du`、`t8.rc`。启动时 GPU1 无计算进程、无 MPS。进度：系统 1 的 G_direct 1,544 s、P_del 2,124 s 完成；预计全程 5–6 小时（约 11-14 01:30–02:30 结束）。

## 恢复后要做
1. 读 `t8.rc`、`logs/cmp_T8.json`、`logs/T8.time`、`logs/T8.timing.json`、`logs/T8.du`（命令模板见 `remote/s_wait2.sh`、`s_peek4.sh`）。
2. 取回小文件（report_P7/P8、CONFIG、selection、MANIFEST、features/CHECKS.json、columns_v1_0.csv、MANIFEST）到本机 `results/`；大文件不拉回。
3. 写 `REPORT_CL162.md`（歧义清单草稿在 `REPORT_CL162_draft_sections.md`，并入后删除草稿可留），完成 `FREEZE_RECORD_CANDIDATE.md` 的绑定一节（修正"Philox 以外的 mt19937"为"mt19937"），生成 `SHA256SUMS_CL162.txt`，报告 REPORT 的 SHA。
4. SSH 记录编号本次用到 #89–#102。
