# CL436 补充 06 — 读取器与 CL308 第二波计划对齐（三处）

写于 2026-11-22 01:00（UTC+08:00）。发给交付 `REPORT_CL436_SUPPLEMENT_05.md`（`710d5664…`）的会话。起点 `exec\stage\dev28.tar`（`5249ea0e…`）。不用 workflow skill，不开子代理，不做多代理编排。补充 02–05 的约束照旧。依据：`cl477_cl308_wave2\RULINGS_2026-11-22_0100_cl308_wave2.md`，以及 CL308 的 `wave2_plan\WAVE2_RUN_PLAN.md`（`0dfcb4ea…`）。

20261007 的后台等待照常，结果写进本补充的报告。

## 要改的（只改 `womdr/receipts.py` 与替身）

1. **`config` 字段。** `WAVE_PIN_FIELDS` 去掉 `config`。改为每一波都核：钉住记录的 `config`，解析后等于本波绑定的 `cl308_config.json` 解析后的内容。
2. **`stage.sh`。** 比较两波的 `all_code_sha256` 时，`stage.sh` 只许是下面两个摘要之一，其余非种子文件仍须逐字节相同：
   - `d7a06ea080792629ec9149d32c85926c175ba4680f3dba12bc5d275e9567bb2e`
   - `0e88a38bc94aaeb1f1c4d666b658d97cadd32538c124d0ebc803b6fbcc1e97e4`
3. **ROSTER。** 第 422–423 行对 ROSTER 一项改为：绑定的 ROSTER 回执必须是本颗种子所在波的钉住记录 `gate_receipts['ROSTER']` 列出的那份。P、T、U 仍须是第一波钉住记录列出的。

## 替身

全入口篡改各加一个，都必须在访问前被拒：
- 第二波钉住记录的 `config` 与本波 `cl308_config.json` 不符；
- `stage.sh` 摘要是第三个值；
- 08 绑定的 ROSTER 不是第二波钉住记录列出的那份。

正例：用 CL308 拟议的三个真实文件，即 `wave2_plan\proposed\` 下的 `6918ead2…`、`d6fb7357…`、`c43347ad…`，按计划第 3.5 节的路径布局构造一份第二波，必须被接受。

## 不变的

在新候选包上于 241 重跑全入口替身干跑，并重跑 20261006 的 `standin.real_preaccess`。20261007 的封存出现后，在同一个新候选包上跑。冻结成员不改。

## 交付

`REPORT_CL436_SUPPLEMENT_06.md`：改动位置（文件:行）、替身结果、两颗种子的真实访问前结果、新候选包与 SHA。仍标"未冻结"。审查方核过差异就冻结，不开复核轮。
