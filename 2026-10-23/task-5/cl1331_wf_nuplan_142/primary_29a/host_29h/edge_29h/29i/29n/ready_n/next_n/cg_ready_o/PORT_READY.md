# P09 CG(F0) 241 程序接点（本机候选，未发令）

只供独立监督程序在受控进程内调用，不提供自签、解锁、取站或自动推进功能。原开发全入口与旧许可均不调用。工作目录和输出与留出流程及旧三颗分离。

交接顺序
1. 独立监督端核本站程序、环境、三颗共用身份和本颗凭据，控制 CPU 线程、禁调试及域外详细输出，先持久独占。三个新号依次对应 20261006、20261007、20261008。上颗必须独立核实真实退、归档、首锁和对账。逐颗若另起进程，监督端跨进程重核共用项和逐颗不同项。无凭据时不得调用数据口。
2. 部署时只允许经过独立核验、无路径影子的模块。原 cg_single 与本包四个模块载入同一解释器。监督端传入原模块对象 engine 与同一对象的 Cohort。先核 launch_ready.candidate 返回的无权请求及前序，不将这个请求当运行令。
3. 用 launch_ready.prepare(*,engine,seed,expected_sha256,binding_bytes,original_code,review_bytes,port) 得到 Prepared，随后调用 launch_ready.run_one(*,cohort,prepared,put_and_readback)。亦可调用 launch_ready.launch_one(*,cohort,put_and_readback,**prepare_keywords)。不重建另一份模块。原入口仍为 cohort.fit_one。外层独占写、原字节读回、锁定及退码验收由独立监督端实施。任何异常停本号，不重建游标，不再取输入。
4. 原开放读取模型只显示 get(key)、close()、gets，原保护件未核。不能直接用旧 read_predictions 取得全部动作再删。以下新接口须由原保管端在获准时提供，未证的部分不可猜定成功。

参数
- original_code、review_bytes 是已核普通的 B 版 cl449/realbind.py 模板、REVIEW.tsv 原字节。只解析 EXPECTED 中普通来源声明，历史索引只作核对，不传入旧 unlock、release 或旧锁。只在原域核明细。
- expected_sha256 必须来自独立新令，binding_bytes 仍为原 INPUT_CONTRACT_O 单颗规范字节。common.scope 固定第三版申请摘要，registration 固定原 plan.md 摘要，program 固定原 cg_single 原件，runtime 由本次独立实核。共同源六项由 EXPECTED 的 features_manifest、folds_csv、cache_index、eval_window_list、h5、groups 各自 SHA-256 确认。columns、roster 和每颗 projection 须由独立保管端在同代、无标签投影时确认，不能用主程序自己的输出自证。system 的 checkpoint、ledger_header、ledger_index 同原普通来源，authorization、reservation 为本次独立且互异的预授权与排他预记凭据摘要。最后另签包含完整绑定摘要的运行许可，避免授权自含。原负责人批准与统筹核发及现场未撤回三者分开核对。
- 候选原序为 12 位十进制序号、冒号、原 ID 的紧凑 JSON 表示。序号自 0 起，保持原账和缓存原序。底层原始 ID 与槽仍逐一相等才允许编码。无可换窗上下文零占 18 位，仍取目标，保留在全集。这个转换必须在独立投影及授权前固定。
- 传入的 port 是受托且经独立核实的实例。confirm(phase,envelope_bytes) 只接受 True，必须与独立凭据核对种子、原批、新号、运行登记、版本、运行环境、同代摘要、前件、排他和实时未撤回。阶段顺序为 RESERVED_BEFORE_INPUTS、PROJECTION_VERIFIED、START、RESERVED_BEFORE_DEV、OPEN_ONCE、每窗 FETCH、CLOSED、BEFORE_PRIVATE_WRITE、RETURN。RESERVED_BEFORE_DEV 必须已核原开发 split 准入及本次占用。RETURN 仅代表函数返回，不代表进程真退。
- document(name) 仅给同代字节快照。名字限 manifest、原七件成员本名、folds、cache_index、ledger_header、ledger_index、groups。cache(raw) 对原缓存索引返回原 bindings 与 windows。open_s0(raw_header,raw_index) 返回 windows 及 read_s0(row)，后者给 window_id、当前分片已认证摘要、原生六模式前 30 帧二维、六概率、原 Top-1。verified(row,seal) 逐行核分片与动作行及同一代存取，finish(ordered_keys) 核覆盖，close() 核关闭，均须明确 True。读端不得向本程序释放非 S0 预测。分片认证须在取出 S0 的同一受托视图实施。
- acquire_dev() 仅交已获准开发 H5 的原只读二进制流，游标在同一描述符上从零偏移整件哈希一次。same_store(file,generation) 核原核准源和同代，generation 为设备、inode、字节数、mtime_ns、ctime_ns。confirm_group_keys(group_bytes,keys) 对分组原件和全部键映射逐项核符。open_reader(file,group_bytes,keys) 沿已授权原持有人读取器接同一源，same_reader(reader,file,generation) 须实证同代。reader.get(key) 顺序返回目标坐标和有效位，reader.gets 计数。confirm_key(reader,key,n) 逐个核真实键与本次次序。上述认证只接受 True。
- reader.close() 明确失败即拒。无返回值也必须另有 confirm_closed(reader,keys,n,full) 真实独立成功证明。若 full=False 仅核中止关闭。底层二进制流仍由游标关闭。close_receipt(seed,binding_sha256,opens,hashes,attempts,lookups) 在已核关闭后核 1、1、2915、2915，返回 True 才能进入数值拟合。监督核实读回与返回，任何失败、重入或状态变化即停。外层 put_and_readback(bytes) 仅在私域处理，域外禁报任何策略或逐窗内容。

现场候选
- inspect_241.sh 是拟送审原文。拟用原 ssh_log.py 10.4.42.241 --script <经核绝对路径/inspect_241.sh> --timeout 600 一次。当前无现场令，不执行。仅核设备总况、新根未用、父盘、数值解释器和原 166 包行政摘要。主机目录拟为新根，不预占。若独立监督端选址不同，先签定唯一新根再定检查文字。原端须在有令时独立比对包表及版本摘要。现场观察不签运行权。
- 该观察不查原特征、账、H5、组表和旧运行目录。后续仍需获准的原保管接口在域内按上列协议认证。任何真实读取器、真实源或封存、环境和发前检查未证时不得以本包或合成替代。
