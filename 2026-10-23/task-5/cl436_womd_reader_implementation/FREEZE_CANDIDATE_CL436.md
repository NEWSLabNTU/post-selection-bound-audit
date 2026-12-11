# FREEZE_CANDIDATE_CL436 — WOMD 一次读取的读取器，冻结候选（未冻结）

2026-11-22（UTC+08:00），按补充 06（`cl477_cl308_wave2\PROMPT_CL436_SUPPLEMENT_06.md`，`22efdd7a…`；裁定 `RULINGS_2026-11-22_0100_cl308_wave2.md` 第 1–3 条）更新：钉住记录 `config` 逐波对本波文件、`stage.sh` 只许两个已知版本、ROSTER 取本波钉住记录列出的那份；补充 05 的三文件规则见 `REPORT_CL436_SUPPLEMENT_05.md`，本轮见 `REPORT_CL436_SUPPLEMENT_06.md`。本文件只记录候选，不是冻结；审查方核过差异后冻结。上一候选 `dev28.tar`（`5249ea0e…`）作废。

## 候选

| 项 | 值 |
|---|---|
| 部署包 | `exec/stage/dev29.tar`，SHA-256 `c38b1237faa42c33ffea3220a83e316cbb785588707a8532c385d0704d5413bc` |
| 成员清单 | `exec/stage/dev29.tar.sha256`（同样并入 `CODE_SHA256SUMS.txt`）；本机 `code/womdr/*.py`、`code/standin/*.py` 与包内成员逐字节相同 |
| 入口 | `python -B -m womdr.entry --config CFG --mode {standin,real} --root ROOT [--release P --release-sha S] seed SEED | joint` |
| 返回码 | 0 完成；4 登记的停止；3 CL168/CL176 核对失败；5 阈值三元组不一致；7 包装器前提（身份、标记、摘要、普查）；1 其他失败 |
| 执行环境（入口自查） | Linux；核心转储上限 0 且进程不可转储；无活动 swap；`OMP/MKL/OPENBLAS_NUM_THREADS=1`；`CUDA_VISIBLE_DEVICES=`；nice 19；I/O 普通类第 7 档或 idle；`PYTHONDONTWRITEBYTECODE=1` 且 `-B`；`TMPDIR` 与运行根在配置的 `task_root` 内；`budget.disk_bytes`／`ram_bytes` 与 /mnt/evo 留 70 GB |
| `PYTHONPATH` | `<包根>:<包根>/cl298:<包根>/frozen:/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code` |
| 环境 | 241，Python 3.10.22，numpy 2.2.6，scipy 1.15.3；`nice -n 19 ionice -c2 -n7` |
| 规格 | `SPEC_WOMD_READER_v0_3.md` `6c92681d…6c12` |
| 管辖文本（随包） | `governing/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md` `73428a8b…` |

## 包内绑定的冻结文件（逐字节，未改）

与 `dev15.tar` 相同的 40 个成员（`cl131/`、`cl298/`、`frozen/`、`scorer/`、`governing/`、`receipts_real/`）逐字节未变，摘要见 `CODE_SHA256SUMS.txt`。新增一个绑定成员 `cl308ref/cl308_kernel.py`（`87dd559ba07ecb93b6533744a09146693f0542566dea74564b9fda33a2f19987`），是 CL308 生产者原文件的逐字节拷贝，只供替身做键控打分等价比对时执行，生产代码不导入它。

## 新增与改写的读取器模块

`womdr/release.py`（新）、`womdr/environment.py`（新）、`womdr/preflight.py`（新）；`provider.py`、`seed_main.py`、`joint_main.py`、`step1a.py`、`receipts.py`、`noise.py`、`readings.py`、`writers.py`、`wrappers.py`、`entry.py`、`arms.py`、`item11.py`、`item12.py`、`items18.py`、`census.py`、`scoring.py`、`inputs.py` 有改动。逐条对应见 `REPORT_CL436_SUPPLEMENT_02.md`。补充 04 改了 `receipts.py` 的 CL308 部分（`load_waves`、`compare_common`、`code_matches_pin`、`bind_noise_gates`）、`noise.py` 的 `Seal.__init__`（按封存选波），以及 `release.py` 的 `configured_digests`（一处表达式）。补充 05 只改 `receipts.py`（`compare_config`、`compare_sandbox`、`load_waves` 的三文件比较）。补充 06 只改 `receipts.py`（`WAVE_PIN_FIELDS` 去 `config` 并逐波核 `config`、`STAGE_SH_VERSIONS`、ROSTER 取本波钉住记录列出的）；包内新增绑定成员 `receipts_real/cl308_wave2_proposed/`（CL308 拟议的三个文件，只供正例核对）。

## 正式配置须新增的键（替身配置已有，正式配置在最终冻结时补齐）

- `task_root`、`budget {disk_bytes, ram_bytes}`、`stages = [arms, item12, noise]`（真实模式必需）。
- `stage_a {DONE_conversion, DONE_windows, DONE_inputs_shared, STORAGE_POLICY.json, CONFIG_DIFF_CL250.json}`，各为 `[路径, SHA-256]`。
- `ledgers.<seed>.done_sha256`（`DONE_ledger_<seed>` 的摘要）。
- `noise.cache_windows_sha256`（= `cache/WINDOWS.jsonl` 的摘要，即 CL308 的 `WINDOWS_SHA`）；`noise_gates.<seed>` 增 `ROSTER`、`code_pin`（该种子所属那一波的 `CODE_PIN.json`）与 `guard_change`（第一波 `GUARD_CHANGE_RECORD.json`）。
- `noise.waves`（补充 04，取代 `noise.gates_dir`／`data_dir`／`identity_map_sha256`）：每波 `gates_dir`、`data_dir`、`code_pin`、`identity_map`、`common_py`、`config_json`、`sandbox_sh`（各 `[路径, SHA-256]`；后两项为补充 05 新增），第一波另有 `guard_change`，以后各波另有 `deviation`；`ledgers.20261008.dir` 须为 20261008 正式账本的真实目录（第二波 `sandbox.sh` 的账本绑定按它核对）。第一波真实值见 `REPORT_CL436_SUPPLEMENT_04.md` 末节。
- `population.training_config.<seed>`（CL213 `config_actual` 文件）；`population.registered` 与规格第 269 行及 CL429 登记数完全一致（代码里有同一组常量，真实模式逐字比较）；删去 `training_batch`／`training_epochs`。
- `cl429.records_sha256` = 上游 RECORDS `4e95462a…`；`population.registered.cl429` 含 `records`、`fast_records`（31,736）、`high_speed_records`、`records_sha256`。
- 真实模式：`real.stage0_code`（CL196 代码目录）与 `real.unitraj_root`；放行的 `annotations.track_id_counts` 须覆盖整个普查（取自转换器的 `raw_identity.jsonl`）。
- 放行文件按 `release.py` 文件头的格式（运行根、种子顺序、不含标签的清单根、每项凭据信封与证据、裁定与时间戳记录、`CL308_ROOT_30.json`、最终代码清单）。

## 冻结前的证据

- 替身全入口干跑：241 `/home/thsxw/cl436_womd_reader/harness_29`（run 29，部署目录 `dev_29`），用的就是这个部署包；证据 `exec/STANDIN_EVIDENCE_29.json`（SHA `be1ddd42d90ff7f644670906efc2e91d937f68446bab30e1295d6d246fe6c3e0`）。十三类比较全部通过（含真实提供者演练、CL308 waves 与拟议第二波真实文件的正例），1188 项检查，失败 0；步骤错误记录为空；rc 0，墙钟 1:26:36。
- 真实提供者演练（训练侧，62 个场景）在同一次干跑里以独立子进程完成，摘要并入上面的证据文件。
- CL308 第一波真实回执、到访问之前的全链（同一部署包，241 `preaccess_29`）：20261006 全部通过；证据 `exec/REAL_PREACCESS_EVIDENCE_29.json`（SHA `7bd332a659270891c4ca4265ab033a442ec48b9078fad4fe050581cc5be1c35d`）。20261007 的结果见 `REPORT_CL436_SUPPLEMENT_06.md`（241 上的守候脚本 `watch07_29` 在其封存稳定 15 分钟后用同一部署包运行）。
- 冻结核心改动账：`exec/FROZEN_TOUCH_LEDGER.json` 未变（冻结文件零修改）。

## 审阅时请特别看的地方

1. `womdr/release.py` 与 `womdr/provider.py`：放行核对的每一步；真实提供者已在训练侧演练（访问前的准备、定位到 30×2 坐标、标注解析），仍未对评估侧执行。
2. `womdr/receipts.py` 的 `load_waves`／`compare_common`／`compare_config`／`compare_sandbox`／`code_matches_pin` 与 `womdr/noise.py` 的 `Seal`：第一波沿用规则（`deploy_s03` → `w1r4_now`，以本名列入 `reused_receipts`）；第二波方案 A 的逐行比较与身份图比较。第二波真实文件出来后须以真实文件再核一次（替身的偏离记录文件名与字段是按派发描述生成的）。
3. `womdr/joint_main.py` 的 `Products` 与 `verify_stage`、`check_triplet`、`read_sealed_168`。
4. `womdr/step1a.py` 的赢家核验与前缀序列比对（1e−9 绝对容差）。

审阅后若改任何生产代码，须重建部署包并在同一部署包上重跑全部替身干跑，再记一次候选。
