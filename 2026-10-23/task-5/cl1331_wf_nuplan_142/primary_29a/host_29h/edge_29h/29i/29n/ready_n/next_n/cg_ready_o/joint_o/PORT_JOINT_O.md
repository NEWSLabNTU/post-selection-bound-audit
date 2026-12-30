# CG(F0) 开发单臂受托接点

本机候选。只供原域装载者复核。没有读取权、签发器、现场脚本执行或默认数据路径。首批程序和原监督文件均保留。下列名称是进程内接口，开发数据的字节格式和键沿用原来定义。

## 谁提供什么

- Wayformer 原程序岗提供 native_s0 和 holder_o。保管方在原域独立装载前者，根据完整原账索引验证每个分片，按原动作 0 和原序计算列序、名单和投影承诺。保管方负责取件、同代核身和签认，软件不能给自己证明。
- 原 241 开发源持有人提供 dev 和底层会话。历史 worker.py 第 223 至 226、251 至 277 行显示 wfledger、原 dev 准入、H5、组表和 RealTruth 接点。历史调用把完整返回值再切片，无法证明字段限取。原保护拒件未取，不据此假定能提供该能力。
- 受托的独立记账者提供 proof，核原源实际只追加事件。CL812 监督岗接收核账出口，负责逐颗新号、占用、拟合唯一调用、私域读回、撤读封存、首锁、进程真退和两账核收。历史科研（10）负责的是原桌面记录，旧单无法证明本次持有人、实施人或核发身份。统筹按当前原批核对当次人员、程序、权限和撤回源。
- 沿未发出的 inspect_241.sh 候选根 /home/thsxw/wf_cg_dev_29o_a01，建议 Plan.admin 与 Plan.private 取其下同级的 admin 与 private。前者是受控行政根，后者仅保管端可见。两者均须独占，确切的设备号、inode、目录身份和权限须在现场按原口核。当前没有创建目录或保留号。

## 核身和接入顺序

1. 先独立核原普通软件、程序装载及环境，确认原域无标签授权、同号独占和未撤回。只有原保管端能调用 native_s0.capture(seed=seed,original_code=...,review_bytes=...,keeper=keeper)。它不接触开发目标或组表。keeper.reserve_public_inputs(seed,basis_id) 必须在访问任何源前确认本颗已获准占用，返回本代凭据的 64 位小写十六进制摘要。public_inputs 在本接口仅指不含目标的受控输入，禁止公开或外传。不存在持久占用时拒绝。
2. keeper.document(generation,name) 只交本代清单、七件、折表、缓存索引、账首和账索引原字节，名称沿 PORT_READY。keeper.shard(generation,key,sha) 在保管进程内部给同一不可变原字节，完整计算分片摘要，按原 np.savez 保存的未压缩成员只取动作 0 的 XY、概率和首个最大值，禁止调用全菜单 read_predictions。禁止把分片传到普通端。keeper.verified(generation,key,sha) 须独立核实来源。keeper.attest(generation,seed,basis_id,pin_bytes,ordered_keys_sha256) 须验证后固定本代承诺，且仅返回 True。Snapshot 只在原私域内存中持有，不能导出。若受托程序不能在同一受控边界为监督提供原内存快照，需另核受控交接，禁止为此再取源。
3. 由原域将独立承诺写入本颗原合同的 columns、roster、projection 三个已有位置。统筹独立绑定授权、排他预记和完整绑定摘要，核对同批计划和上颗退出。若只有 release 以后才可观察无标签数据，但该 release 又先要绑定投影，必须由统筹和保管人先核清该前置占用与交接，不能先拟合、临时占位或自签。authority.projection(scope,source_id,pin_bytes,keys_sha256) 须对照独立先存凭据。scope 仅为原号、绑定和同代的内存关联，由受托端额外核对新 issue 及 PID、在场状态、时段和撤回。
4. 原监督持久占用后，在同一已验解释器和原模块对象上调用 holder_o.bind(snapshot=...,original_code=...,review_bytes=...,expected_sha256=...,binding_bytes=...,authority=...,dev=...,proof=...) 得 port。随后调用 launch_ready.prepare(...,port=port)，得到 p。authority.confirm(phase,envelope,generation) 在每个时点一一核对现行权限。authority.same_shard(generation,key,sha) 核独立分片凭据，authority.close_view(generation,count,complete) 核消费和关闭。只复用私域快照，主程序独立复核数据与投影摘要，一致后才允许进入开发读取。
5. CL812 统一调一次 fit_one。启动前 p.check('START')，把 p.rows 和 p.source 交给同一入口。open_source 只交该 p.source，禁止另行启用。finish 成功并关闭后仅一次调用 port.audit_source(seed,binding_sha256)，由独立监督核 8 键后在私写前 p.check('BEFORE_PRIVATE_WRITE')，函数成功返回后 p.check('RETURN')。任何异常用 p.source.abort() 收尾并原号停，不再开。不得再调 launch_one 或 run_one。未衔接核账步骤时写前检查会拒绝。此包不含 CL812 的统一调用实现。

## 开发源和逐键见证

- dev.admit(scope,registration_sha256,fields) 须由原持有人在启用前执行原 dev split 准入并核本颗标识、用途及独占。返回原 common.check_split 成功对象。proof.admission(scope,gate,fields) 在原域独立核验，不能只凭一个字典。dev.acquire() 仅交批准的原开发普通只读流。proof.same_store(stream,generation_tuple) 逐次核同一描述符。游标只做一次整件身份遍历，proof.whole_file(stream,generation_tuple,nbytes,sha) 核这一遍的实际原件和字节覆盖。这里的 generation_tuple 沿游标的设备号、inode、字节数、mtime_ns、ctime_ns，与整批 generation 摘要分列。
- dev.groups() 交同代组表原字节。dev.resolve_groups(raw,keys) 必须用原组表解析和授权的原键映射，按登记顺序产生 (key,opaque_ref) 对，opaque_ref 是仅持有人解释的内存引用。proof.mapping(raw,table,keys) 核同一缓冲、一一对应及完整覆盖。这里没有定义新的组表格式、按序猜路径或承认其他映射。
- dev.open_limited(stream,raw,table,fields) 只接已经回到零偏移的同一只读源。proof.same_reader(session,stream,generation_tuple,fields) 核实会话、源和字段。session.resolve(ref,key) 在确认本窗后只返回经认证的目标 XY 所在二维数据集和一维有效位数据集句柄，不得先物化全窗。proof.same_pair(session,ref,key,xy,mask,fields) 核两句柄同源、原组及无外链。底层唯一传输为 read_direct(...,source_sel=np.s_[0:30,0:2]) 和 read_direct(...,source_sel=np.s_[0:30])。逻辑上两次字段选择组成一次 get，不承诺文件系统的块读取次数。若原布局、原守卫或持有人不能给此粒度，必须停用，禁止回退宽读。
- proof.begin(n,key,fields) 先落一次实际尝试。两次受限选择均完成后 proof.complete(n,key,fields) 独立核成功，proof.key(n,key) 逐次见证。n 从 1 开始。session.close() 关闭会话但保留受托底层流给游标核末次身份及关闭。proof.closed(session,attempts,full) 与 proof.end(scope) 分别见证关闭与账终止。中断的尝试、已完成数和首错均留原号，不补读。
- 除明确给出对象或原字节的方法，其余受托确认仅接受 True，底层会话允许无值关闭，但仍需独立关闭见证。proof.journal(scope) 必须来自经核实的实际只追加账，不接受预算回填。仅在域内给 scope、activations、h5_checks、attempts、completed、closed。attempts、completed 为原记账键序列，完成时与登记名单逐项相等。只把 seed、binding_sha256、activations、h5_checks、fetches、unique、keys_sha256、closed 原八项交监督。禁止发布私有材料。
- 本机验证为纯虚构源、原格式人工账与专用选择探针，未运行真实装载分支。未证环节包括原守卫是否可发当前许可、原组表解析、底层字段授权及实际句柄、身份与同代、独立封存及本次真实退出。不能通过增加次数来取得证据。
