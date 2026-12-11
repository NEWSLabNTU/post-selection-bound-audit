# A4 正式 raw 重跑 · Upload 最终批准文本

`a4_raw_bundle_20261107_v1` · ATTEMPT1 · `SF-OBS-BOUNDARY-20261026-v1` · 待 Claude 复审与用户明确批准。

| 绑定 | SHA-256 |
| --- | --- |
| [上传最终计划](UPLOAD_FINAL_V1.json) | `5c532db8978e3012f6ba5f154dc6de86c229125ad040c9f6f2f4a9b4063ba988` |
| [已审上传草案](../RAW_RERUN_V1/UPLOAD_DRAFT.json) | `0115ee2ded00dd457d8ae6cf02eef0fc9c4f11a2fff798499ab59c44090ebb62` |
| [Claude 交付复审 PASS](../CLAUDE_RAW_RERUN_DELIVERY_REVIEW_V1.md) | `4cce64457c4acf4382ff073885fef6661e5453c43e12a435d74970db9baf2333` |
| [预注册写入准备审计](../NONFINITE_PREREG_WRITE_PACKAGE_V1/WRITE_RECORD_V1/AUDIT_PREPARED.json) | `2d48dfb60e03a48c6c9e798db39e49c40664ae5b040fea6298495c2cf62ef2b6` |
| [预注册写入提交审计](../NONFINITE_PREREG_WRITE_PACKAGE_V1/WRITE_RECORD_V1/AUDIT_COMMITTED.json) | `4eef9b049ee1310e93b14dad05af01391a4bf8588ad12d59d7109f0a95f8d623` |
| [字段差分与绑定证据](UPLOAD_BINDING_V1.json) | `94f968d6395ba9341929511db6999e1dac659702da6ff9fc6d9d11a019ffb233` |

最终计划仅把 `/status` 从 `DRAFT` 改为 `READY_FOR_SEPARATE_USER_APPROVAL`，其余字节逐一相同。v14 计划校验通过。39 项静态文件只写入并在上传后逐项核验 SHA 的位置是 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/a4_raw_bundle_20261107_v1`。限额为 120 s 动作、60 s gate 余量、2 MiB 回包。包内预注册 SHA 为 `b321a1e4452d4c37160fe56ab17607cc62368e0ab1a423e277081961bf1171b6`。复审分类表中的「29 项与重放包逐字节相同」应为 28 项，本地按文件名和 SHA 核对的清单见绑定证据，最终计划仍是原草案的 39 项。

## 用户批准原文

批准之前，请用户本人在服务器执行一次只读进程检查，并根据输出确认 R1。

```sh
ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args
```

> I explicitly approve `a4_raw_bundle_20261107_v1` ATTEMPT1 for one upload under final plan SHA-256 `5c532db8978e3012f6ba5f154dc6de86c229125ad040c9f6f2f4a9b4063ba988`, bound to Claude delivery review SHA-256 `4cce64457c4acf4382ff073885fef6661e5453c43e12a435d74970db9baf2333`, preregistration prepared audit SHA-256 `2d48dfb60e03a48c6c9e798db39e49c40664ae5b040fea6298495c2cf62ef2b6`, and preregistration committed audit SHA-256 `4eef9b049ee1310e93b14dad05af01391a4bf8588ad12d59d7109f0a95f8d623`. Upload and verify only the 39 pinned files in the designated bundle root. Keep `read2-final-20261105-hold` in effect. No retry, no cleanup, no automatic reconnect.
>
> R1 — I ran the read-only `ps -u thsxw -o pid,ppid,sid,stat,etime,comm,args` before approving and confirm that the other mainline has no GPU job or idle waiter running and will have none throughout the upload window.

## 获批后的执行方式

保留用户原文。审批 JSON 绑定最终 plan SHA、本批准文本的 SHA，以及本批准包新复审回复的路径和 SHA。原交付复审与两份审计已由本批准文本和绑定证据固定。使用当时的 VPN、时钟、静默期、共存、唤醒和 K 互斥事实。R1 确认后，才将 `other_mainline_gpu_job_or_waiter_running_user_confirmed` 设为 `false`。

gate `a4_action_gate_v14.py`（SHA-256 `c106a1b83f0220e3efbb9431692ac447eea6a412e0766040980bbe87cd1f0c6a`）全锁 init 后 open。仅对下列上传 runner 命令申请 `require_escalated`，从 `D:\Codex\Skillformer` 运行一次。runner SHA-256 `59dfb5e92efaa7ae4a37dbf085954e437c375923e30eba3478e6d7764a3efaf1`。

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -I -B 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261107_RAW_REPLAY_DIAG_V1\a4_action_runner_v14.py' --policy 'D:\Codex\Skillformer\aris-handoff\config\execution_policy.json' --plan 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261107_RAW_REPLAY_DIAG_V1\RAW_RERUN_UPLOAD_BINDING_V1\UPLOAD_FINAL_V1.json' --plan-sha256 5c532db8978e3012f6ba5f154dc6de86c229125ad040c9f6f2f4a9b4063ba988
```

方法记录保存准确命令、提权结果、调用次数和 runner 结果，并保留 `A4_ACTIONS/a4_raw_bundle_20261107_v1/ATTEMPT1/METHOD.json` 及双侧时间。runner 返回后先 close，再核验回包和逐项 SHA，最后 record-result。仅 39 项全部匹配才登记 PASS。失败时保留现场与 hold，由用户决定。用户明确批准前，本包只做本地核验。

## 上传 PASS 后定稿的事项

- **N18。** Readback 最终计划的允许限额变更是 `/limits/action_seconds` 从 120 改为 **300 s**。这项变更单列，其余限额和读取范围沿用草案，64 MiB 封套继续适用。按现有公式派生的 SSH transport 为 611 s，runner wall 为 656 s。最终计划绑定实际登记的 launch plan，批准原文绑定该次 launch 的 marker。
- **N19。** Launch 定稿以计划启动时刻为基准，任务投影有效期预留约 11 小时，并核对完整训练和 gate 余量。v14 用 36,575 s 的 launch `local_hard`，再加 `M = ceil(RTT 秒) + 330` 的审批余量。用当时有效的时钟证据确定当地审批截止 `E`、服务器审批截止 `S` 和服务器投影截止 `P`，并满足 `P ≤ S − M`。允许 open 的严格上界取 `E − 36,575 s − M` 与 `P − (S − E) − 36,575 s` 的较早者。最终批准文本会写明以台北时间表示的具体最晚 open 时刻，留出握手操作时间，runner 启动前复核同一窗口。
- 两份最终计划均在 upload **已登记 PASS** 后准备，各自仍需独立复审及用户批准。本次批准文本只覆盖 upload。

请 Claude 复核单字段差分、两份预注册审计、唯一 runner 命令和 N18/N19 的定稿规则。建议回复文件为 `CLAUDE_RAW_RERUN_UPLOAD_APPROVAL_REVIEW_V1.md`，独立行写 `VERDICT: PASS` 或 `VERDICT: BLOCK`，并记录审查者身份、模型家族及是否 fresh。
