# CL436 补充 07 — 正式配置改指第一波归档目录；两颗种子在 dev29 上重跑访问前检查

写于 2026-11-22 11:20（UTC+08:00）。发给交付 `REPORT_CL436_SUPPLEMENT_06.md`（`30b620f1…`）的会话。不用 workflow skill，不开子代理，不做多代理编排。补充 02–06 的约束照旧。**代码不改，dev29（`c38b1237…`）不变。**

## 原因（审查方已核）

CL308 第二波已于 10:36 开始（`cl308_womd_noise_controls_presealing\wave2\records\STATUS_W2_STEP1_ARCHIVE.md`、`STATUS_W2_STEP2_DEPLOY.md`）。241 上的变化：

- `work/gates/` 的 23 个文件已字节复制到 `work/gates_wave1/`（只读），逐文件摘要相等（`ARCHIVE_WAVE1.json`，`034c8058…`）。
- `CODE_PIN.json`、`GATE_K.json`、`GATE_PSEUDOTRUTH.json`、`GATE_ROSTER.json`、`IDENTITY_MAP.jsonl` 已移出 `work/gates/`。第二波正在往 `work/gates/` 写同名的新文件。
- `$T/code/` 下的三个种子文件已换成第二波版本；第一波版本复制在 `work/gates_wave1/code_wave1/`。

你在 dev29 上跑 20261006 访问前检查时，配置的是旧路径：`REAL_PREACCESS_EVIDENCE_29.json` 的 `wave1.gates_dir` 为 `…/work/gates`。守候脚本 `watch07_29` 若用同一份配置，20261007 会在绑定处被拒（安全，但白跑）。

## 要做的

1. **配置改指归档目录**，照你在补充 06 报告"正式配置"一节已写的布局：
   - 第一波的 `gates_dir`、`code_pin`、`identity_map`、`guard_change` → `work/gates_wave1/…`；
   - `common_py`、`config_json`、`sandbox_sh` → `work/gates_wave1/code_wave1/…`；
   - 20261006、20261007 的 `noise_gates`（含 `positive_seal`）全部 → `gates_wave1/`；
   - `data_dir` 仍为 `work/data`。

   只改路径，摘要一个不改。改前改后两份配置的 diff 写进报告。
2. **停用旧守候。** 若 `watch07_29` 仍按旧配置等待，照上次的办法让它失效，不读数据。
3. **在 dev29 上用新配置跑两颗种子的访问前检查**，先 20261007，后 20261006，顺序执行，用 `ionice -c2 -n7`。CL308 第二波的 K 正在 241 上跑，不得影响它。
4. 第二波尚未产生钉住记录，配置里不要填第二波；第二波产物出来后另做。

## 交付

把两颗种子的结果写进 `REPORT_CL436_SUPPLEMENT_07.md`，附证据文件与 SHA。两颗都通过、代码未改动，审查方即以 dev29 加这份配置写冻结记录。

若有任何一步不过，停下报告，不改代码。
