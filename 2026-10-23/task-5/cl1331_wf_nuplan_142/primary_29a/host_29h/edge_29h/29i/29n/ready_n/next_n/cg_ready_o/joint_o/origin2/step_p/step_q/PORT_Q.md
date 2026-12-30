# 29Q 持有人交接

仅替换 29P PORT_P.md 中 dev 的构造与原持有人必须自行实现解析的要求。原入口、独立权限、实退监督和故障隔离均不改。

## 可装入的软件

在原当颗进程的可信加载清单中加入 native_dev_q.py。保留原 native_dev_p.py、同一份 access2/holder_o、native_s0、origin_ready、projection_ready 和 reader_ready 模块对象。前五个旧依赖和新增模块的绑定见同目录交接。不要将验证脚本、历史生成器或虚构件装入执行端。加载端核本次实际程序、解释器和依赖，不从候选自报推定现场版本。

在原 junction_o.worker 入参位置，保留 PORT_P 的 ticket、proof、所有原端点和唯一调用。只把原 dev 赋值替换为

```python
dev = native_dev_q.Development(
    original, seed=seed, expected_sha256=ticket.expected_sha256,
    binding_bytes=binding_bytes, proof=proof)
```

原持有人只交已有的 original.admit(scope, registration_sha256, fields)、original.acquire()、original.groups()。本版不调用 original.resolve_groups，不需要新增外部查询。仍由独立端提供 authority、endpoint、channels 和 journal。不得用本岗实例签发自己的准入或核账。

## 双方实际字段与先后

1. 当次独立核验本颗 seed、issue、批次、原授权与预约、完整绑定及其摘要、进程身份和原交接事件。原绑定 common.dev_store、common.group_map 分别指向本批开发文件和组表的原字节。common.eval_list、common.cache_index、system.ledger_header、system.ledger_index 与已核快照相接。proof.generation、proof.basis、proof.pins、proof.keys 沿原入口。keys 是完整有序窗口数组的规范摘要，包含规范末换行，单窗 ID 自身由原规范键的不带末换行编码计算。
2. 原持有人经开发准入和独立核实后才交同一只读描述符。整件一次校验、回零、同一代五元组与 journal.whole_file 核符后才取一次 groups 原字节。对 group_map 核原字节，UTF-8 解 JSON 一次，不重排、不重新序列化取代原字节。以已核 eval_windows.csv 的 window_id 顺序逐项取 table[window_id]。不把窗口号或位置当作组名，不回查来历、补名或修正大小写、空白、前导符号。
3. CL812 独立端仍在 Port.confirm_group_keys 内以 journal.mapping(raw, pairs, keys) 查同一原缓冲、完整名单和真实对应关系，pairs 为同序二元组的元组。须从其独立认证的原始来源核准，不能回显待验 pairs。拒绝即无 OPEN_ONCE，无原生会话或取窗，释放原流并停本号。核准才以同一 _Lease 和原二元组走原 open_limited。核原生硬链、同代和逐键目标句柄仍经 same_reader、same_pair。字段只选原前 30 帧 XY 和有效位。关闭、计量、撤读、私存、归档和唯一退出照旧。
4. 历史生成规则只说明该取法的依据。真实当班不运行 s08_prepare_241.groups 或 mapping，不读上游场景清单或来历，不枚举 HDF5，不把历史准备号当新权源。若既有原表不匹配，原地止，不换表、不修表。实际持有者、独立装载、同代只读交付、真实验身和监督退出仍需原域证据。29P 的 Windows 管道停件归原岗，本交接不作连接测试或改变其停点。
