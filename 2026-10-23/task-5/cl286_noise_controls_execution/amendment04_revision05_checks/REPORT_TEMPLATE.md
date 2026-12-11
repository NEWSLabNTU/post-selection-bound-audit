# CL286 amendment 04 revision 05 回报

%%CONCLUSION%%

时间：%%TIME%%（Asia/Taipei）。本次是未冻结候选的真实 SSH 演练，不是正式预检；没有正式构建、发行或安装。生产四个 .py 与 config.json 保持输入 SHA。远端演练目录保留，没有执行目录清理。

## 1. 桌面安装器收尾

剩余测试通过 **97 / 97** 条断言：冲突 verifier 拒绝、错误钉住摘要拒绝，以及 revision03_runtime_root.py 主入口的 attach/continue 恢复。先前 251 条已完成断言和修订 02 的 4,825 条断言没有重跑。未运行其他桌面套件、构建器或核对器。

3 个指定链接案例从执行路径及构造代码移除，结果中记录未运行的原因：本机创建符号链接需要提升权限（前次 WinError 1314）。额外的未运行 release_root_link 探针也撤下；没有用 junction 替代。路径 guard 完全保留，等待审查方静态确认。

桌面剩余结果：`%%DESKTOP_RESULTS%%`，SHA-256 `%%DESKTOP_SHA%%`。97 条中包括局部控制器的零打开断言；Access.acquire tripwire、外部 subprocess 回应和远端不重开的拒绝仍由桌面 fixture 提供，**仅覆盖本地控制器**。本次服务器部分不使用这些替身。

发布程序仅增加以下两条规则，移除插入块后与 `bd4cb00c68a0db11c9e1e033f17f5bd53408d5730a819ab1a0c3b6c5215b9022` 的原字节完全相等，其他行和安装 guard 未改：

%%RULES%%

程序新 SHA-256：`%%PROCEDURE_SHA%%`。差异文件：`%%DIFF_PATH%%`，SHA-256 `%%DIFF_SHA%%`。

```diff
%%DIFF%%
```

## 2. 实际位置、身份及装配修正

- 本地物理任务根：`%%LOCAL_ROOT%%`。
- 实际控制器推导日志：`%%LOCAL_LOG%%`。
- 实际控制器推导 pending：`%%LOCAL_PENDING%%`。
- 远端工作根：`/home/thsxw/cl131/cl286_rehearsal241_01/`。
- 远端包：`/home/thsxw/cl131/cl286_rehearsal241_01/amendment04/`。
- 当前合成 freeze 身份 SHA：`%%FREEZE_SHA%%`；bindings SHA：`%%BINDINGS_SHA%%`。

先独立按控制器的 parent.parent 与 normcase/resolve 表达式推导，再记录本机 resolve 的实际结果；所有本地运行日志与 pending 都在给定 rehearsal241_01/site 中，没有指向正式位置。manifest 与一个明确标注非 tar 的占位文件只用于合成候选身份，未执行 release builder/verifier，没有产生签署发行。

仅演练配置改变 launch.work、desktop.ssh（透明优先级适配器）以及最后两份修订 04 依据的路径；两份依据的内容及 SHA 不变，放在远端演练目录内。生产配置没有修改。其余科研输入路径、阈值、预算、容量线、训练规则、四份生产源码均未替换。

真实 SSH 首条服务器命令是 nvidia-smi。使用 BatchMode=yes、公钥认证、严格主机键检查；没有 sudo，没有驱动/CUDA 改动，没有输入现有终端。透明适配器直接启动原生 OpenSSH，把远端命令前加 `exec ionice -c 3 nice -n 19`，真实 stdout/stderr/退出码透传；不模拟任何 RPC、远端状态、/proc、回执或拒绝逻辑。进程的实际 nice 与 I/O class 已由服务器再次读取为 19 / idle。适配器源码及每个自建 SSH 子进程 PID 记录均保留。

装配失败及修正均单独保留：

1. 首个通过 stdin 传参数的环境检查辅助命令超时，超时的具体阻塞点未单独定位；改为携带完整压缩参数的命令后核对成功，未改生产代码。
2. 初始一次性日志缺编号，控制器在远端启动前拒绝；加合成第 0 条后重试。
3. 初版透明适配器未正确转交 stdout；远端已被真实启动，本地因收到空 RPC 响应退出。修正为并行复制两个标准流，尝试 attach 原 ID，没有重启该远端进程。
4. 首个远端尝试在 a 检查发现两份新增依据仍指向未安装的生产 amendment04_authority。按 fixture 缺陷处理，把本机核对过的两份依据复制到隔离根并重绑合成身份；原身份在本机及远端 identity_history/initial 归档后再启动基线。
5. attach 的 282 字符路径失败。尝试同一物理目录的 Windows 长路径拼写，但候选代码的 resolve 消除了前缀，未解决。这一项没有通过改源码、注册表或迁移目录来绕过，详见第 4 节。

以上修正不把早先失败计为成功。所有远端源码 SHA、命令、启动 PID 与证据位置均保留。%%ENVIRONMENT%%

## 3. 服务器各运行与真实 /proc

%%RUNS%%

%%OWNERSHIP%%

%%GPU%%

与桌面结果的区别：桌面 97 条覆盖剩余安装行为和本地恢复，外部响应是替身；服务器实际执行了已核对候选、真实 SSH、真实分离进程和 /proc。装配错误、真实耗时、当前 Windows 深目录的接续失败及实际远端结果不能从桌面通过推导出来；服务器各项只按上面的原始证据判定。

## 4. 生产候选与环境边界中的实际缺陷

本机指定深目录下的接续失败发生在未改的 `cl286_controller.py:533,539` 和 `cl286_preflight.py:44,47`：controller_sessions 再加一次时间戳后，capacity 的 write_probe 路径长度为 **282**，原生 Python 3.9.13 抛 FileNotFoundError；对应目录已由候选创建。本机 `LongPathsEnabled=0`。给启动路径加 `\\?\` 后，现有 Path.resolve 又还原成普通路径，不能修复后续 I/O。该结果限定在本机和派发指定深目录，不声称所有部署位置均失败。

证据：`%%PATH_DEFECT%%`，SHA-256 `%%PATH_DEFECT_SHA%%`；原始 stderr 在索引中。attach 已实际失败；continue 共享同一接续目录与容量检查，尚未实测，不能记为通过。计划的 a/h 切断后接续依赖此路径，不能把再次启动重算当成接续。

最小后续建议：另经审查后，为本地证据文件 I/O 增加 Windows 长路径处理，同时保持规范日志身份和 pending 键的算法；或者由新派发明确授权更短的一次性根。**本次未实施这些变更**，也没有改 Windows 注册表。

%%OTHER_DEFECTS%%

## 5. 正式日志、pending 与 truth sentinel

正式日志只计算 SHA，没有读取供内容分析、修改或追加。

| 检查 | 开始 | 结束 | 结论 |
|---|---|---|---|
| 正式日志 SHA-256 | `%%LOG_BEFORE%%` | `%%LOG_AFTER%%` | 相同 |
| 真实 access_log_pending | 存在且为空 | %%PENDING_END%% | %%PENDING_RESULT%% |
| truth sentinel | 仅真实预检的 sentinel 计数 | %%SENTINEL%% | %%SENTINEL_RESULT%% |

%%BOUNDARIES%%

## 6. 未建立的结论

%%UNESTABLISHED%%

## 7. 前后摘要与证据索引

| 输入 | 开始 SHA-256 | 结束 SHA-256 |
|---|---|---|
%%INPUTS%%

| 证据文件 | SHA-256 |
|---|---|
%%ARTIFACTS%%
