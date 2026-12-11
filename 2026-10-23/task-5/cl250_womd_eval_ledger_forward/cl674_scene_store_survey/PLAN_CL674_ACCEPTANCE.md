# CL674 验收计划（第一次真实运行前定下）

派发 `DISPATCH_CL674_WOMD_SCENE_STORE_SURVEY.md`（`45a49ff7…a1d`）第 4 节。写于 2026-11-27，241 读取之前。范围另依用户裁定 `RULING_2026-11-27_cl674_scope.md`：可列 `converted_v2` 一层；可读 CL211 报告与 CL196 最终报告。

## 数据怎么来

- **241：** `s01_list_scene_stores_241.sh` 发一次（经 CL250 `phase_b/ssh_log.py`，首条 `nvidia-smi`）。
  - 列五个目录各自这一层的名字与类型：两个根、`converted_v1`、`converted_v2`、`formal_v1/converted`。
  - 再加 `df -B1 /mnt/evo`。
  - 不递归，不打开文件，不写。
- **对照值：** 全部由脚本从记录读出，不手抄。
  - `build_expected.py` 从 CL211 报告的逐分片表与 CL213 运行配置 `restart_v2/config_actual_20261006.json` 读出训练一侧逐分片的期望目录名与出处行号；从 `convert_shards_cl250.py` 第 25、36 行读出评估一侧 20 个分片目录名。
  - `make_quotes.py` 按起止标记从记录行中截取 37 条原文。

## 每条性质一行

| # | 检查脚本（SHA-256 见文末） | 对照值及其来源 | 必须通过的用例 | 只改一处、必须失败的用例 |
|---|---|---|---|---|
| V1 | `check_v.py`：`converted_v2` 在；训练 100 行的期望名都是目录；另列多出的名字与根目录一层 | `records\expected_from_records_run1.json`（CL211 第 99–198 行逐分片表 + CL213 运行配置 `train_roots`）；出处原文由 `check_quotes.py` 核（q18–q24） | 真实读数 | `m_v1_expected.json`：第一行（00008）期望名末字符改动，须恰好报这一行找不到 |
| V2 | `check_v.py`：`formal_v1/converted` 在；20 个期望分片名都是目录；目录数与多余项 | 同一 JSON 的 eval 部分（`convert_shards_cl250.py` 第 25、36 行） | 真实读数 | `m_v2_expected.json`：第一个期望名末字符改动，V2 须失败 |
| V3 | `check_quotes.py`：q01–q17 每条在记录原行中逐字存在，且在报告中逐字存在 | 记录文件本身 | 最终报告 | `m_quote_report.md`：报告中 q04 的提交号末字符 0→1，须恰好报 q04 |
| V4 | `check_quotes.py`：q25–q37，同上 | 记录文件本身 | 最终报告 | 同上（同一次运行，另核 V4 各条都过） |
| V5 | `check_v.py`：两个标记之间恰 2 行，表头以 Filesystem 开头，数据行 6 列且挂载点为 `/mnt/evo` | 输出格式（观察输出） | 真实读数 | `m_v5_server.txt`：删去 df 数据行，须报行数 1 ≠ 2 |

## 未列的性质（另加两条）

| # | 检查 | 对照值及其来源 | 防止的损失 |
|---|---|---|---|
| U1 | `converted_v1` 现在不在 | CL211 报告第 65、73 行记它已删（q22、q23） | 防止把旧记录里的 `converted_v1` 当作现存场景库 |
| U2 | 100 个分片上 CL211 表的 H5 SHA = 运行配置的 `artifact_sha256`，样本数 = `h_count`；样本合计 = CL211 第 9 行 | 两份记录，脚本读取 | 防止"训练用的分片"与"转换产出的分片"其实不是同一批 |

## 用例生成与判定

`make_cases.py` 生成用例，`run_cases.py` 运行并判定：`v` 模式在服务器读数之后，`q` 模式在报告写成之后。已在合成输入上全部演练：v 6 项、q 2 项预期全部满足（`records\run_cases_v_standin.txt`、`records\run_cases_q_standin.txt`）。

## 判读

- 真实输入上 V1–V5 任一不过：保存首次输出，停下报告，不改脚本、对照值或范围。
- U1、U2 是自加的工具检查，不过只报告。
- 报告引文不过：报告尚未交付，改正报告引文后重跑，并在交付中列明。
- "记录里没写"的项照实写"记录未写"，不写成"不存在"。

## 脚本摘要

见 `records\plan_and_script_shas_before_real_run.txt`，在本计划写定后、读取 241 之前生成。
