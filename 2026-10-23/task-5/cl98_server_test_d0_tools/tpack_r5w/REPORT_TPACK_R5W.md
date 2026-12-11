# CL v0.98 T4–T6 固定 exp_name 本地修订：报告

状态：**可审查的本地候选。** 这部分工作没有连接服务器。启动和状态读取都未批准。交付后停。

依据：用户原文 `RULINGS_2026-11-01_r5w_fix_request.md`。底稿 `tpack_r4w`（清单 2346691e…，交付时已核对未变）。`w-t4-a`、`w-t4-b`、旧部署和 `tpack_r4w` 都原样保留，新工具不读、不复用、不清理。

## 1. 第 1 点：`exp_name` 读取位置和路径重合

**没有重合，所以继续做了修订。** 完整清单：`EXP_NAME_READ_SITES.md`。

- **入口：** 只有字段定义、阶段列表、`resolve_model_config` 写进 `cfg` 三处，还有它进入 `binding_config_sha256` 这一点。都不产生路径。
- **unitraj：** 绑定的 16 个文件里，只有 `train.py` 第 37、52、65 行用它拼路径和 wandb 名。入口不导入 `train.py`，自己建 Trainer，`logger=False`。其余文件没有读取，也没有动态取键。
- **文件位置：** 全部来自 `output_dir` 和 `uuid4` 的 `run_id`。`check_fresh_root` 要求根目录事先不存在。
- **实际证据：** `w-t4-a`、`w-t4-b` 各 14 个文件都在各自根下，没有相同的绝对路径，文件名不含运行身份或 `exp_name`。

**不能断言的：** 第三方包没有逐行核；取回的文件树只列运行根内。

## 2. 第 2 点：测试

`rev8/tests/test_exp_name_fixed.py`，真实 `compare_runs`、真实恢复绑定检查、真实启动器和账本语义，替身只有模型、Lightning 和数据：

| 测试 | 结果 |
|---|---|
| 两次运行，配置只有 `run_identity` 和 `output_dir` 不同，比对 | 通过，无差异；有断言确认配置差异只有这两项 |
| 比对确实比了真实内容 | 多个不同的 loss |
| 子运行身份和父运行不同的恢复 | 被接受，正常结算，RNG 恢复 |
| **反向：** `exp_name` 随运行变化 | 比对只报 `binding_config_sha256`，每个 checkpoint 一条，与服务器第一次的结果相同 |
| **反向：** 子运行 `exp_name` 与父不同的恢复 | 被拒绝，证实了上次报告里“也会挡住 T5、T6”的推断 |
| checkpoint 上的绑定检查（第二道防线） | 单独测试 |

**工具规则也直接测了：** `test_run_r5w.py` 从 `job_r5w.py` 的文本里取出真实的 `run_config`，生成 8 份配置，走真实 rev8 配置检查：8 份只有一个 `binding_config_sha256`，只有一个 `exp_name`；`x-t4-a` 和 `x-t4-b` 的差异只有身份和根目录。

**变异覆盖“`exp_name` 随运行身份变化”：** 本地组和 `full` 组各一条，都拦住了。

## 3. 第 3 点：新身份、新目录

| 项 | 第一次 | 这一版 |
|---|---|---|
| 运行身份 | `w-t4-a` … | `x-t4-a`、`x-t4-b`、`x-t5-part`、`x-t5-rest`、`x-t5-branch`、`x-t6-whole`、`x-t6-from-9`、`x-t6-from-10` |
| 部署目录 | `task_CL98_entry_rev8_r4w` | `task_CL98_entry_rev8_r5w` |
| 写域 | `task_CL98_r4w` | `task_CL98_r5w` |
| `exp_name` | 每个运行不同 | 全部 `cl98-t4t6` |
| 入口 | rev8 | **字节相同**（有测试核对 14 个部署文件） |

**工具里实际改动的逻辑只有两处：** `job_r5w.py` 的 `run_config` 去掉 `exp_name=run['id']`；`run_r5w.py` 的共享字段加 `exp_name`。其余是文件名和身份的改名。差异见 `DIFF_r4w_to_r5w.diff`。

**预算：** 新一轮 8,704 MiB，加已计费约 181,440,512 B，低于 16 GiB。启动时会读账本实际值。

## 4. 实际跑的测试

| 范围 | 结果 | 文件 |
|---|---|---|
| rev8 全部单元测试（20 个文件） | 596 项通过，跳过 6 项（Windows 不能建链接或没有真实 `/proc`） | `test_results\rev8_unittest_full.txt` |
| 本地（runner、配置规则、绑定、取值） | 71 项，0 失败 | `test_results\runner_tests.json` |
| 远端夹具（WSL；真实的启动、作业、状态脚本，替身入口） | 301 项，0 失败 | `test_results\remote_fixture_tests.json` |
| 变异：工具本地 | 15 条全部拦住，对照组干净 | `test_results\mutation_r5w_local.json` |
| 变异：工具远端 | 75 条全部拦住，对照组干净 | `test_results\mutation_r5w_remote.json` |
| 变异：入口（rev8 新增 + 这轮新增） | 18 条全部拦住 | `test_results\mutation_rev8_new.json` |

**过程中的问题：** 入口有 1 条变异第一轮没拦住（去掉 checkpoint 上的绑定比较）。原因是谱系核对（`entry_checkpoint.py` 第 124 行）会先拒绝这种恢复，那是第二道防线。补了单独的测试后拦住。这里没有改入口。

**工具的变异跑的是最终的脚本；** 之后只改过 `test_exp_name_fixed.py`，它不属于工具。

**没有重跑：** rev7 原有的入口变异、`mutation_route.py` 和 3 个 `wsl_*` 脚本。入口字节没变。

## 5. 本地列示（不带 `--confirmed`）

| 工具 | stdin | 结果 |
|---|---|---|
| `run_r5w.py` | `a4868cd95a689f9c79dab16d5961a314127f4456c0e0375e4d0eed65ebd38110` | 退出码 5，13 项绑定相符 |
| `run_r5w_status.py` | `02bfc5727c293280d7c5d4d527975ed201dcc7f6785c88753fb63caa91f0e320` | 退出码 5，1 项绑定相符 |

没有 SSH，没有 attempt 目录。批准行与第一次相同，旧 stdin 不在新批准内。

## 6. 这轮解决和没解决的

**解决了：** 比对和恢复不再因为 `exp_name` 必然失败。

**没有证明：**

- **本地通过不代表服务器通过。** 这个错误就是本地测试漏掉的，可能还有同类问题。T5、T6 的真实恢复、跨里程碑都还没有跑过。
- **真实比对会不会过：** 第一次排除这个字段后没有其他差异，但只有一次观测，也是共卡环境。
- **长时间等待后的存活：** 仍无先例。
- **`job_started.json` 的 `argv_seen` 为空：** 上次报告的小缺陷，这轮按范围没有修，不影响运行。

SHA：`FINAL_SHA_TPACK_R5W.txt`。清单：`DELIVERY_MANIFEST_TPACK_R5W.sha256`。
