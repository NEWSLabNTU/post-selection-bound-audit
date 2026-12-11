# 阶段 B 第 4 批（4/4）执行与影响报告

执行时间：2026-10-28 10:01（Asia/Shanghai）。依据：用户对 `TIMELINE_FULL_CONTRACT.md` 第 8 节第 4 批命令的单次批准，记录在 `config/execution_policy_20261028_100056.json`。执行后服务器动作已重新上锁（`config/execution_policy_20261028_100254.json`）。

## 执行

- 命令按合同原文执行一次，没有重试；执行前核对了命令哈希与 policy 记录一致；退出码 0。本地墙钟 81 s，探针自测 79.4 s。
- stdout 712,640 字节，SHA-256 `b4ef3c41…`；stderr 为空。
- 没有启动后台任务，没有使用 GPU，没有在服务器上写结果文件，执行后也没有额外的服务器检查。

## 本地验收

带哈希门禁的校验命令（`--expected-stage full --expected-batch 4/4`，4096 MiB / 600 s / 50 ms）返回 **VALID**，问题为空。

## 结果（工程证据，不是研究结果）

- **规模：** 122 条 recording（储备池 91 条，V0 31 条）；1,149 个分片，盘上 117.1 GB；5,480,157 帧。
- **元数据：** 122/122 条按修订后的规则核验通过。location 写法：boston: us-ma-boston（28 条）；las_vegas: las_vegas（39 条）；pittsburgh: us-pa-pittsburgh-hazelwood（23 条）；singapore: sg-one-north（32 条）。
- **时间线：**
  - 122/122 条的段数等于分片数。
  - 每条都能建立网格。
  - 64,310 个网格点中有 53,598 个有效（83.3%）。按池分：储备池 36,852 个，V0 16,746 个。
  - 这些都是暂定计数。
  - 有效 anchor 最少的一条是 `2021.09.30.20.55.20_veh-44`，有 58 个。

## 预算核对

| | 估计 | 实测 | 暂停阈值 | 硬上限 |
|---|---|---|---|---|
| 分片 | 约 1,200 | 1,149 | — | — |
| 读盘 | 约 1.4 GiB | 1.08 GiB | 2.8 GiB | 4 GiB |
| 探针耗时 | 100–180 s | 79.4 s | 360 s | 600 s |

没有触发暂停阈值。rchar 为 0.80 GiB。

## 影响

- **atime：** 1,149 个被打开的 DB 的 atime 有更新。
- **文件身份：** 没有变化，否则探针会以退出码 2 中止。
- **写入：** `write_bytes` 为 0，`wchar` 为 0。
- **page cache：** 约 1.1 GiB 的相关页，以及可能被预读带入的相邻页，进入了内核缓存；没有执行 drop。
- **其他：** 留下一次普通 SSH 登录记录。

## 下一步

四批都已执行。本地覆盖检查（`--coverage 4`）已经运行，结果 VALID：489 条 recording 恰好各出现一次，阶段 B 证据完整。汇总见 `timeline_full_stage_b_summary_20261028_100327.json` 和 `TIMELINE_FULL_STAGE_B_SUMMARY.md`。
