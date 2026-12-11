# CL417 r3 外层监督离线验收计划

核对器 `verify_supervisor.py` SHA `875c3cced7514512d6c5d23387bcd5aec88c4b082b40b62ef8ff9cde790cbbf6`。被检监督入口 `supervise_private_scope.py` SHA `34abf25ab01685b8392a71cf0dd136a56e35f7b123b3699d2edc7bf06a9f812b`，宿主 `identity_broker.py` SHA `4e1edbb50d6890cd31ba6db403dddf6b592590da412b94a152121ae7e563aae1`。这些文件和实现接点的传输客户、绑定构建器及生成副本记录摘要。执行前冻结本计划及核对器。

| 派发的性质 | 应通过的实际接点 | 单项反例及期望 |
|---|---|---|
| 唯一正常交接 | `handoff` 是宿主向已绑定私有 PID 1 发帧和 PID 1 调用入口的共同助手。使用锁替身验证同一 scope/witness 出生与无停闸可发送一帧。 | 仅去掉 witness 出生，保持 scope 与其余身份，结果 UNKNOWN，零帧。 |
| 断线／停止不能穿锁 | 锁内重验无 hold 才能发送。 | 只在第二次锁内核对前看到 EPIPE，HELD、零帧。只把入锁前操作申请改为 stop，HELD、零帧。 |
| 按需限字段且不交宿主 `/proc` | 真实 `Broker.respond` 对同私有 PID scope 对应的 peer 返回两视角出生，对固定目标卡的已知 PID 返回限字段快照。客户端沿用上轮归属逻辑。 | 仅改 peer 的 namespace，拒绝。请求多一个不在真实 GPU 行中的 PID，零次结构读取，零条返回。单独令 after 快照缺失，原 GPU 行保持，缺失交给 UNKNOWN。 |
| 复用已结案证据 | 上轮七项的实际分类和披露消费端字节沿用。保留全部五个既有效用方法 AST，闭包替换宿主来源为限字段 broker。 | 任何归属方法 AST 不同，或宿主 proc／环境路径混入共享方法副本，报不符。 |

只执行内存替身数据、源码解析和本地绑定。阶段化运行时须另批核真实 socket/SO_PEERCRED、PID 1、专用 EPIPE、原子写入与挂载。既有 CPU 断线、GPU 或实际训练都不在新测试内。现场单次只读另由 `SITE_REQUEST_PLAN.md` 管辖。
