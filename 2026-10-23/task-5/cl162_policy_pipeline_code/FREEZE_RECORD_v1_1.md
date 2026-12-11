# 策略流程代码冻结记录 v1.1（2026-11-14 14:4x，UTC+08:00）

- 状态：**冻结**。真实运行只用下面绑定的代码；v1.0（`FREEZE_RECORD_v1.md`，6b5529f0a8b95054be940b1e5b7680b41c106c7092c5a795dd47672c7598cf0c）保留为历史版本，不再用于真实运行。此后任何改动都要先记录原因，另立版本。
- 依据：策略阶段登记 v1.0（3e59ed99…5a8945de）及补充说明 1、2、3；用户 2026-11-14 14:07 的裁定（`T5\cl174_external_view_v11_and_additivity\RULINGS_2026-11-14_1407_round10_items.md`，f0dd244aca8ec265e8b809cff5eb8ea6fe7453ce986604844c9c3aa9b053021d）："v1.1 改两处后从简验证再冻结"。
- 冻结时点：任何真实 dev 标签连接到这份代码之前。

## 冻结的代码

- 部署 tar：`T5\cl175_v1_1_two_fixes\remote\deploy_v1_1_cl175.tar`，SHA-256 `74975313f94ebdccc0180105383a19b1dd42adf2e836d6c3003dca616f8f3936`；241 上的目录 `/home/thsxw/cl131/policy_pipeline_v1_1_cl175/`。
- 相对 v1.0 只有一个文件不同：`cl162/labels.py`，v1.0 为 3580845f…2f5d，v1.1 为 `8aaa2dfda3d182893436c723b9e345fd3f47d3e5b37fcc00920267e2732cae22`；其余 25 个文件逐字节相同（`T5\cl175_v1_1_two_fixes\FILE_SHA_v1_0_vs_v1_1.txt`）。
- 差异：`DIFF_v1_0_to_v1_1.patch`（112 行）；相对 CL173 的中间版本（20be73b6…，**作废，不得使用**）的差异：`DIFF_v1_1_CL173_to_CL175.patch`（48 行）。
- 审查方已逐行读过两份差异：改动只在读表入口；合成表这一支的接受条件与 v1.0 相同。

## v1.1 相对 v1.0 的行为

- 合成标记的表：与 v1.0 相同。
- 带真实标记的表：只有在提供解锁文件（参数 `real_unlock=` 或环境变量 `CL162_REAL_LABEL_UNLOCK`）时接受；解锁文件点名该表 `HEADER.json` 的 SHA（取自解析所用的同一份字节）与三份切片头的 SHA；每个数组的第一维必须为 3；每个系统的数组须与表头绑定的切片 SHA 一致。其余检查（格式、特征表绑定、数组 SHA、形状、有限值）照旧。

## 测试证据

- `REPORT_CL162.md`（5088459b…d15f）、`REPORT_CL162B.md`（427f0b59…ed47）：v1.0 的全部测试。
- `REPORT_CL173.md`（b14fbb8e5fa46828bf47d9d2d28159cb8bcfff3f7d7ee48980e7297289354f9a）：中间版本的六个合成运行与 v1.0 逐字节相同；真实标记相关的接受与拒收测试。
- `REPORT_CL175.md`（b6bd0b60e6cf7876b87e5b7b52ae8fd6d413ca83e2a775e4ac947b0a214d5b5e）：CL162 的 14 项、CL173 的 18 项单元测试通过；新增 7 项（头文件被替换、表头不符、第一维为 4 的四种情形、未改动的真实表）通过；`planted_r` 合成运行的 75 个输出与 v1.0 逐字节相同。

## 配套（不属于冻结流程，各自有 SHA 绑定）

- 转换器与组装器：`T5\cl173_label_converter\CONVERTER_BINDING.md`（69ba3bd8fe64cb1b0ff0ade56685effc6d8e1f50daaa7e88fb54d065432c2acb）。该文件里 v1.1 一栏写的是作废的中间版本 20be73b6…；以本记录为准，读表入口绑定 8aaa2dfd…。

## 真实运行的前提与必须遵守的事项

1. 种子 1 打分完成，并做逐动作的概率加权 ADE 存储（另行派发，一次登记用途内的真值访问）；三份切片齐全、组装完成。
2. Δ 按登记固定为数值（0.01 × 三颗种子 dev S0 Top-1 ADE 日等权均值的平均），在打开真实标签之前写进运行派发。
3. **运行时必须显式传 `--delta <数值>`。** `run_pipeline.py` 的默认 `--delta synthetic` 会从表里的 JS0 推出 Δ；v1.1 没有改这个入口，只能由运行派发与运行脚本保证。运行输出的配置记录里会写出 `delta_source`，事后核对它不是 `synthetic`。
4. 审查方（或用户）核对表头绑定的切片与来源 SHA 后签发解锁文件，内容或 SHA 写进运行派发。
5. 冻结时定下的取值不变：`--clip none`、`--band-scope listed`、`--band-strata dev`。
