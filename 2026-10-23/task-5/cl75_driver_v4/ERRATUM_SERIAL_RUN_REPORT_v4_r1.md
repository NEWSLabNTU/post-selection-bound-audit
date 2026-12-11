# 勘误 r1：`SERIAL_RUN_REPORT_v4.md` 第 73 行（FILTER_SILENT 769 项的描述）

状态：勘误附件，**只新增，原件不改**。依据：CL v0.84 提示 P2 与用户裁定，在 CL v0.84 本地任务中写成。原报告、历史类别名与驱动代码都保持不变。

## 被勘误的原文

`T5\cl75_driver_v4\SERIAL_RUN_REPORT_v4.md`（`f283ea1c97807757bdb15de85c80415e7c7860d8fea8e6889fc9dd2be388566c`）第 73 行：

> - `FILTER_SILENT` 的 769 项：场景里有其他记录，native.log 中没有该场景的警告。

## 勘误正文（按用户裁定）

769 个 FILTER_SILENT 场景均未命中驱动用于该分类的两种异常模式（`serial_driver.py` 第 467–468 行）；其中 699 个场景在全文日志中有 `object type … not selected` 行，共 14,689 行。原文第 73 行"没有该场景的警告"表述过宽。FILTER_SILENT 是相对于该分类器检索模式的类别名，不表示日志完全无输出；历史类别名保留。

## 绑定

完整 SHA 先从 CL82 报告中核出，再由执行方在本机实算，两者一致。

| 对象 | 路径 | 完整 SHA-256 | 来源记录 |
|---|---|---|---|
| 原报告 | `T5\cl75_driver_v4\SERIAL_RUN_REPORT_v4.md` | `f283ea1c97807757bdb15de85c80415e7c7860d8fea8e6889fc9dd2be388566c` | `cl81_dev_v1\DEV_V1_P1_DRAFT.md` 第 14 行 |
| native.log（dev-v1） | 服务器 `/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/dev-v1-autobot-full/native.log`；本地副本 `T5\cl82_dev_v1_evidence\evidence\R1\attempt_01\native.log.server_copy` | `8c622822d41d997b367de68e3a30ab25949d60b0ded3780d5852423ba517d14d` | `CL82_REPORT.md` §6.3 第 198 行、§8 第 336 行 |
| R1 证据 | `T5\cl82_dev_v1_evidence\R1_NATIVE_LOG_EVIDENCE.json` | `6511b82c86f9979d85b3ba026f544769316d41d7b27088210fdfb4ff57d63f2d` | `CL82_REPORT.md` §8 第 332 行 |
| 驱动版本 | `T5\cl75_driver_v4\serial_driver.py` | `567968a686765a4173adb3b8790b2ba998790c137edfbf161379917ecbcdfdd4` | v4 配置 `code_sha256.serial_driver.py`（`0fb017ff…`） |
| CL82 报告 | `T5\cl82_dev_v1_evidence\CL82_REPORT.md` | `3d4675ab972272ac3e14f8a01e8da6b619fe47d6aec06398ca6dbab7ef5be656` | CL v0.84 提示依据 |
| dev-v1 回执（769 项名单） | `T5\cl75_driver_v4\stage_c\evidence\receipt_reads\dev-v1_BATCH_RECEIPT.json` | `49df3b1b7524ad418624112f489a2c769bd02fa62bb2ff74f6f355339ff48eb6` | HANDOFF `stop.receipt_sha256` |

驱动第 467–468 行原文（核对时逐字比对）：

```
        exc = [l for l in native_log if l.startswith('Warning: ') and l.endswith(' in ' + name)]
        noc = [l for l in native_log if re.fullmatch(r'Warning: no center objects at time step \d+, scene_id=%s' % re.escape(sid), l)]
```

## 执行方复核（本地，独立计数）

- 脚本：`T5\cl84_r14_r2\tools\erratum_counts.py`（`3ea45bee9bce2f10ecc24c28653697621a61f91abf9932b1a8f6f15d47ed141d`）。
- 输出：`T5\cl84_r14_r2\evidence\ERRATUM_COUNTS.json`（`89eb6a65a1bc6ef2e72848052879353a2784df109b7e9f3042bbe562ac011ace`）。
- 读法与驱动第 424 行相同：`utf-8`、`errors='replace'`、`splitlines()`。

| 项 | 结果 |
|---|---|
| 回执中 FILTER_SILENT 项数 | 769 |
| 第 467 行模式命中（合计 / 命中场景） | 0 / 0 |
| 第 468 行模式命中（合计 / 命中场景） | 0 / 0 |
| 有任何引用行（含 scene_id 或 export_name）的场景 | 699 |
| 引用行合计 | 14,689 |
| 引用行类型 | `Warning: object type in data is not a selected type for scene_id=<sid>`：14,689（无其他类型） |
| 与 CL82 R1 JSON `filter_silent_769` 比较 | 699 / 14,689 相同；逐场景计数相同 |

本勘误只修正措辞。它不改变分类结果，不改变 769 项的处理状态，也不构成过滤确认或缺失接受。
