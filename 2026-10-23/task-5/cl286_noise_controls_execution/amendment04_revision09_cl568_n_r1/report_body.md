# CL286 CL568：N r1 五处修订、获准探针与本机重试验证

写前读钟：{{STAMP}}（UTC+08:00）。依据 CL568，SHA-256 `b55945a662bbfeb360fdab9444dc90d3da77a8cb0eb8a3ea940a4cdc4c831fe9`。

## 交付状态与范围

N r1 已在新目录完成；本机重试测试及唯一获准的服务器探针通过。交付后停下。本轮未运行批准生成脚本，未生成批准文件，未上传、准备或运行 N。服务器写入仅限 CL568 探针新根；真实 H5/HDF5、正式访问日志、确认集与封存集没有读取或列举。正式日志摘要和第 46 条只作为未来批准生成脚本的条件，本轮没有对正式日志进行核对。

包：`D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision09_cl568_n_r1`。
N 的新远端根为 `/home/thsxw/cl131/cl286_noise_controls_execution/cl568_p14_n_r1_01`；本地根为 `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\p14nc568_r1_01`。本地根不存在已由脚本核对；本轮未连接查询 N 远端根，未来上传器保留独占创建、遇已存在即停的检查。

## F1–F5 的最终修改

| 条目 | 旧行为 | r1 行为及依据 |
|---|---|---|
| F1 | 从任务级 truth_run_01 读 publication.json | 从已断言唯一的 sessions[0] 读 publication.json；任务级 REPORT 标记计数原句不改。依据 §2 F1。 |
| F2 | 长时间前台 SSH 准备 | 新增 p14_prepare_control.py、p14_detached_worker.py 和本机 p14_prepare_client.py。launch 只发一次，远端目录独占认领，Popen start_new_session=True，标准输入脱离终端，两个输出流留在自有根。成功最后写 done.json；非零写 exit.json；进程身份（PID、start_ticks、命令路径）已消失且无完成文件即失败。launch 返回 255 只转入状态核对，不重发 launch。依据 §2 F2。 |
| F3 | 两次 capture 与 compare 的 SSH 任意非零即停 | 仅 255 重试，独立保存每次 before/stdout/stderr/after；其他非零立即停。比较器发现 N_EXPECTATIONS.json、P14_COMPARISON.json 或 COMPARE_STARTED.json 任一个存在便停，独占认领也防并发重入；不删除、覆盖已有证据。依据 §2 F3。 |
| F4 | 缺少批准生成脚本 | 新增 approve_n_r1.py，交付但不运行。校验启动裁定绝对路径和 64 位摘要，校验正式日志预期摘要及最后编号 46，验证 REVIEW_IDENTITIES 绑定的 payload/清单/上传器/驱动/锁持有器/训练配置与两个本地辅助脚本。起点取运行时 UTC，长度来自 --hours；只有 --cl308-window-released 显式出现才置真；输出文件独占创建；逐项打印 observed/expected。依据 §2 F4。 |
| F5 | N_EXPECTATIONS 没有逐角色 evidence，字节断言失败会丢这些证据 | 在 N_EXPECTATIONS 中加入完整 evidence（各角色切片数、非空 P32 数、资源记录），写入后才断言字节数；不符仍非零，预期数不改。依据 §2 F5。 |

F2 原准备程序 p14_prepare_remote.py 与公共保护/资源/训练检查均逐字节保留；新 worker 调用同一准备程序。线程 1、nice 19、ionice BE7 从启动继承，worker 再对自己的 PID 设置 BE7。完成后的 result.json 由 done.json 绑定 SHA，fetch 返回文件内容及各自 SHA，本机先验证再独占保存；归档内容仍由驱动按 archive_sha256 和成员摘要验证。这里只处置新建的自身进程，不发终止信号。

重试间隔使用候选 `transport.reconnect_seconds=60` 秒，每个调用最多 10 次（含首次），最多 9 次等待共 540 秒。每次 SSH 有 ConnectTimeout=30 秒，包装器单次 subprocess 超时上限 180 秒；这类本机异常保存后立即停，不冒充返回 255。最坏调度前的名义上限为 10×180+9×60=2340 秒，另有进程创建/记录开销。10 次为本次工程取值，留给审查方验收。准备正常轮询间隔来自候选 `poll_seconds=30` 秒；总轮询最多 100000 轮，到上限停客户端并保留远端任务，不自动重启。取回完成/失败文件也使用相同的 255-only 包装。

F4 使用示例仅供未来启动裁定填值，本轮没有执行：

```text
python -B <本包绝对路径>\approve_n_r1.py --ruling <未来启动裁定绝对路径> --ruling-sha <64位SHA> --hours <裁定批准的小时数> --cl308-window-released --output <新批准文件绝对路径>
```

## 已运行验证：观察值与预期值

### 一次获准的服务器探针

全新探针根：`/home/thsxw/cl131/cl286_noise_controls_execution/cl568_detached_probe_01`，事后未删除。只上传两个与 N r1 逐字节相同的控制/worker 文件以及 cl568_probe_job.py，没有上传 N payload。该替身命令行是本任务专属路径，没有模拟训练、守护或观察进程。首条 SSH 是 `nvidia-smi`，原始输出保存在 server_probe/00_nvidia_smi.stdout.txt；其余远端操作均为探针上传、launch、poll、fetch。实际 SSH 调用清单见 {{SSH_INDEX}}。

成功替身自身等待总计 20 秒，中间输出两行，由共享 worker 写最后完成文件。观察与运行前写入脚本的预期如下：

{{PROBE}}

成功启动返回耗时约 1.586 秒，小于 20 秒；先观察运行中，后观察完成。取回内容为 `CL568 detached probe completed\n`，摘要与预期完全相同；两行标准输出各出现一次，完成标记摘要与 result.json 相符。失败替身退出码 7，被共享客户端报告 PreparationFailed，测试捕获这个预期异常后记录结果；没有第二次 launch，没有重启。实际 nice/ionice/线程设置也与脚本预期相符。

预期、每条原始 SSH 输出、成功与失败的远端输出/回执、每次轮询和所有脚本前后摘要均在 `records/server_probe/`。检查脚本、探针上传器、替身与辅助文件摘要见末尾索引。探针不是 N，不声称已验证全规模准备时长、实际 VPN 中断或 N 比较耗时。

### 本机重试替身

{{RETRY}}

255、255、0 三次输出各自保存；返回 1 的替身只执行一次，捕获预期 RuntimeError 后测试完成。测试将等待函数注入为只记时间的 recorder，观察到两次请求等待 60 秒；没有实际空等 120 秒，生产间隔未改。该测试完全在本机隔离目录执行，未连接服务器。

## 静态身份与不变范围

{{AUDIT_SUMMARY}}

候选原目录 18 个文件仍与 CL540 stage1 清单相符；N payload 的 candidate 子树 16 个文件与原候选逐字节相同。CL564 旧目录及构建前已记录的文件摘要全部保持不变。所有旧 n_sources 中只有 p14_compare.py 改动，另增加两个 F2 文件；锁持有器保持原字节。上传器仅更新新根和嵌入成员，原审批与保护逻辑不改。科学分析、计数、门槛、15 次访问预算、每角色只开一次、容量线和训练在跑时 30 分钟规则均未改。

1,647,996 draws/share 与 105,760,269 NPZ bytes 的值由 build_r1.py 从已接受的 CL562 READONLY_RESULT.json（SHA `d65593bd22c39e8968b068459184fae77690602f6dd53df3e8c3001165a8b3c3`）读取并与包内预期逐项比较，原输出在 build_r1.supervisor.stdout.txt。全部 58,920 个切片的精确比较、P32 非空、15 角色、6 次父进程事务、C1 一次应答超时后同运行号接续及两个日志负例的断言保留；本轮没有执行这些 N 验证。

### 原 n_sources 与新增 F2 文件逐文件摘要、diff

{{SOURCES}}

### 驱动、上传器和其他附属文件变更

{{CHANGES}}

静态编译仅 compile()，没有 import/执行批准器或 N 入口。完整记录见 {{COMPILE_LINK}}；本机测试、探针、构建、审计的脚本摘要都有运行前后记录。静态检查不等于 N 实跑通过。原 N 仍需 CL308 结束、审查方两份启动前核对文件、用户同意时段及另发启动裁定。

## 工具调用范围、异常和破坏性命令扫描

{{SCAN}}

范围仅为本任务目录、派发点名文件、本会话自己的记录和授权探针新根。没有启动子代理。所有工具调用原样落盘，非抽样；词法命中的调用完整附后，命中可能只是脚本源码中的关键字，不等于执行过相应操作。

本轮没有执行删除、移动覆盖、kill/Stop-Process 或写入 CL564 已交付文件；所有产物为新建文件，构建副本与审计记录使用独占创建。工具调用中 apply_patch 曾更新尚未执行的本轮 probe_job，以将资源设置纳入预先固定的探针预期；该修改发生在打包和执行之前，没有修改已执行的检查脚本。原模板源码内可能包含其他操作字符串，完整扫描保留而不隐藏。

有两次本地展示命令使用了错误文件名：先把 build_r1.supervisor.stdout/stderr 写成 build_r1.stdout/stderr，后把 p14_native_driver.py.diff/p14_compare.py.diff 写成不带 .py 的名称，并尝试 PLAN_N.json。首次原始错误仍在会话记录。随后只在自有新目录列出实际文件名并读取，没有重跑构建、测试或服务器探针；正确构建 supervisor 记录 rc=0。这些是辅助读取路径错误，不是核对不符或权限拒绝；交付记录不将错误读取算作通过验证。其完整原始输出另外收录在 {{TOOL_ERRORS}}。

### 装配辅助脚本自身异常的单次修复

`finalize_assembly_script.py` 首次返回 1，完整 traceback 保存在 `records/assembly_derivation.supervisor.stderr.txt`。原因是生成 diff 时使用 `old.read_text()`，Windows 默认 cp936/GBK 不能解码 UTF-8 装配器内的中文分号；该次已写出的装配器和空 diff 都原样保留。此时 N、探针及最终审计均已完成各自允许的步骤，没有重跑它们。

诊断脚本 `diagnose_assembly_encoding.py` 仅打印本地原始编码与字节，输出在 `records/assembly_encoding_diagnostic.supervisor.stdout.txt`：preferred_encoding=cp936；相同字节按 GBK 解码报错，按 UTF-8 解码正常。按 NOTE_02_r2 B 及补充 01，修正另存 `finalize_assembly_script_r1.py`，只执行一次；显式 UTF-8，旧文件不覆盖，先核对首次已写出的装配器字节等于相同变换的预期，再完成新 diff 与编译。修正版结果在 `records/assembly_derivation_r1.json`，新旧辅助脚本 diff 在 `records/diffs/finalize_assembly_script_r1.py.diff`；最终装配器 diff 在 `records/diffs/assemble_r1_delivery_final_r1.py.diff`。所有原有身份检查保留。

初始装配器并未执行：其“报告中不得残留模板占位符”的展示检查会误判必须原样附入的工具调用源码中的字面占位符，因此最终装配器取消这项展示检查，仍原样保存全部调用。这不改变任何科学、数值、服务器状态或交付物身份判据。追加脚本的静态编译记录为 `records/STATIC_ASSEMBLY_FINAL.json`。

## 全部文件与摘要

{{INDEX}}

索引是报告生成前已经完成的文件快照。报告、assembly.after.json 以及该快照之后的最终记录由 `SHA256SUMS_CL286_CL568_N_R1.txt` 覆盖；清单不包含自身及包含清单摘要的 DELIVERY_CL568.json，以避免循环摘要。DELIVERY_CL568.json 另列报告与清单的最终 SHA。未隐去任何匹配的工具调用。

## 扫描命中的原始工具调用

{{RAW}}
