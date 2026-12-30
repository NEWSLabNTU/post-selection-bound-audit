# P09 开发 CG(F0) 来源端与原保管人

工程接口，未签发或消费任何现场权限。受托装载须固定同版模块对象及软件，在原域独立检查隔离和原人员授权。沿 29O 原批的三颗同批完整绑定。以下 C 号对照相邻 HANDOFF_ORIGIN2.md。源端只受理授权调用，无命令行、业务入口、签发器或真实路径。

## 可定位的来源及待交人

|原步骤|本地可信依据|实际使用前仍由谁交什么|
|---|---|---|
|历史软件和三颗输入|C6444 的 references 从 C6411 的 EXPECTED 及 C6402 的三行行政表取原序。C6181 第 223–232 行、C6182、C6513 为输入和逐窗原账。C6508、C6410、C6407、C6527 为软件校对口径。|原 241 持有人交这代不可变源与软件，独立方证明当班程序、环境、保护和隔离。当时的包表勘验不证明现在持有这些源。历史桌面记录 C6185、C6404 只能定位此前分工，不能从中继承实际访问许可。|
|三颗共用与独有|共同锁定 features、folds、cache_index、eval_list、dev_store、group_map，七个特征成员和原折计数一致。每颗 checkpoint、ledger_header、ledger_index 独立。原序为 20261006、20261007、20261008。C6444 分别核 Wayformer、epoch 150、精度与确定性，工作批次在 C6644 核 128。|原保管人交原份逐项核对。开发源和组表在此仅有先存指纹。不能用旧尝试、旧绑定、配套签名或占位字节代新号及新授权。|
|开发准入|C6181 第 251–271 行与 C6512 第 56–77 行为原 unlock、当颗身份、开发用途和排他记录的证据。|由原开发登记与解锁持有人实现 dev.admit(scope, registration_sha256, fields)，执行 common.check_split('dev','scoring',unlock)、原颗号和新号核验并先独占记账。proof.admission 另核。开发用途字符串沿旧守卫，本次不评分。|
|组表和限读|C6181 原 RealTruth 接收经核原组表与登记键。C6654、C6426 只规定底层受限端口。历史保护拒件 C6245 不重取，不假设原布局。|原开发组表与 H5 持有人交 dev.acquire() 的只读同流、dev.groups() 的同代原字节、dev.resolve_groups(raw,keys) 逐键返回 (key,opaque_ref)，dev.open_limited(stream,raw,table,fields) 交 session。仅 session.resolve(ref,key) 可交对应 XY 与有效位的底层句柄。需独立证明确系原映射、原句柄、同一代、无外链，任一无法提供即止。|
|独立监督和核账|C6554、C6470、C6800 及本次单入口约定。|控制与独立见证各自从真实记录核三票、当前许可、前序、一次交接、同流逐键尝试与完成。原监督与保管方分别负责唯一实退、首锁与撤读、两账及归档。本岗不能代签或生成这些凭据。|

## 原域保管人调用

1. 仅保管服务持有 source_batch.Batch(original_code=...,review_bytes=...,batch=...,runtime=...,keeper=...,witness=...)。先由 witness.preflight(context) 独证全部来源、登记、运行环境、隔离与保护。context 的规范字节含 batch、owner、scope、page、program、registration、policy、runtime、sources。普通源只解常量，不据此开文件。阻断继承必须在接入前完成，禁止先捕获后 fork 或把保管对象交给监督。Python 对象本身不能证明隔离。
2. prepare() 仅一次。keeper.reserve_batch(context) 排他实记并给元组三行，每行 (seed,issue,authorization_bytes,reservation_bytes)。witness.reservations(context,rows) 按三份原记录分别核签、作用域、原生次序和不可回写。两种凭据必须先存在、彼此独立且不依赖最终绑定。哈希不同不能独证无循环。claim 为 (seed,issue,sha256(authorization_bytes),sha256(reservation_bytes))。
3. 原域依序每颗 keeper.reserve_public_inputs(seed,basis) 只消费上述预记相应的一份，给 generation 摘要。witness.input_scope(context,claim,generation) 核准后才按原 native_s0.capture 的 keeper.document(generation,name) 取已准无标签件。十件共享原字节在同一受托域内复用，仍每颗 witness.same_document(claim,generation,name,pin) 实证同一原件。每颗另取账首和索引。按原键各一次 keeper.shard(generation,key,sha)，keeper.verified(generation,key,sha) 和 keeper.attest(generation,seed,basis,canonical_pins,keys_sha256) 独核。源端只在该域核原分片，按原布局取 S0。禁止提前开开发目标、组表、旧封存或另取源。
4. 每颗 witness.captured(context,claim,summary)，三份齐再 witness.projections(context,entries)。entries 是三组 (claim,summary_bytes)。summary 含 seed、source、generation、pins、keys_sha256、windows、manifest。保持三份独证齐后才能构造三份绑定。原六共同项另加 scope、registration、program、runtime、roster、columns，各颗三项另加 projection、authorization、reservation。prepare() 仅返回按原序的三个 (seed,issue,binding_bytes)。控制方从原件核三份，完成独立签核，建立同一版本 Plan。accept(plan) 用 witness.bindings(context,entries,bindings,plan_bytes) 再核原件和全票，成功仅表示可等待逐颗另令。
5. 独立方逐颗另核实令与实际端点。deliver(seed,pid,sender) 仅在原域受托保管进程执行。witness.previous(address,delivered) 必须核真实上颗首锁、撤读、退出、两账、归档和核收，delivered 本身只列前序 seed、pid。witness.release(address,summary,sender) 在发送任何字节前核实当前进程、实令、端点及独立方一次交接凭据。sender 仅有 send_bytes、close。本颗 14 帧依次为规范目录、按名称排序的十二件、S0 连续小端 float32 体，随后必须 EOF。不能用进程号或自报的接收端身份代替独立认证。
6. 收端只用 child_o.receive_one 和同版 access2/holder_o.bind。单入口明确见 ../junction_o/PORT_TO_ORDER2.md。源端回调均须来自受托服务，除指定返回字节、对象及结构外各项核准均要求 True。真实各角色须独立证成。拒绝后保留原号、原错和未交状态，不重发、补取或并调。

## 限读与核账

前置 S0 的 generation 是保管代次摘要。开启开发流后，proof.same_store 绑定设备号、inode、长度、mtime_ns、ctime_ns 五整数，不能替代前述摘要。须先核整件一次并回零，再经 proof.whole_file 以及 proof.mapping 核原组表，proof.same_reader 和 proof.same_pair 逐级核对应。仅允许底层 read_direct 的源选择 [0:30,0:2] 和 [0:30]，不以宽读后切片代替。两次底层选择构成一次逻辑取窗。成功计划每颗一次启用、一次整件校验、2915 次逻辑取窗，三颗合计 8745 次、2915 唯一窗。前置无标签分片访问是独立计量。此交付没有任何真实读取。

proof.begin、complete、key、closed、end、journal 必须是独立、不可回写的实际记录。access2 的 audit_source 在 close_receipt 后才取一次账。按同一 Port 交给监督十一项，attempts、lookups、generation 用于现场核验，仅剩八项入终账。拟合只沿原监督链进原程序一次。若现行保护服务缺少任何必需入口，禁止以替身、预算、旧账、再开源或合并角色替代。
