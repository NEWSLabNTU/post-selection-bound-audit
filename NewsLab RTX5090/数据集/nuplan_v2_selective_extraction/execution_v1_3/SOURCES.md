# 本次执行修订的依据与来源摘录

记录时间：2026-10-21T14:48:43+08:00（Asia/Shanghai）。外部来源本轮均匿名只读访问；下列为保存的短摘录/关键字段，文件纳入最终 SHA256 清单。这里不宣称保存了完整网页。

| 来源与类型 | 访问日期/时间 | 摘录或关键字段 | 支持哪项修订 |
| --- | --- | --- | --- |
| [Python 3.10 zipfile 官方文档](https://docs.python.org/3.10/library/zipfile.html) | 2026-10-21 14:46–14:49 +08:00 | ZipInfo、infolist、ZipFile.open、ZIP64；文档说明路径和成员操作，不替执行方建立本任务白名单 | 用精确成员对象流式读取，另做路径/属性/白名单核验；测试 1–5/23–28 |
| [Python 3.10 fcntl 官方文档](https://docs.python.org/3.10/library/fcntl.html) | 同上 | flock(fd, operation)、LOCK_EX、LOCK_NB；“LOCK_NB can be bitwise ORed” | 内核锁与非阻塞冲突失败；测试 11/12 |
| [Python 3.10 os 官方文档](https://docs.python.org/3.10/library/os.html) | 同上 | dir_fd、follow_symlinks、O_NOFOLLOW、fsync；接口可用性依平台而定 | fd-relative/不跟链接与落盘，不能假定目标服务器所有接口已可用 |
| [Linux man-pages rename(2)](https://man7.org/linux/man-pages/man2/rename.2.html) | 同上 | RENAME_NOREPLACE：“Don't overwrite newpath of the rename. Return an error if newpath already exists.” | 普通 rename 可覆盖；使用 NOREPLACE 并在实际挂载做探针，不静默降级 |

在线 Python 文档当前显示 3.10.22；实际验收环境是 3.10.12，不能混称版本，也没有安装/升级环境。API 文档解释设计选择；本次记录的实际测试才是代码行为证据。

本地一手依据：冻结研究 v1.2 协议、统计登记、split v2 的 SHA256SUMS 明确条目、EXPECTED_ARCHIVES_V1.csv 与 EXPECTED_ALLOWLIST_SUMMARY_V1.csv；审计所据旧复核为 `冻结实验协议与数据边界/review_2026-10-21_v1_2/REVIEW_REPORT.md`。这些输入分别由原索引/本次 manifest 绑定，未重算或重写数据切分。

工程实现是按本项目授权边界组合标准文件系统原语，不是新科研方法，也不能作为论文原创贡献。4 TB、单流、60 秒/10 pp/3 次、6887 成员与停止点均沿用已批执行条件，不根据合成测试效果重新选择。
