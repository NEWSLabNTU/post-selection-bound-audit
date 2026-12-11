唯一总判定：PASS

范围：calib05 的 control-upload 和 batch-extract 第 1 次运行记录，以及 Codex 的释放判断。这是对 Codex 执行和同模型验收的跨模型核对，只说工程记录。不是科学结论，也不授权任何动作。两个动作的判定都是 PASS，所以动作一不用再另外补一份判定。

## BLOCKING

无。

## NON-BLOCKING

- **记录数相符不等于点集相符。** 205 条记录等于 `valid_anchors_provisional`。5 个已跑父日志都是数量相符，逐条比较还没做，veh-16 的排除原因仍未知。
- **服务器负载来源仍未查。** 门禁时 load1 6.4、7.1，I/O PSI 0.00。这不能确认也不能否定另一主线有没有动作，那一条的依据仍是用户本人的担保。
- **提取连接仍没有独立 outcome 记录。** 正常结束的依据是 driver 的成功路径、worker 退出码 0、外层 stderr 为空和回执。这是工具现有的局限。
- **五点 rchar 报告的算术没有逐项复核。** 我核对了它的 5 个输入点和本批的数字，没有运行它的脚本。它写明了尚未经过独立复审，也写明了不选模型，这些边界是对的。

## 核对结果

| 项 | 结果 |
|---|---|
| control-upload | returncode 0，0.781 秒，无传输错误，stderr 0 字节，`CONTROL_UPLOAD_COMPLETE files=3`；3 个回读 SHA 与本机 bundle 相同，mode 400，nlink 1 |
| driver summary | `COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED`，SHA `06bbaaf3…73aa`，`unclosed_running_parent` 为空，无重试和清理 |
| driver 用的 plan 和时钟 | 与批准的逐字节相同 |
| worker 输出 | READY 行正确，其后是一个 canonical 结果，与 `worker_result.json` 相同；外层 stderr 0 字节 |
| 回执 | SHA `73e0a439…ff71`，身份为 D0、`calib05-2021.09.10.15.00.33_veh-45`；control、stat、地图与请求相同 |
| 数字 | 205 条记录、164 条排除；`rchar` 976,240,287 B（54.97%），物理读 722,370,560 B（29.40%），输出 35,126,913 B（40.85%），RSS 848,708 KiB，墙钟 32.12 秒；都与 Codex 的汇报相同 |
| 网格 | 205 + 164 = 369，等于由探针原点算出的提取器网格 |
| 提取器 stderr | 17,918 字节 = 62 个白名单块 |
| 账本 | D0 revision 6，链校验通过；revision 5、6 只改这个父日志；3 个已验收，171 个未开始 |
| 开关 | calib05 全部关闭，policy SHA `1be6b45e…9745` |

## 释放判断

同意。v4 第 5 节的三项都满足。写这份核对时，calib05 目录里还没有 `RELEASE_RECORD.md`（calib03 有），要由执行者补上；是否已恢复批准行，以用户的说明为准，不能推测。

## 范围和未验证内容

- 只读本机保存的记录。没有连接服务器，没有打开数组，没有读排除文件内容，也没有运行 loader。
- 重算脚本和输出在同目录：`verify_calib05.py`、`verify_calib05_output.txt`，退出码 0，失败项为空。脚本读取了已保存的这个父日志的时间线字段，用于算网格。
- 没有看 supervisor 原件、提取器 stderr 原文、DB 的 sidecar 或 atime。
- 动作一的回读 SHA 是脚本比对后打印的固定值，没有另外连接复读；worker 启动时又比对过一次。

## 审查者身份

模型 Claude Opus 5.5（`claude-opus-5-5`），Anthropic 家族。执行和同模型验收是 Codex，所以这是 cross-family。**会话不是 fresh。** 这个会话写过交接文档，提出了 rchar 风险和先跑 calib05 的安排，也起草了用户的批准文字。这次只是证据核对，不是对工具的完整代码复审。
