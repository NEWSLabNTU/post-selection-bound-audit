# 交接给 Codex（2026-11-01，Codex 恢复额度）

合同 `SF-OBS-BOUNDARY-20261026-v1`，按 ARIS `experiment-bridge` 推进。本文件只是交接说明，不授权任何操作。

## 0. 开工前先读，读完先用中文向用户汇报，不要执行任何操作

1. `AGENTS.md`（规则照旧）。
2. 本文件。
3. `aris-handoff/refine-logs/EXPERIMENT_TRACKER.md`：从“校准批次工具本地完成”（2026-10-31）读到末尾。
4. `aris-handoff/config/execution_policy.json`：写本文件时 SHA `b3651a45…a76c`，所有开关关闭。
5. `aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/SCALEOUT_BATCHES_20261031/BATCH_EXECUTION_REQUEST_V4.md`：批次怎样批准、运行、验收、释放。
6. `.aris/traces/experiment-bridge/2026-10-27_run02/` 下的 131、135、136、137。

## 1. 第一件事：只读复审 calib02

Claude 既执行又验收了 calib02，还欠 cross-family 核对。用户决定由 Codex 来审，不走 OpenAI API。Claude 写好的 API 包没有发送，也不要发送。

- **审查者：** fresh 的 Codex reviewer，用 ARIS Phase 2.5 配置（`backend=codex`，`gpt-6-astra`，`xhigh`）。记录审查者身份，这算 cross-family。
- **提示词：** `SCALEOUT_BATCHES_20261031/calib02/EVIDENCE_REVIEW_V1/REVIEW_PROMPT_EVIDENCE_V1.md`。阻塞标准用 ARIS 原文，作者（Claude）不改。
- **文件清单：** 同目录 `send_cross_family_review_evidence_v1.py` 里的 `FILES`。这个脚本只当清单看，不要加 `--send` 运行。
- **可以比 API 多做的事：** 直接读文件，可以在本机重跑同目录的 `verify_calib02.py` 和 `tail_check2.py`。这两个脚本不连接服务器，也不打开数组。
- **不能做的事：** 连接服务器；打开数值数组；运行 loader；手动打开历史结果表；改 policy。
- **结果：** 写成 trace 138（下一个编号），同时记入 `EXPERIMENT_TRACKER.md` 和 `EXPERIMENT_CODE_REVIEW.md`。判 BLOCK 时按 ARIS 修复后重审一次，仍有阻塞就停下，让用户决定。

提示词里列了要重点判断的五点：占用由用户担保而不是另一主线确认；一次回复批准两步；网格差异；负载来源未查；提取连接没有单独的超时和传输错误记录。

**顺带可核对（用户没有要求必须做）：** tool-upload、clock-measure、handshake-probe（trace 125–127）的同模型验收也欠 cross-family 核对；2026-10-31 的四城地图复查和报告回传是用户接受的同模型验收。

## 2. 当前状态

| 项目 | 状态 |
|---|---|
| 工具 | 复审 131 PASS：gate v8、batch runner v1、driver v11、worker v11、supervisor v9、receipt v3。服务器上已有 `tools/scaleout_v2/` |
| 轻量动作 | tool-upload、clock-measure（offset −240 秒）、handshake-probe 都 PASS |
| calib01 | D0 一个父日志，工程 PASS，复审 135 PASS，占用已释放 |
| calib02 | V0 两个父日志工程 PASS；fresh Codex 复审 138 cross-family PASS；已恢复给另一主线批准行，确切恢复时刻未记录 |
| 账本 | D0 revision 2（1 个已验收）；V0 revision 4（2 个已验收，131 个未开始） |
| 运行中 | 无。全部开关关闭 |
| 时钟记录 | SHA `5f711ef4…9bb9`，2026-10-31 23:06 测量，**2026-11-01 23:06 过期**。过期后要单独批准重测 |

**calib02 的占用：** 用户已明确说明“已恢复给另一主线批准行”；确切时刻没有记录。`calib02/RELEASE_RECORD.md` 已按该事实更新。这不授权新的服务器动作。

## 3. calib02 留下的事实

- **D0/V0 不要再直接比较 `grid_points`。** 提取器的网格比探针多 1 的父日志有 289 个（共 489 个），因为提取器先枚举到最后一帧，D0/V0 随后才检查未来 3 秒。对 D0/V0，现有核对口径是：记录数 = `valid_anchors_provisional`，记录数 + 排除数 = 提取器网格。A 不适用前一个等式：`formal_data_extract_v5.py` 在 `targets is None` 时不检查未来或实际未来窗口重叠，可能保留尾部点和未来跨断档点。用户已采纳 `AMENDMENT_REQUEST.md` 末节的方案一收窄版；过滤先完成只是执行顺序，不是自动阻断 A 的决定门槛，若实现卡住须回报用户。现有回执只有数量，最多称“数量初步相符”；K 冻结前的逐条正式比较如需服务器 anchor/排除记录，必须另行逐项批准。详见 `calib02/BATCH_EXTRACT_ACCEPTANCE_REPORT_ADDENDUM_20261101.md`。
- veh-16 那 1 个排除的原因在服务器上，没有读，目前是推断。
- 服务器负载（load 9–10，上传时 I/O 2.69/2.41）来源未查。
- `processor_config` 是否完整（地图最多 60 个 lane/lane_connector，没有 route/crosswalk 组）没有确立；科学有效性和全量外推也没有确立。
- 复审 135 的非阻塞项还在。另有：`run_step` 异常时的 outcome；control-upload 回读的原因没有进 SUMMARY。

## 4. 之后的路线（每一步都要用户单独批准）

剩余校准父日志：D0 `2021.09.30.20.55.20_veh-44`、`2021.09.13.13.20.43_veh-45`；A `2021.05.24.16.02.47_veh-35`；V0 `2021.06.12.11.48.53_veh-35`；A `2021.05.24.17.57.11_veh-35`；D0 `2021.05.21.11.47.54_veh-27`；V0 `2021.06.30.20.54.27_veh-38`。之后是全量提取估算，以及 finalizer 之前的首个 D0 导入。

A 只读输入，A 的未来不可读。B 不读。A input-only lidar filter v2 已完成本地合成测试并通过 fresh Codex 同模型 provisional 复审 141；Claude 跨模型代码复审、正式 K 入口接入和真实逐条比较仍未完成，任何 A/服务器动作仍须单独批准。

## 5. 用户的规则（原话和要点）

> “一方面我的底线是任何操作不能影响到另一主线的任务、环境、数据集，但是科研线的要求是要依照ARIS来推进”

- “服务器动作仍逐项来问我”；“不能先斩后奏”。
- 另一主线在 `/mnt/disk1/thsxw/unitraj_av2_v1`：不写入、不安装、不移动、不删除；不访问它的 `data/h5` 和 `runtime`。DB 在它的 `data/extracted` 下，只读。
- **占用约定（用户选的“事前约定”）：** 每次服务器动作前，另一主线确认在释放前不启动 preflight 或 launch、也不连接；没有自动到期；连接中断或状态不明时继续占用，立刻告诉用户，不自动连接；怎样解除由用户决定。VPN 断开也算。文档不能写“完全不影响”。释放只看执行请求 v4 第 5 节。
- 另一主线的工具扫描到同账号进程读不到 cwd 或 exe 就拒绝（我们的 `sshd: thsxw@notty` 算），拒绝会用掉它的一次性启动。它运行时我们不能有 SSH。
- 不重试，不清理，不放宽门槛。保留负面结果。实质性提议写进 `AMENDMENT_REQUEST.md`。
- 私钥留在本机，路径不写进项目文件。服务器 IP 不发给 OpenAI。
- 用中文，简洁。用户有时用手机远程，可能看不到按钮，问题要写完整。
- 用户让执行者自己做研究判断（“你替我决定”），但执行批准和涉及另一主线的底线选择归用户。

## 6. 执行方式

- **每条服务器命令**都要在批准文字里写明：只对这条确切命令请求 `sandbox_permissions=require_escalated`，另写执行方式记录；本地 gate open/close 不提权。提权被拒就不运行，也不绕过。
- Windows Python：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B`。
- WSL 测试 Python：`/home/thsxw/skillformer_envs/sf_server_cu128/bin/python -E -B`。
- 命令形式：`scaleout_batch_runner_v1.py <batch> control-upload`、`<batch> batch-extract`。
- Claude 用过的脚本已复制到 `SCALEOUT_BATCHES_20261031/executor_scripts_claude/`（只是一次性脚本，没有经过复审，也不是批准的工具）：
  - `make_batch.py BATCH ROLE PARENT...`：生成批次和锁定条目。
  - `batch_gate2.py BATCH open|close ACTION [yes|no]`：需要批次目录里的 `<TAG>_APPROVAL_TEXT.txt` 和 `HOLD_TEXT.txt`；还记录 `other_mainline_*` 确认项。
  - `record_batch2.py BATCH ACTION CALL RESULT PURPOSE`：**元数据写死了执行者 Claude、same-family，Codex 用之前要改。**
  - `verify_calib02.py`、`tail_check2.py`：批次和父日志写死，换批次要改。
- 这些 Python 脚本的源码要保持 ASCII，中文放在运行时读取的 `.txt` 里。

## 7. 复审身份

Codex 审 Claude 的工作算 cross-family。Codex 执行或编写之后，gpt-6-astra（包括走 API）审它就是同家族；cross-family 要由 Claude 审。OpenAI API 累计约 $34.1，用户余额约 $77，每次发送前都要告诉用户文件、模型和估算费用。
