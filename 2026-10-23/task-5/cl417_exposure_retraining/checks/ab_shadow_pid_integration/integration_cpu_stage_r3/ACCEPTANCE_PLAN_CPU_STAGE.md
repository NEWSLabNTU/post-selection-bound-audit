# CL417 241 CPU-only 一次落位和验收计划

派发 SHA `29d47a13da4cc9bbe9312e50df8f845d18c5ee70ab3aafc19ac787599d3d6b36`。本机生成器 `build_cpu_request.py` SHA `9487e2f5edbd03eb9e8450b53708397cb0dff5a364586bb89fc3faa0fa1a723d`。本机核对器 `verify_frozen_cpu.py` SHA `b5ee534bf0e8a3d94af9221bb1ee95c898dfb51928d132bac57ff4ceea9d0a94`。现场 `site_runner.py` SHA `6603345e779da38f4e92a3f77a9f5a08b106c35c40f46f9b37ff2a6002f817bc`，`cpu_client.py` SHA `71563f1952827cc8fdff6bb758d7170a64e1a66e6e26e834571c36b449c7085e`。固定本计划、生成器、核对器和现场两程序摘要，生成单次不可变请求、角色表、准备书和调用清单，再在本机验证精确字节。远端只有本次请求，由原通用日志工具执行并记录。

| 性质 | 必须通过和来源 | 单项反例／停止条件 |
|---|---|---|
| 请求和专用目录 | 前缀与 #2865 相同，首先核 GPU1 BDF/UUID、主机和原账户。检查祖先无链接。原七角色及合成程序与表逐件 SHA 一致。只排他准备新的 CPU 根，必要时按派发创建一个父目录。 | 本机把一个被编码角色改一个字节须拒。现场身份或路径冲突、已占用或 SHA 失配立刻保全，目录不重用。 |
| 实际私有 scope | 现场 r3 witness/controller 创建唯一私有 PID 1，control ready 给两侧身份，`nsenter` 连接已经验证出生的 PID 1。CPU 客户端的 pid/mnt/net、`/proc/1`、private proc、cgroup 与同一 ready 匹配，输出 UID 映射及盘读数。 | 将任何一个 namespace、出生时钟或 cgroup 匹配改错，不能声称验收通过。 |
| 同宿主限字段 RPC | CPU 客户端实际经跨 namespace socket 和 peer credential 获得 host/inner PID 及限定字段。无广读 host proc。 | 只换 peer 为相同账户的外部宿主进程，连接可达但无数据。已承认私有 peer 的 GPU rows 在 CPU-only 阶段也须拒绝。 |
| 原子发布和互锁 | 用真实 r3 `publish` 产生一个普通单链接文件并记 SHA。私人 CPU 客户端在同一锁 inode 正常进入无副作用的位置。 | 再发布不同内容至同一路径须保留原字节。调用原受控停止后，同锁须拒绝另一无副作用体，读回实际拒绝。 |
| 有界退出和未消费 | 读取 r3 原 terminal，`scope_wrapper_rc=0`，`attempt_handoff=false`，无 observer。实际 host view 两次 PID 目录缺失验证点名所有原出生，socket 主动连接被拒，CPU 专有路径没有 GPU 尝试/许可/启动入口记录。 | 缺身份、reuse、超时或不明确情况即 UNKNOWN，保全原始 stdout/stderr 和 meta，零重发，无已过期身份升级。 |

r3 准备窗口 90 秒，远端整体前台 150 秒，本机 SSH 日志超时 175 秒，整体在原 900 秒 CPU 预算内。远端内层前台在时限后结束，控制器自己的准备止限仍保留。早期失败也进入同一轮原受控停止与等待，第一失败单列保留。固定写入实字节和限制见角色表。每个运行时常规文件上限 65,536 字节，最多九份保留回执及三份同目录临时发布文件，套接字、锁及目录单列。路径 `/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-cpu-r3`，GPU 根保留。此次只运行 CPU 准备入口和无副作用探针，已证的语法、归属、断线见证复用。
