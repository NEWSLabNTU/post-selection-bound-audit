# CL286 amendment 04 revision 04 回报：按派发停下，未完成验收

时间：%%TIME%%（Asia/Taipei）。状态：**STOPPED — Windows 链接创建权限不足**。

任务书 SHA-256：`9fac0222960aaf19049abe3d85e0680cde82f66f4bc629a121884b1143377f81`。指定确认文件及全部输入摘要均先核对通过。

本机执行 `Path.symlink_to` 创建要求的悬空文件链接时返回 `OSError: [WinError 1314] 客户端没有所需的特权`。派发 Item 4 明确要求：

> If this machine cannot create links without elevation, stop and report rather than skip the case.

因此在该异常后停止实现和测试，没有提升权限、改用其他链接形式、跳过链接案例或继续执行后续测试。已完成的内容是候选修改及部分隔离证据，**不宣称 findings 22–24 已全部验收，不批准安装或冻结**。本次没有正式构建、冻结、发行、安装或部署，没有连接服务器。

## 1. 修改范围与输入摘要

七个受保护文件逐项前后相同：

| 文件（相对任务根） | 修改前 SHA-256 | 修改后 SHA-256 | 结果 |
|---|---|---|---|
%%PROTECTED%%

其余输入和允许修改项：

| 文件（相对 task-5） | 修改前 SHA-256 | 修改后 SHA-256 |
|---|---|---|
%%OTHER_INPUTS%%

`amendment04/` 原有 66 个文件中，仅 `tests/revision03_runtime_root.py` 改动，唯一新增文件为 `tests/revision04_install.py`；其他 65 个文件均逐项摘要相同。前后库存和范围证据见 `%%SCOPE_PATH%%`。其他新增辅助与证据文件均在 `amendment04_revision04_checks/`，所有测试产物均在 `amendment04_work/revision04_fixture/`。本回报为派发明确要求的输出。

## 2. 发布程序候选修改

文件：`%%PROCEDURE_PATH%%`。
新 SHA-256：`%%PROCEDURE_SHA%%`。

原第 1–47 行（含换行字节）以及从“后续部署核对”开始的全部内容均逐字节相同；只替换“运行位置与安装”节。完整差异基于输入 `aaa43da937cb4cefaad0a7f60946d3dab4e65b83a2490a845fa70530ee5561d6`，保存在 `%%DIFF_PATH%%`，SHA-256 `%%DIFF_SHA%%`。

候选程序实现：先核对全部输入，持久保存原状态清单，再暂存和核对完整新内容；暂存成功后才发布持久 JOURNAL，随后逐目标替换，rename 前后分别写 intent 与结果。若在暂存期间中断而 JOURNAL 尚不存在，恢复程序依据预先同步的 ORIGINAL_STATE，先确认生产目标未动，再建立恢复日志；不会颠倒“暂存成功后才开始生产 rename”的顺序。恢复保留已放入的新内容、恢复原件并核对六目标，处理自己在 rename 后而日志更新前再次中断的情况。

保留 verifier 先核对固定摘要，复制暂存后移到 release_tools；文档给出安装后核对命令及后续构建工具归档根。路径检查逐个 lstat 词法组件，在 resolve 前拒绝重解析项，并检查规范根、包含关系和 pending 排除。**链接拒绝逻辑已有候选实现，但本机权限阻止了指定实测，不能称其通过。**

新增节全文：

---

%%SECTION%%

---

完整差异：

```diff
%%DIFF%%
```

## 3. 测试、结果和未完成项

运行命令（共三次尝试；没有运行已有继承套件、builder 或 verifier）：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -B '%%TEST_PATH%%'
```

测试 SHA-256：`%%TEST_SHA%%`。允许修改的 runtime 测试 SHA-256：`%%RUNTIME_SHA%%`。

| 尝试 | 完成断言 | 通过 / 未通过 | 停止原因 | 证据 |
|---|---:|---|---|---|
%%ATTEMPTS%%

最终 `results.json` 的 `passed` 为 **false**：251 条已经完成的断言全部通过，但其后发生链接创建权限异常。这不是全套通过。最终结果：`%%RESULT_PATH%%`，SHA-256 `%%RESULT_SHA%%`。每个子进程的输入、程序摘要、标准输出、错误输出、退出码及故障到达记录保留在对应 `operation_*` 目录。

最终尝试完成了：正常安装；普通根文件原先缺失；首次 rename 后、第三次 rename 后、首个暂存目标移入后但日志更新前、暂存复制写到一半时中断；各次恢复六目标、再次恢复不改任何任务/历史文件或成员；四个安装中断分别恢复后使用新 ID 安装成功；恢复自己在保存新目标后、移回原件后再次中断并接续成功。每个已完成情景/阶段分别核对 pending 与一次性日志字节相同。安装后核对命令参数与原安装前命令逐项比较，不执行核对器。

未完成的要求：悬空文件链接的拒绝；供应根链接的拒绝；供应根祖先链接的拒绝。异常发生在构造第一个链接时，尚未进入该案例的安装程序，因此没有“链接案例通过”证据。代码中安排在其后的发行根链接、冲突 verifier、错误钉住摘要，以及更新后的 runtime 恢复主入口也未执行。没有把这些标记为 PASS。

前两次尝试的处理：第一次发现 Windows 对只读文件描述符执行 fsync 返回 `EBADF`，将暂存副本同步时的打开模式改为 `r+b`；第二次长隔离路径触及本机路径长度限制，将测试内部 site/task 名缩短为 `s/t`。这两项修改之后才进行了第三次尝试。失败证据在 fixture 内归档，未删除。遇到明确要求停止的 WinError 1314 后没有再修改或重跑。

### 替换范围与零打开结论（finding 25）

安装测试直接从程序文本提取两个 marked Python 程序；唯一文本参数化是将 `CANONICAL_TASK` 常量替换为一次性规范根，并传入合成路径与摘要。测试通过包装 Path.rename，在实际 rename 完成、后续日志尚未更新时终止子进程；复制故障写出半段字节并 flush/fsync 后终止。恢复程序本身未替换，正常运行与恢复逻辑来自文档原文。合成 metadata/tar 占位内容不构成正式发行，核对器文件只复制和计算摘要，未执行。

`revision03_runtime_root.py` 的说明已纠正：它把 `cl286_runtime.Access.acquire` 替换成计数并立即失败的 tripwire；把 `subprocess.run` 换成纯元数据响应；把 `subprocess.Popen` 换成禁止真实外部子进程的失败函数；continue 的远端“不重开不确定 A1”拒绝由 fixture 提供，并非执行真实远端判断。其日志、参数解析、恢复和 acknowledgement 路径仍使用生产函数。**零打开结果仅是本地控制器覆盖，不能证明远端 no-reopen 逻辑。** 本次第三次尝试在调用该 runtime 测试主入口前已停下，故本回报不声称新程序通过了 attach/continue 恢复测试；此前修订 03 的证据只对应此前版本。

### 最终尝试：每条已完成断言

PASS 表示实际值与期望值相同；完整实际值、期望值、原目标和恢复目标摘要均在最终 results.json 中。没有为未执行项补造断言。

| # | 用例 | 断言 | 结果 |
|---:|---|---|---|
%%ASSERTIONS%%

### 阻塞异常原文

```text
%%EXCEPTION%%
```

## 4. 正式状态与边界核对

真实 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\access_log_pending\` 开始和结束均存在且为空。没有在其中创建测试文件。

正式日志只通过 Get-FileHash 计算 SHA-256，没有读取供内容分析、修改或追加：

- 开始：`%%LOG_BEFORE%%`。
- 结束：`%%LOG_AFTER%%`。

未打开真值、H5、逐窗结果或评估标签；没有服务器连接；未删除 fixture 外的任何内容。未使用 skill、子代理或多代理。继承的修订 02 4,825 条断言没有重跑；本次也不把它们记为新通过条数。

## 5. 证据索引

| 文件 | SHA-256 |
|---|---|
%%ARTIFACTS%%
