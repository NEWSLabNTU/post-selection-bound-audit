# Schema-only 预检执行与影响报告

执行时间：2026-10-26 22:24（Asia/Shanghai）。远端命令退出码 0，约 4.4 秒完成；没有后台任务、GPU、解压、远端结果文件、nuPlan/project import、cache 初始化、业务表行查询或 future/label 读取。

## 结果

- 精确 DB 成功绑定到 hash-pinned registration：`development_v2_full`，不属于 confirmation 或 sealed20。
- DB 含 12 个普通表，无 view/virtual table；schema SHA-256 为 `592a7ce21897a837d3c3b70bd61e37c4c80278f260a1c3ccd53d30d1c3613832`。
- 完整 stdout 是合法的 `skillformer_nuplan_schema_only_probe_v2` JSON，所有约束字段与合同一致。

## 立即影响复查

- 文件系统：`ext4,rw,relatime`。
- DB 的 device、inode、size、mtime、ctime 前后完全一致；5 个登记 CSV 的元数据和 atime 均未变化。
- DB 的 atime 从 `1792741843` 更新为 `1793024424`。这是本次唯一观测到的文件元数据变化，符合事前披露的 `relatime` 风险。
- DB 前后都没有 `-journal`、`-wal`、`-shm`。
- page cache 没有事前 residency 基线，无法诚实量化本次新增页；schema 读取可能装入或刷新少量页。没有执行 drop-cache/fadvise 清理，因为无基线清理可能反而逐出另一主线正在使用的页。

结论：探针成功且没有内容/结构修改；对另一主线的可见影响限于一次 DB atime 更新，以及无法精确归因但预计很小的 page-cache 接触。后续不再读取服务器，回到本地实现阶段。
