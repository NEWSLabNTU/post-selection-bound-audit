# CL107 正式运行 v3：第 3 次状态读取报告（2026-11-09）

## 结果

一次 SSH，**exit 255，连接超时，什么都没有读到。**

- 本机时间 2026-11-09 11:29:11 → 11:29:26（+08:00），共 15 s，等于 `ConnectTimeout=15`。
- stderr 原文：`ssh: connect to host 10.4.42.243 port 22: Connection timed out`
- stdout 0 字节，0 行，`remote_completion_unknown: true`。
- 按规则：不重试，不重连，不做任何远端动作。job 状态未知（`NOT_KNOWN`），这次读取不说明 job 的任何情况。
- 发 SSH 前本机列示干净（`problems: []`），VPN NEWSLAB442 已连接、路由走 VPN。超时原因本机无法判断。

用户要求的 7 项（epoch/step 与吞吐、学习率 10→11 与 20→21、checkpoint 与 SHA 链、loss、stderr、/proc 对比、exposure 尾部）这次都没有数据，无法报告。

## stdin 与 payload

- 批准的 stdin：`712f71424641fa21f252ab69ea25439bf002527afacfe9e7174f5a63fed3d386`；发前现算的值与之相同。
- 工具：runner `run_formal_v3_status.py` `00f54b8c…`，远端 `remote_formal_v3_status.py` `25b2a729…`，公共 runner `651a0137…`。
- 与第 2 次 payload 逐字段比较：只有 `read_no` 不同（2 → 3）。
- payload 原文：

```json
{"account":"thsxw","caps":{"file":16777216,"total":100663296},"deploy_dir":"/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3","gate":"formal_status","hash_only_names":["sample_manifest.jsonl"],"hostname":"newslab-server243","job_files":["job.json","job_started.json","rows.jsonl","stderr.txt","terminal.json"],"ledger_pid":2830719,"log_ids":["formal-s20261006-v3"],"proc_gap_s":30,"python":"/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python","read_no":3,"record_names":["reservation.json","RUN_LINEAGE.jsonl","run_record.json","run_events.jsonl","run_end_record.json","step_log_rank0.jsonl","exposure_rank0.jsonl","budget_log.jsonl","coverage.json","verification_records.jsonl","timing_rank0.jsonl"],"remote_script_sha256":"25b2a729cc298bfd064a8d2fc22647b4b18366de9e23c8b0c66495b9ad1bb3d9","run_ids":["formal-s20261006-v3"],"tool_version":"cl-v0.98","write_domain":"/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3"}
```

## 勘误（第 2 次读取报告结尾）

第 2 次读取报告结尾写道：「如果工具不改，第 3 次读取的 stdin 是 `fb8970182b23055560c8f36052846c12f261affb67c33bf4049b6f70bb72262c`」。**这个值是错的。** 它是在远端脚本加入 manifest 哈希与 /proc 采样之前，用旧 runner（`60525def…`，远端 `4f57d5d4…`）算出的；改动后没有重算。按第 2 次读取实际使用的工具（runner `00f54b8c…`，远端 `25b2a729…`），第 3 次读取的 stdin 是 `712f71424641fa21f252ab69ea25439bf002527afacfe9e7174f5a63fed3d386`。第 2 次读取本身用的是现算的 `fd3e4540…`，不受影响。原报告不改，以本勘误为准。

## 证据（`evidence\formal\status_read_03\attempt_01\`）

| 文件 | SHA-256 |
|---|---|
| stdout.jsonl（空） | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| stderr.txt | `a7e3f963c6712096600c005e8e61ab8bf9f30a5d809ed574782a8f3687fcf2cd` |
| stdin.sha256 | `997cc14f722a10017f6cb9710a1d9e94b4fef751e7f12949968082b8a2d89e82` |
| PAYLOAD.json | `451015616c5262abdc2488e68a4cc029709a736ca7bb05b53fc3c27d313c30e4` |
| attempt.json | `96f3601545ca1710bc44feb890aee01aa734bfda1a3a27766ede52f36d9b1595` |
| SSH_EXIT.json | `ce1610092a592cd7c5818a2a2c504b9485dbd91136118789a8b8a0efea0d7caf` |
| FORMAL_JUDGEMENT.json | `d7ae2251b20d2cb3f73a63348e400398d7f83e58994c4b9cf6322f0302411ab2` |
| files/FILE_NAME_MAP.json | `ca3d163bab055381827226140568f3bef7eaac187cebd76878e0b63e9e442356` |

## 下一次

`status_read_03` 已有 attempt_01，runner 第 1 步会拒绝再用 N=3。下一次读取要用 N=4（批准行「第 4 次状态读取」，stdin 另算），需另批。
