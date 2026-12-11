# D v0.41：Linux 对照通过，真实 SDK 导入阻断

## 当前决定

C v1.10.1 的两个真实 Linux 进程域对照通过；真正 D CLI 的
151＋1 隔离转换已运行一次，但在首个 worker 的 SDK 导入阶段失败。
未产生新场景，第二个 recording 未派发。不得把进程域对照 PASS 当作
真实生命周期、旧场景 SHA 一致性或生产恢复就绪。

准确失败调用链：`recording_worker.py:62 load_sdk` → NuPlanScenario →
AbstractScenario → observation_type → LidarPointCloud → Matplotlib →
`font_manager.py:256 subprocess.check_output(['fc-list', '--help'])` →
`runtime_contract.py:204 audit` 拒绝：
`RuntimeError: recording worker may not launch/exec another process`。

这是实际 SDK 导入所走的字体发现子进程调用，与纯 Python 对照有明确差异。
D 未修改 C、未停用保护、未重试或自行白名单放行。需要 C 提供最小、可核验的
兼容方案；不能仅凭命令看似只读就绕过现有进程边界。

## 已完成的证据

- C 30 个登记文件完整哈希相同。实际部署与 D 接线由 `package/RUN_FILES.json` 绑定；
  隔离计划完整 SHA 见 `HANDOFF.json`。生产计划及服务未更新。
- 负例 writer PID 526071/start 633294128，留下持文件后代
  PID 526072/start 633294130；worker 退出后该后代 PPID=1，仍属
  SID/PGID=526071。真实 fence 拒绝，后代约 6 秒自然退出，未发信号。
- 正例 PID 526370/start 633294734 正常退出，fence 检查 15 个身份，
  排除 15 个更早无关身份，`unrelated_cwd_fd_reads=0`。既有 sd-pam
  PID 1722555/start 529841779 的身份仍在；未再读取已知不可读的 cwd/fd。
- 直接安装 SDK 三份源码已读取完整 SHA 并核对串行分支，详见
  `SDK_SOURCE_MANIFEST.json`、`SDK_BRANCH_REVIEW.md`。不声称全库或 native
  syscall 无逃逸；此次实际失败恰好说明导入依赖也必须实测。
- 实际第一 worker PID 541968/start 633326155，PPID 541870，
  SID/PGID=541968。父进程真实 `Popen.communicate` 返回 exit 1，未进入 close/commit。
  完整 traceback、两个 token、运行命令和时刻均保留于 `server_evidence`。

## 账目与保留现场

仅本次隔离库新增未结两笔：

| 用途 | token | 状态 | reserved B | ledger actual B |
|---|---|---|---:|---:|
| 首 recording publication | 3202cde0e79d45079003f98f1c52b93a | ACTIVE | 1,382,875,136 | 0 |
| 首 recording runtime | 6854a8549d80412b9006baa9342bd7bb | HELD | 67,174,400 | 20,480 |

未关闭或释放失败 token；隔离证据控制文件已按原方式提交。
本次自有测试调度器 PID 541671 在 writer 已退出、取完状态后正常停止，
不涉及任何生产或其他用户进程。没有删除文件。

生产前后规范业务记录 SHA 相同，计数仍为 355 reservations、357 artifacts、
46,718 events、3 budgets、2 metadata；生产四对象仍为原唯一 scheduler 打开。
旧两笔生产 HELD 原样保留。精确 SHA 和前后快照见 `RESULT.json`。

## 六项验收状态

1. 真实两 recording 完成、runtime close → publish commit → 下一笔、退出后零差异：
   **阻断**，首笔尚未转换场景。
2. 151 场景新旧 SHA：**未运行**，没有新场景可比较。
3. spawn-ready／转换／cleanup：仅获得失败导入路径时长，**不能产生有效转换速率**。
4. batch6 index-only 及所有边界反例：**本版本未运行**，不沿用旧 helper PASS 充数。
5. batch2–6 first-recording 当前内容重新核验：契约已读，**本版本尚未执行**。
6. D 实际 CLI 已接入每笔 publication＋runtime 的同时预占上限，以及剩余 runtime
   的完成预测；实时空间、完成空间、stage 完成与 stage 下一任务四个拒绝闸均保留。
   本次隔离入口实际通过初始预算闸才进入首笔；**生产预算草案仍不完整、无批准**。

后续工作待 C 的 SDK 兼容修正。没有生产 close/index 恢复/第7–20批、H5 或模型运行。
