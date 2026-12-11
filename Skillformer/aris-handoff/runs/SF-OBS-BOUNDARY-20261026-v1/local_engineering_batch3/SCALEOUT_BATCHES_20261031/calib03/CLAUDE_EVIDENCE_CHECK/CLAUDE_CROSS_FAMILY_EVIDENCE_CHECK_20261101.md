唯一总判定：PASS

范围：calib03 的 control-upload 和 batch-extract 第 1 次运行记录，以及 Codex 的释放判断。这是对 Codex 执行和同模型验收的跨模型核对，只说工程记录。不是科学结论，也不授权任何动作。

## BLOCKING

无。

## NON-BLOCKING

- **记录数相符不等于点集相符。** 这个父日志有 58 条记录，等于 `valid_anchors_provisional`。到目前为止 4 个已跑父日志都是数量相符，其中 veh-16 的排除原因仍未知。逐条比较还没做。
- **服务器负载来源仍未查。** 门禁时 load1 6.59、6.80，I/O PSI 约 0.06/0.05，都在门槛内。这不能确认也不能否定另一主线有没有动作，那一条的依据仍是用户本人的担保。
- **物理读盘不能外推。** 这次 676,454,400 B，明显大于 DB 加地图的约 209 MB，而 calib02 只有 118–145 MB。这符合缓存差异的解释，但没有查证。
- **提取连接仍没有独立 outcome 记录。** 它正常结束的依据是 driver 的成功路径（`formal_scaleout_driver_v11.py` 第 782–790 行）、worker 退出码 0、外层 stderr 为空和回执。这是工具现有的局限，复审 138 已列出。

## 核对结果

| 项 | 结果 |
|---|---|
| control-upload | returncode 0，0.844 秒，无传输错误，stderr 0 字节，`CONTROL_UPLOAD_COMPLETE files=3`；3 个回读 SHA 与本机 bundle 相同，mode 400，nlink 1 |
| driver summary | `COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED`，SHA `20eb843f…4cc7`，`unclosed_running_parent` 为空，无重试和清理 |
| driver 用的 plan 和时钟 | 与批准的逐字节相同 |
| worker 输出 | READY 行正确，其后是一个 canonical 结果，与 `worker_result.json` 相同；外层 stderr 0 字节 |
| 回执 | SHA `edd9ab22…05cd`，身份为 D0、`calib03-2021.09.30.20.55.20_veh-44`，与 stdout 里的 base64 相同；control、stat、地图与请求相同 |
| 数字 | 58 条记录、123 条排除；`rchar` 21.18%，物理读 28.70%，输出 23.16%，RSS 803,060 KiB，墙钟 22.82 秒；都与 Codex 的汇报相同 |
| 网格 | 58 + 123 = 181。由探针原点算出的提取器网格也是 181，最后一个点离最后一帧 4.95 秒，这个父日志没有多出的尾部点 |
| 提取器 stderr | 4,046 字节 = 14 个白名单块，whitelist SHA 是 worker 的 |
| 账本 | D0 revision 4，链校验通过；revision 3、4 只改这个父日志，依次到 RUNNING、ENGINEERING_ACCEPTED；2 个已验收，172 个未开始 |
| 开关 | calib03 全部关闭，`execution_forbidden=true`，policy SHA `a7266f34…bfa9` |

## 释放判断

同意。v4 第 5 节的三项都满足：两条 SSH 正常结束（第二条的依据见上面的局限），唯一已启动的父日志有通过检查的回执，没有未收尾的父日志。释放记录没有替用户写“已恢复批准行”，只记执行者发出了通知，这是正确的。

## 范围和未验证内容

- 只读本机保存的记录。没有连接服务器，没有打开数组，没有读排除文件内容，也没有运行 loader。
- 重算脚本和输出在同目录：`verify_calib03.py`、`verify_calib03_output.txt`。退出码 0，失败项为空。脚本从本机读取了已保存的 `timeline_full_run01` 里这个父日志的时间线字段，用于算网格。
- 没有看 supervisor 原件、提取器 stderr 原文、DB 的 sidecar 或 atime。回执里的结论是服务器上的工具生成的，这里只核对了它与本机记录一致。
- 动作一的回读 SHA 是脚本比对后打印的固定值，没有另外连接复读；worker 启动时又比对过一次，回执里的 control SHA 也相符。

## 审查者身份

模型 Claude Opus 5.5（`claude-opus-5-5`），Anthropic 家族。执行和同模型验收是 Codex，所以这是 cross-family。**会话不是 fresh。** 这个会话写过交接文档，也起草了用户的批准文字。这次也只是证据核对，不是对工具的完整代码复审。
