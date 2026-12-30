# 29P 交开发源的最小接法

这是一份软件接法。没有发放凭证的功能。原已生效页面、外部核准与原控制入口优先。只需增装同一代的 native_dev_p.py。下列编号对应 HANDOFF_HOLDER_29P.md 的声明。

## 单一调用点

在独立核准的当颗新进程内，使用与 junction_o、child_o 完全相同的 holder_o、origin_ready、reader_ready 模块对象。holder_o 取 access2 的版本。先核 Linux、Python、h5py、HDF5、原软件与所有实际载入来源。构造器不访问开发源。现有受托加载端给 junction_o.worker 的唯一参数变化如下。original 指原持有方已经授权给该颗、该进程的一次性 dev 能力。下列片段不发令、无默认位置和权源。

```python
ticket = plan.tickets[origin_ready.SEEDS.index(seed)]
dev = native_dev_p.Development(
    original, seed=seed, expected_sha256=ticket.expected_sha256,
    binding_bytes=binding_bytes, proof=proof)
junction_o.worker(
    plan, seed, binding_bytes=binding_bytes, proof=proof, channels=channels,
    engine=engine, original_code=original_code, review_bytes=review_bytes,
    endpoint=endpoint, authority=authority, dev=dev, journal=journal)
```

proof 是已交的本颗快照承诺，包含 generation、basis、pins、keys。journal 仍由外部独立出具，透过 holder_o.bind 的 proof 参数交给 Port。不能互换。authority、endpoint 和 channels 仍属上一受托入口。保留 junction_o.worker → order2.worker → custody2.worker → joint_o.worker_exit 的一条退出链。不得另调旧启动程序或子退出。接收和交付的地址还要关联同一项 entry 与真实 PID，PID 只做本进程防误用。

## 启动与来源顺序

1. 原持有人先给当前不可变开发源和程序的独立核验来源，独立方核人员、程序、隔离、单号和批次。origin_ready.references 在普通模板和原审阅表取六共同和三独有指纹。三次无标签快照须在原域占用、捕获、分别见证、整批见证后才出完整绑定。原控制岗先核三票和各自授权、占用，原交源岗执行一次 accept_at_source。此时不碰开发 HDF5 和组表。
2. 原监督与保管岗核所有当颗前提后才放行当颗，顺序 20261006、20261007、20261008。后颗必须另核上一颗实际退出、首锁、撤读、两账、归档和核收。每颗只交一个端点、一个 PID、一个绑定。一个进程只许一次进入 admit，失败后占用不退。该门不能替代跨进程独占或前序核准。
3. 原子进程受托接收快照并确认承诺。第一次实际取窗时，经过原 supervisor 和持有人守卫，DevelopmentCursor._open 才调 Port.acquire_dev。原持有人执行 original.admit(scope, registration_sha256, fields)。它必须先完成原开发解锁、颗号和登记验证、持久排他占用。沿用原 dev/scoring 用途守卫，范围仅为本次开发拟合。journal.admission 独核。该项和本批无标签捕获前的预记分开。
4. 此时原持有人才在可独立观察的受托域内打开或交付本颗只读文件描述符，经 original.acquire() 交接所有权。打开者身份、文件代次、实际 PID、描述符及持久记录由独立方关联。只接受可读可寻址、不可写且不可继承的普通描述符，起始偏移为零。_Lease 不复制描述符，_Meter 的 raw 与 HDF5 fileobj 为同一 _Lease，实际打开者与同流使用者均需纳入观察。应用层不再按名称打开。
5. 原游标仅一次整件校验，记录读满、回零、设备、inode、长度、mtime_ns、ctime_ns。journal.same_store 和 whole_file 从实证核对。其后取 original.groups() 的原始字节，按同一 group_map 指纹核对。仅将这份原缓冲和已承诺的顺序键交 original.resolve_groups(raw, keys)。原接口逐键返回 (key, ref)。本版仅消费原解析器已解析出的本文件原生组名 str 或 bytes，根下相对或单一前导斜杠均按同一组件序列判重。不能从编号猜名，不能用另一个组表或自己生成的映射替换。若真实原引用是其他编码，须先由原持有人在既有解析器内证明与原生组名的对应。原 worker.py 第 251–271 行仅能证明原 JSON、原键和解锁交接，不能证明原映射格式。只核普通代码，未重取历史拒件。
6. journal.mapping 独核原映射，原 OPEN_ONCE 后才用原描述符上的 h5py.File(fileobj, mode='r', driver='fileobj')。journal.same_reader 核同流。逐层先验硬链接才解引用，拒绝非组、原生地址别名和字段间接引用。原 Limited 继续核类型、形状、虚拟和外部存储。仅在 journal.begin、same_pair 核实同键、同代、同对之后在底层 read_direct 分别选 XY 的 [0:30,0:2] 和有效位的 [0:30]。完整性核验不作业务取窗。一次逻辑窗对应两次数据集选择，不推断 HDF5 块读取数或物理打开数。原 complete 和 key 逐键计账。

## 关闭与最少待交

原生关闭先于底层。原生 ID 确已失效且返回正常才设 session.closed，原见证再核实际关闭和末次描述符身份。原生关闭抛错时，即便 ID 已失效、随后可释放描述符，仍不能报成功。若 ID 仍活，拒绝在它下面关闭文件。原故障和清理异常均留在受控域内，沿唯一失败出口退出，由外部确认原进程和全部句柄消失、撤读及保全。描述符关闭报错同样阻断 CLOSED、最终记账和后颗。禁止重取或自动重试。合成覆盖提前释放被拒、两种实际关闭后报错，不声称复现 HDF5 库崩溃或证明内核级清理。

原持有人仍须交原登记许可、上述四个已约定方法的真实受托实现、原解析语义、独立可证的本次源和组表同代性，以及当班装载与文件访问证据。不能用快照摘要代替 HDF5 描述符五元组，不能凭文件名、软件摘要或相邻行政观察认定真实身份。CL812 独立端另核真实三票、隔离、端点、独立观察到退出、撤读及归档。程序端不能代出这些证明。只读文件描述符仍有读取整件的能力，限制依靠受托加载、隔离和限定调用链，程序内守卫本身不足以证明权力隔离。现场未核齐，禁止启动。
