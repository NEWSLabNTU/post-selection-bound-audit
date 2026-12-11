# CL948 WOMD evaluation access log entry count

Tier 1 - A read-only account of one log for the reader-release decision. The count can be repeated on the same bytes.

Action: none

The forwarded CL948 dispatch and adjacent PASS receipt bind this read-only task. [C01][C02]

## 1. Observed file

- File `T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md`. SHA-256 in two consecutive hexadecimal halves, `6b5973923644a1e9d58ac20316e3c428` and `e2c68ed6663658e677e679fff987a27a`. [N02]
- At the metadata read on 2026-12-05 at 01:50:01.868039 +08:00, the file was 5,554 bytes and had 57 LF-terminated lines, including blank lines. Its observed filesystem modification time was 2026-12-03 at 11:34:17.967712 +08:00. [N02]

## 2. Entry count

The log has **four activity entries**, each introduced by a level-two heading and followed by one contiguous block of explanatory text and event records. The four entries contain 12 JSONL events that form six start/end pairs. The opening status table also has two STOP rows. Including those rows yields **six top-level records**, four activity entries and two status records. [N02]

## 3. Activity entry details in file order

The timestamps use the log's `+08:00` offset. “Unstated” indicates a field the entry leaves unspecified. [N02]

| Heading as written | Date and time in the log | Session or program as recorded | Model line and seed | Stated purpose |
| --- | --- | --- | --- | --- |
| **241 A2–A4** | `2026-11-17T23:48:20.391114+08:00` to `2026-11-17T23:50:34.829202+08:00` (PID 1397310).<br>`2026-11-17T23:50:42.023572+08:00` to `2026-11-17T23:50:53.737948+08:00` (PID 1873270).<br>`2026-11-18T00:01:50.617525+08:00` to `2026-11-18T00:27:44.502308+08:00` (PID 3062354). | The heading names `241 A2–A4`. The prose describes `窗口生成`, `抽查` and `原生快取`. The event pairs identify the three PIDs. The separate conversion and readback mentioned in the prose have no timestamp or PID in this entry. | Model line and seed unstated. | Each pair says “生成输入；反序列化后立即清除未来帧”. The prose adds “評估分片轉換另轉存並回讀 5,867 個完整場景。” |
| **241 CL722 Supplement 06 WOMD MTR 評估輸入建置** | `2026-11-30T00:14:20.893529+08:00` to `2026-11-30T00:22:47.870398+08:00`. | `CL722 Supplement 06` in the heading, PID 2095355 in the event pair. | WOMD MTR. Seed unstated. | “生成 MTR 評估輸入；反序列化後立即清除未來幀；不寫入評估未來欄位” |
| **NDPNet / DenseTNT native history and map preparation on 241** | `2026-12-03T11:07:54.347963+08:00` to `2026-12-03T11:09:13.706426+08:00`. | The heading and purpose identify “native history and map preparation” and “history-only native projection”. Session ID, executable name and PID unstated. | NDPNet / DenseTNT. Seed unstated. | “build, not a read; history-only native projection” |
| **NDPNet / DenseTNT native history and map streamed rebuild on 241** | `2026-12-03T11:29:14.357819+08:00` to `2026-12-03T11:31:49.120693+08:00`. | The heading and purpose identify “native history and map streamed rebuild” and “history-only native projection”. Session ID, executable name and PID unstated. | NDPNet / DenseTNT. Seed unstated. | “build, not a read; history-only native projection” |

The two opening STOP rows precede those entries in file order. Both leave date, time, model line, seed and reader program unstated. The log names STOP 01 and STOP 02 and says “STOP 01、02 當時未連線至 241。” [N02]

1. **STOP 01，於本機源碼審讀後停止**. The row records a stop after local source review.
2. **STOP 02，補充 01 於本機源碼審讀後停止**. The row records a stop after local source review under supplement 01.

## 4. Classification from the log's words

| Record in file order | Class | Wording supporting the classification |
| --- | --- | --- |
| STOP 01 | **(b) Bookkeeping** | “於本機源碼審讀後停止”. The row records zero input-process starts, zero scene-file deserializations and zero scenes read. |
| STOP 02 | **(b) Bookkeeping** | “補充 01 於本機源碼審讀後停止”. The same three counts are zero. |
| 241 A2–A4 | **(b) Input build and conversion** | “生成输入；反序列化后立即清除未来帧”. The prose records full-scene conversion and readback, and the log's opening accounting states “評分取用 0 次｜依 CL250 第 3 節定義取用未來真值 0 次”. |
| 241 CL722 Supplement 06 WOMD MTR 評估輸入建置 | **(b) Input build** | “此次作業記為建置輸入（build, not a read）” and “不寫入評估未來欄位”. |
| NDPNet / DenseTNT native history and map preparation on 241 | **(b) Input build** | “Build, not a read.” and “history-only native projection”. |
| NDPNet / DenseTNT native history and map streamed rebuild on 241 | **(b) Input rebuild** | “Build, not a read.” and “history-only native projection”. |

The classification uses the log's own accounting of scoring and future-label access. The log separately records deserialization and full-scene conversion readback. [N02]

## 5. AutoBot and the freeze cutoff

The observed log contains **zero class (a) entries** and **zero class (c) entries**. It records zero class (a) entries concerning AutoBot on WOMD and zero class (a) entries dated on or before the addendum 05 freeze at 2026-12-04 at 22:09 +08:00. All 12 timestamped events precede the cutoff and belong to the four class (b) activity entries. The STOP rows are undated. These are statements about this log snapshot. [C01][N02]

## 6. Irregularities and limits of the record

- The 12 event timestamps are in ascending file order. The two opening STOP rows and the separate A2–A4 conversion and readback sentence have no timestamps, so their chronological positions cannot be established from the record. [N02]
- The four activity headings carry no sequential entry numbers. `A2–A4` and `Supplement 06` appear as work identifiers. The opening table labels its two rows `STOP 01` and `STOP 02`. [N02]
- The file-level modification timestamp is later than the final event timestamp. The file contains no per-entry revision history, so that timestamp cannot establish whether a written entry was edited. The log was read without modification. [N02]

```claims
C01 | sha | cl948_keyan2_dispatch_access_log_entries/DISPATCH_CL948_ACCESS_LOG_ENTRY_COUNT.md | 02815e5a74b86f0abe21c7767ee1312b54c1d20292f1553a02409194fbac5089
C02 | sha | cl948_keyan2_dispatch_access_log_entries/CLAIMS_DISPATCH_CL948_ACCESS_LOG_ENTRY_COUNT.txt | 3e1f8abaff177153cc8e602cac54bbd0558d1ea9f1bd8a4a3fe052cbc1b2d6be
N02 | nocode | Direct readback and manual interpretation of the single authorized log. CL948 section 3 expressly excludes that log path from claims resolution.
```
