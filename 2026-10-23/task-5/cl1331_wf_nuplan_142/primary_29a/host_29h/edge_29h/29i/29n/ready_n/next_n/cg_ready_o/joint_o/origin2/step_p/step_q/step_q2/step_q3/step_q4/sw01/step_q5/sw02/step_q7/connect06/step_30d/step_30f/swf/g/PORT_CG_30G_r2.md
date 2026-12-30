# P09 开发 CG(F0) 首颗受托启动与保管交接 30G [C8408][C8705][C8755]
Tier 1 - 仅本机普通软件与原行政记录，涉及后续一次性使用的边界 [C7012][C8408]。
Action: none
台北 2026-12-30 12:27。**补充分析，非登记终点。** 两端软件已对上。主机侧交付可嵌入原受托入口的 route06.py。没有启动、投放、授权生成或新增业务验收。原根下的安装记录只能证明软件状态，无法确定谁此刻能发出原始授权、占用三份来源和阻止私件再读 [C8701][C8702][C8703][C8710][C8712][C8755][N01]。

## 0　第零步与证据范围 [C8408][C8705]
- 本次另存 r2，取代首稿用于交接。依统筹许可补首稿第 17、20、22、27、34 行行内引证和第 2 节的权限说明。首稿及原拒均保留。原申请、原答、首稿、原拒与调用代码的摘要复核相符。程序、授权、判据均未变 [C8408][C8409][C8705][C8755][C8763][C8764][C8765]。
- 本次为统筹会话直接交办。统筹点名的观察输出和脚本两件摘要相符。原申请第三版、主机安装交接、独立方 30F 和 30G 修订交接各有相邻回执，填时摘要与正文相符，末行通过。沿用第七版两技能与第四版纪律。本人已指定本岗负责主机和写端，统筹分派 CL812 独立监督。没有与两端软件已齐相抵触的原据 [C6978][C6979][C7012][C7013][C7014][C7015][C8408][C8409][C8701][C8702][C8703][C8704][C8705][C8710][C8711][C8712][C8713]。
- 只取与本案有关的 #12885、#12886。主机安装记录为台北 2026-12-30 11:47:36 至 11:47:38，退零。独立件依统筹记录为同日 12:00:01 至 12:00:03，退零。依据原安装文证、统筹核对结果和相应判断语句，不回读站端或另取 SSH 原流。原根与 software 的身份为 (2065,36447877) 和 (2065,36447878)，host06_30f 为 (2065,36448164)，oversight 为 (2065,36447904)，同根 P09F.zip 为 (2065,36448189)，10715 字节。安装属主 1000090 只用于解释软件归属 [C8701][C8702][C8703][C8704][C8710]。
- 主机 release06.py 与 DELTA06.json 分别对应独立 once06.py 内 HOST、DELTA，监督包中的 watch30d.py、services30b.py 对应 WATCH、SERVICE。独立包仍由原保管方核用。原 SW01 和 SW02 的装载锚点仍是 #12863、#12868 原回执字节。增量安装回执不能替代它们。主机与监督的两个 live_q2 定义须按原路径和标识分别装载 [C7931][C7932][C7949][C7972][C8092][C8312][C8313][C8712][C8714][C8715][C8716][C8725][C8730][C8734]。

## 1　原持有人直接可接的最小调用 [C8314][C8755]
受托文件可以直接调用既有 release06 三个入口，也可以采用本次这段调用代码。无需新增服务或向已装两树添件。image 是原软件持有人按增量清单验证的九件叶名至原字节映射。代码只编译固定主入口，余八件交由它自己逐件验明。各进程独立取得 live，原键为 runtime、installation、peer_receipt、identities、approved、actual、index、files、independent、attest_loaded、attest_origins、process。安装属主可在原授权内交软件字节，无需给业务进程同等目录权限。原程序引自既有接入，代码不执行旧开发入口 [C8181][C8182][C8334][C8335][C8312][C8313][C8314][C8131][C8132][C8092][C8060][C8061][C8755]。

下列行分属各自原进程和指定事件，不能拼成一份顺序执行的脚本。所有对象均取自原持有人，独立方调用位置仅作对照 [C8314][C8712][C8714][C8755]。

```python
# Source only, retain this same owner and batch [C8092][C8717][C8755].
prepare, commit = route06.source06(image=image, live=live, batch=batch,
    custody=custody, witness=witness, lease=lease)
prepared = prepare()  # only at the authorised batch reservation [C8717][C8755].

# Independent review only, using the approved Plan in the reviewer's graph [C8721][C8723].
reviewed = junction_o.review(plan, prepared=prepared, prior=prior)

# Back at the original source, once. Store deliver in this process.
deliver = commit(approved_plan, reviewed)
# Only when the actual child and original transfer event have been authenticated [C8092][C8717][C8730].
deliver(pid=pid, proof=proof, entry=entry, token=token, key=key, root=root,
        child_ids=child_ids, seconds=seconds, publish=publish)

# Holder only. Its existing channel calls admit, acquire, groups at their events.
desk = route06.holder06(image=image, live=live, control=control, lease=lease)

# CL812 only, one dispatcher and one invocation per service in its own process [C8712][C8714][C8715][C8716].
once.dispatch06(manager, plan=plan, root=dispatch_root, monitor=monitor,
                seconds=budget, grace=cleanup)
once.service06(site, root=local_root, monitor=monitor, services=services,
               manager_socket=sock, manager_pin=pin)

# Top level of the trusted file, once each in parent and spawned child.
result = route06.supervisor06(__name__, role=role, image=image, live=live, supply=supply)
```

- 来源端与持有端的 process 均为空，持有端 independent 为空，其他端沿用原独立清单和四件增量。原保管方的 lease(seed,event,key,path,pin) 只在对应事件借出非继承父目录描述符、父目录设备和节点、文件的设备、节点、长度、修改和变更纳秒。已有目录身份和原路径表由旧软件常量及对照表约束，实际可借、同代和未耗须由持有人验证 [C7972][C8092][C8097][C8060][C8061][C8312][C8314][C8724]。
- 原来源见证先核许可、来源和保护能力，随后唯一 reserve_batch 给三行颗号、各自新号及原授权与占用字节。六个摘要互异。共享十件只取一次，每颗各取本颗账首、索引和 2915 份投影所需分片。三份投影和同窗承诺核齐才返回三行 prepared，各为颗号、号、绑定原字节。此段不取开发目标或组表。独立岗以原 prior 三行分别核颗号、号、授权与占用摘要。原签定计划由原方提供，本件仅用当前已装类型还原其规范字节。commit 比对独立 review 的原返回，再交旧的 accept 一次，不另走 accept_at_source。两份来源史和 accepted(batch) 分别从独立原账核回 [C8092][C8717][C8721][C8722][C8723][C8755]。
- 先由独立调度在 begin 后按原责任域排他核销。control、observer、vault 各自在 arm 后、就绪前核销并分账，三方全部响应才由 open_group 启动父进程。父与派生子在各自原受信文件顶层分支装入同版程序。process 只用本进程的操作方和监督方身份、三个独立凭据和套接字。父 supply(20261006) 给 plan、watch、lifetime、grace、prepared、prior、accepted。子先回派生准备，到原 _boot 才取 plan、binding_bytes、proof、provider、witness、take、journal、authority、receive_seconds。角色由实际受托方确认。禁止把父端对象或授权带入派生参数 [C8131][C8132][C7972][C8314][C8714][C8715][C8716][C8730][C8732][C8733][C8755]。
- 06 的实际子进程与交付事件成立后才发一份，源端保留原进程及同一批次。现有首颗入口只暴露 06，不能自动进入 07 或 08。续颗需在同批原来源上沿用顺序交付能力，由原持有人保留，不能靠取出内部对象、重建 Batch 或补读实现。后两颗不在本次启动代码内 [C8092][C8131][C8312][C8714][C8717][C8730][N01]。

## 2　实际缺口与当次核对时点 [C8408][C8705][N01]
1. **开始占用以前。** 原负责人准核齐后逐颗办开发 CG(F0)，此次仅准备。统筹需点到实际能给原绑定和排他占用的源保管人、持有原文件和登记凭据的开发读取方、能按原机制启动并独立记账和阻断再授的监督及私存保管方。可沿用各原域已具备的能力。仅凭所列证据，尚未证实这些能力现可调用、私存位置已可交接或原批准已转换为当次真实凭据。本件不要求另造签收或新增账户 [C7015][C8408][C8705][C8712][C8717][C8725][N01]。
2. **同次、形成规范计划之前。** 在原根核实 admin、private 两个固定非嵌套目录的实际设备、节点和授权，填入原计划。原域确认独立方的核销位置不可替换或回滚，调度和三个端点各用自己的非继承目录句柄及独立身份，按原实现核属主及写权限。确认原观察位置、各岗 journal_root、同盘非嵌套的 vault_root 和行政 archive_root 可用。安装号没有核这些实体。授予受控访问时须能使写端关闭后不能重读、不能重授，不能仅靠工作进程自报 [C8714][C8716][C8719][C8720][C8723][C8726][C8731][N01]。
3. **同次、各进程产生时。** 原解释器以 Linux 隔离、禁缓存、禁 site 且不优化的配置启动。以独立装载证据核本次环境、程序来源、根身份、进程出生、真实 PID、UID、GID、套接字对端、超时和失联保护。实际子凭据在子进程存在后核。原持有侧的 admit 核当次请求和独立解锁摘要，对照真实非草稿、颗号和登记原件，先持久占用再 acquire。只有同一流完成整件校验并复位、原见证确认才交 groups。原口每颗一次整件身份核验和 2915 次逐窗限取，共 8745 窗次、去重 2915 窗，仅读前 30 帧平面坐标和有效位 [C7949][C7972][C8092][C8408][C8705][C8715][C8718][C8725][C8726][C8727][C8728][C8729][C8732]。
4. **同次、收口才核。** 06 私件按原名 20261006.cg-dev 排他写一次、同件回读一次。原独立岗核关闭和排除写方、撤读及不可再授，原卷内不覆盖移交，核移交前后标记和同件身份。父端核子真退零、撤读仍在、两岗各自重建账相符，才归档行政 .account、核提交和关闭。不能再读私件来验收，不能把 ACCOUNTED 或发送完成当成独立方全部真退。部分失败保留首占和原证，停报不重发 [C8712][C8716][C8718][C8719][C8720][C8730][C8731][C8732]。

**现有硬编码。** custody2.py 第 33–34 行将操作、监督、控制、观察、保管的 UID 限为五个不同值，三端还须不同 PID。watch30d.py 第 224 行另核三端 UID 各异。服务端复用 check_roles。若原身份已满足，直接沿用。若原域以别的机制提供同等隔离，最小变更是只把上述两处 UID 数量判断改接该机制的独立角色及有效权限证据，保留三端独立进程、逐连接内核对端实核、失联关断、独立留账和防再授。需原岗核定新绑定及受影响的清单、包和上层固定摘要，不能原地跳过。单靠不同进程名或同一身份的多个进程不能证实隔离 [C8714][C8715][C8716][C8718][C8759][N01]。

**原用途名。** 持有端两处沿用 dev 与 scoring 的旧用途字段，原守卫核用途和登记。该字符串没有赋予评分权。仅可用原持有人已能对应本次单臂范围的正式凭据。若没有，由其核清用途映射及对应登记，不能让启动器自造解锁或借旧票。本次不含真实取数、拟合、留出、评分或现场签发 [C8408][C8705][C8725][C8726][C8728][N01]。

### 2.1　批准原问与实现分界 [C8408][C8705][C8766]

下列前四条依原答所指申请说明权限范围。第五条说明安装版实现。负责人指定本岗负责主机与写端，独立方另指。由 CL812 接独立监督是统筹分工 [C7015][C8408][C8705][C8712]。

1. 原答同意“按此范围，核齐后逐颗执行”。真实读取器、三颗来源、私存和独立监督能力须先核齐。原申请第 19 行把来源、投影、授权、预记、运行环境、私域写回和退出交给独立保管与监督核。实际退出及撤读结果只能在相应事件后取得 [C8408][C8705][C8719]。
2. 原问限定 241 原域，06、07、08 逐颗一次。原申请第 7 至 13 行分别限定各颗独立绑定和读取次数。核过原名单后才按键取前 30 帧平面坐标及有效位。每颗原读取器须关闭并交齐覆盖账，上一颗真退、读回和锁定未核符不得交下一颗。并行调度不能解除该顺序 [C8408][C8705][C8719][C8720][C8726]。
3. 原问要求新拟合件单独私存、回读并封存，只出行政回执。原申请第 4 行禁止复用旧锁、旧权和旧产物。原拟合程序第 320 至 375 行由外层提供一次读取器及同步私写回调，写端把回读原字节交 validate_output 逐字比较。其进程内锁不保证跨进程排他。独立岗核写回事实和封存状态，无须另开正文 [C8408][C8705][C8766][C8720][C8716]。
4. 异常、状态不明或覆盖不符即停，留首次占用与首证。原问排除旧封存、留出、评分、推送和其他臂。开发用途的旧字段名不改变这一限制，不能把独立审计解释为第二次业务读取 [C8408][C8705][C8725][C8728]。
5. 原问和拟合函数未指定 UID 数、端点进程数、常驻服务、IPC 类型、目录名或核销文件格式。五个 UID、三端 UID 互异、三个不同端点 PID、四处角色核销、指定目录与同卷移动均属现版工程实现。使用已装程序时仍须按实满足。第 2 节所说的“最小变更”仅指身份判断的改动位置，不能单删比较或以会话名替代对端和权限检查 [C8408][C8705][C8766][C8714][C8715][C8718][C8720][C8731][N01]。

### 2.2　独立会话和独享审计的实际做法 [C8714][C8716][C8718][N01]

- **发前分工。** 统筹独掌原发令记录及共用口，确定本颗。主机岗仅向既有受托启动口交获准的本颗请求。CL812 在独立会话内核既有行政原件，由原域按角色分别提供核销、观察和保管能力，核同一计划、颗号、新号和绑定。按第 1 节原调度接口办。主机岗不得持有或代填独立岗的凭据、审计写柄和核销记录。已有原域执行能力可直接复用，无需另设常驻服务 [C7015][C8712][C8714][C8715][C8716][N01]。
- **各记原账。** 控制端据原授权和占用记许可，观察端从实际读取、投影、写回、关闭及进程退出事件独立留账。沿用 site.read(scope, name) 和各自 journal_root，按角色及计划范围排他建账、追加同步、保留上笔摘要。读端核覆盖时对照原同代记录。终核只用本次 entry 向两个端点索账，各自重建完整回执，核两笔事件不同、回执逐字相同。不可把写端给的总数或摘要抄成独立证据，也不能只凭共用命令日志证明逐窗取用 [C8716][C8718][C8720][C8722][N01]。
- **只读回一次。** 既有保管方用 site.lease 只给本颗一次私写与同步读回。写端关闭后，保管方按同一对象的设备、节点、长度和修改、变更时点核首次写回及句柄关闭，用 site.exclude 排除写方并阻止再授。随后原 withdraw_first 做不覆盖移交，保管方确认落位。原父进程取子进程真退，观察岗核撤读持续有效，双账核符后只归档行政回执并核提交。失败时保留已耗位置，禁止重新开放。用两个聊天会话、改名或复制一份日志都不能阻止原写方再开文件 [C8716][C8718][C8719][C8720][C8731][C8732][N01]。
- **现场尚须能做的事。** 首次占用前由原域确认受托方能独立核发与拒绝重复、原持有人能按已批范围限读、独立方能直接取得原事件并独占保管记录和阻断再读。若现有受托入口已具备这些能力且满足现版身份判断，直接按原口办。若仅能共用同一可任意改账和重开文件的登录身份，独立会话无法补足这个缺口。若已有隔离执行与独享审计能力而仅 UID 数量不符，最小改动是把第 2 节所列两处改接可独立核验的受托角色证据，核定并重新绑定后方可用，不申请增加账户数。本次未证明现场具备或缺少这些能力，也未改代码 [C8701][C8702][C8703][C8714][C8715][C8716][C8718][N01]。

## 3　验收范围、前提与破坏性命令扫描 [C8756][C8757][C8760][C8761][C8762]
- 本件无新增业务测例或现场调用。只静核软件、授权范围与交接对位。未启动新入口、重演旧例或运行统筹的观察脚本。依据表各项只按列明类型核字节或行，未据此验证运行时外部注入。无新的现场读数，无本地应到未到的指定文件 [C8701][C8702][C8755][C8757][N01]。
- E 项首条错误原样保留。第七条本机辅助命令把 program 的子目录当作平级目录，首次在列表开头报路径不存在。原变量诊断后仅改父级层数，保持比较项及预期，另版同范围运行一次退出零。首错、诊断脚本和输出、原因、差异及新版原输出分别留在本目录和 records [C8750][C8751][C8752][C8753][C8754][C8758][C8759]。
- 本轮 Codex 实际命令记录至接口核完共 29 条和四批新文件，扫描原输出和 81 行底单随附。扫描退出零，未发现所列破坏性或远端候选。人工补核的 compile 与 exec 只在未来受托进程内加载固定摘要入口，本轮仅作语法树读取。未递归展开解释器、工具内部和外部供给方。收尾仅新增扫描脚本和命令底单、摘要记录、扫描输出、本交接、第六版文证门的填时、回执及输出。文证门按自身设计读取显式依据。无本轮 SSH 命令或服务器文件范围 [C7943][C8755][C8756][C8757][C8760][C8761][C8762]。

- 上列 29 条为首稿范围。修订段以本会话工具记录手工补列。前提为原申请及回执、原答、首稿与首拒、原入口、原拟合函数、监督及保管代码，支撑第 0、2 节。四次只读命令分别核原摘要与正文、函数位置、写端和监督保管端程序片段。其余为本修订稿新增、运行前摘要和原门核对收尾，工具为本机 PowerShell、文稿写入及原文证门。无新增业务或破坏性命令。无新验收计划或试验，无现场动作 [C8408][C8409][C8705][C8755][C8763][C8764][C8765][C8766][C8716][C8718][C8719][C8720][C7943][N01]。

## 4　采用依据
SUPERSEDED-OK PORT_CG_30G.md 留存首稿，仅作修订依据 [C8763]。
SUPERSEDED-OK CLAIMS_PORT_CG_30G.txt 保留首拒，不作通过回执 [C8764]。
SUPERSEDED-OK gate_h.txt 首次文证门原输出，与原拒并存 [C8765]。
SUPERSEDED-OK cg_single.py 第三版原申请指向的同字节拟合程序，仅核职责边界 [C8408][C8766]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本次第四版核对纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 采用发布七的两行原绑定 [C7013]。
SUPERSEDED-OK OWNER_1308_20261226.txt 原统筹任命 [C7014]。
SUPERSEDED-OK owner_primary29h.json 本人对主机与独立岗的分工 [C7015]。
SUPERSEDED-OK ASK_P09_CG_DEV_ONLY_29O_r3.md 以第三版为唯一已答申请 [C8408]。
SUPERSEDED-OK CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt 第三版的原回执 [C8409]。
SUPERSEDED-OK HANDOFF_P09_30D.md 既有首颗进程内接入依据 [C8334]。
SUPERSEDED-OK CLAIMS_HANDOFF_P09_30D.txt 与同版正文并存 [C8335]。
SUPERSEDED-OK HANDOFF_P09_CONNECT06.md 早期同一入口的装载边界 [C8181]。
SUPERSEDED-OK CLAIMS_HANDOFF_P09_CONNECT06.txt 对应原回执 [C8182]。
SUPERSEDED-OK MANIFEST_Q2.json 原已装主机清单 [C7931]。
SUPERSEDED-OK host_q2.py 主机装载代码，沿用已装版 [C7949]。
SUPERSEDED-OK gate_all.py 使用已核第六版文证工具 [C7943]。
SUPERSEDED-OK DELTA06.json 与监督端写定的增量锚点同件 [C8313]。
SUPERSEDED-OK PORT06.txt 既有接口说明 [C8314]。
SUPERSEDED-OK release06.py 已装主入口，保留原八件逐字节校验 [C8312]。
SUPERSEDED-OK mount06.py 主机装载步骤 [C8132]。
SUPERSEDED-OK p09_load06.py 原首颗装载定义 [C8131]。
SUPERSEDED-OK program_q7.py 主机原装配和原持有对象 [C8092]。
SUPERSEDED-OK link_q5.py 既有装载过程和进程凭据 [C7972]。
SUPERSEDED-OK routes_q3.py 原同名模块隔离及子端参数 [C7932]。
SUPERSEDED-OK CATALOG_Q7.json 软件内既有来源引用，不作实读证明 [C8097]。
SUPERSEDED-OK realbind.py 普通代码只作比对材料，不执行旧入口 [C8060]。
SUPERSEDED-OK REVIEW.tsv 旧版固定的比对表，不是技能发布表 [C8061]。
SUPERSEDED-OK live_30g.txt 统筹原观察只取对应编号 [C8701]。
SUPERSEDED-OK live_30g.py 核同次本岗相关判断，不运行 [C8702]。
SUPERSEDED-OK SW06_30F.md 主机软件实装原交接 [C8703]。
SUPERSEDED-OK CLAIMS_SW06_30F.txt 主机实装交接的填时回执 [C8704]。
SUPERSEDED-OK owner_CG_real_29o.json 负责人对第三版单臂范围的原答 [C8705]。
SUPERSEDED-OK G30_r2.md 独立方有效修订稿 [C8710]。
SUPERSEDED-OK CLAIMS_G30_r2.txt 对应有效稿回执 [C8711]。
SUPERSEDED-OK F30.md 独立调度调用和核销约定 [C8712]。
SUPERSEDED-OK CLAIMS_F30.txt 独立调度原回执 [C8713]。
SUPERSEDED-OK once06.py 独立方专用首颗核销及入口 [C8714]。
SUPERSEDED-OK watch30d.py 独立端原监护及身份判断 [C8715]。
SUPERSEDED-OK services30b.py 独立端原角色进程与账本 [C8716]。
SUPERSEDED-OK source_batch.py 三颗共同来源的原保管次序 [C8717]。
SUPERSEDED-OK custody2.py 共用端点凭据和撤读约束 [C8718]。
SUPERSEDED-OK cg_supervisor_o.py 原计划类型与父端收口 [C8719]。
SUPERSEDED-OK joint_o.py 持有对象与私件回读 [C8720]。
SUPERSEDED-OK junction_o.py 原独立复核返回规范字节 [C8721]。
SUPERSEDED-OK order2.py 两份来源史交叉核对 [C8722]。
SUPERSEDED-OK transfer_o.py 采用原计划规范编码 [C8723]。
SUPERSEDED-OK origin_ready.py 原出处及已批范围锚点 [C8724]。
SUPERSEDED-OK live_q2.py 同名主机与监督程序分域并存，依绝对来源区分，不互换 [C8725][C8730]。
SUPERSEDED-OK holder_o.py 固定目录与字段范围 [C8726]。
SUPERSEDED-OK native_dev_q.py 同流映射接口 [C8727]。
SUPERSEDED-OK guard131_q2.py 原开发作用域检查，仅核代码 [C8728]。
SUPERSEDED-OK reader_ready.py 原开发取窗入口 [C8729]。
SUPERSEDED-OK local29p.py 同卷撤读保管原语 [C8731]。
SUPERSEDED-OK linux_q.py 实际交付与独立终收 [C8732]。
SUPERSEDED-OK bounded_q.py 监督方原派生与退出限制 [C8733]。
SUPERSEDED-OK MODULES_Q2.sha256 原独立软件来源清单 [C8734]。
SUPERSEDED-OK first.json 首次辅助错误原样留存 [C8750]。
SUPERSEDED-OK show.ps1 只打印实际变量 [C8751]。
SUPERSEDED-OK reason.txt 首次路径层次差异原因 [C8752]。
SUPERSEDED-OK paths.diff 仅改层次的差异 [C8753]。
SUPERSEDED-OK lookup2.ps1 同范围更正后的查询原文 [C8754]。
SUPERSEDED-OK route06.py 只供受托方接入现有入口，未部署 [C8755]。
SUPERSEDED-OK scan_h.py 本次命令扫描程序 [C8756]。
SUPERSEDED-OK commands_h.json 本轮原始调用与前提清单 [C8757]。
SUPERSEDED-OK diag.txt 独立诊断返回的实际变量 [C8758]。
SUPERSEDED-OK lookup.txt 同范围修订查询首轮原输出 [C8759]。
SUPERSEDED-OK audit_h.txt 扫描完整原输出，另有退码件与其并列 [C8760]。
SUPERSEDED-OK audit_h_rc.txt 同次扫描外退与运行后摘要，与原输出并存 [C8761]。
SUPERSEDED-OK base_h.tsv 本次前提底单 [C8762]。

```claims
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C8408 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ASK_P09_CG_DEV_ONLY_29O_r3.md | b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370
C8409 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt | ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92
C8334 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\HANDOFF_P09_30D.md | 8cb64630745db75d113e51e1c9af41c7459ad6251b92b55408d2ad86d3ea8759
C8335 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\CLAIMS_HANDOFF_P09_30D.txt | f2cabc01f29fd4348d7347c00105c5072eba761778398423db20c3b056d59126
C8181 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\HANDOFF_P09_CONNECT06.md | b647f203baabb55dd842fdd1b4598f6ac4cc9e49d69041ebaeb0c518fbaa9ee3
C8182 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\CLAIMS_HANDOFF_P09_CONNECT06.txt | 084306f495ad0c2443d9e06c45131398b2232aa01158383720eb4e69b962b256
C7931 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\MANIFEST_Q2.json | 47a7afc66bf2afe395daf1ffb5a329af1ef67935aa87270e68341a0e13cee542
C7949 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\host_q2.py | 490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7
C7943 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C8313 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\DELTA06.json | 1f4d09bb613dd71af6647f69a0a7c2d802ef7f98d272661ad8fecf1e843886fa
C8314 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\PORT06.txt | 5e2eea53077223178b0b05107f3a7be7dae0a8d18aed7cceb71c68f391ce9b22
C8312 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\release06.py | 7353cb447668d348270b340a0d7150d0fb1ecbf5c0265cef6d8da2c056453e32
C8132 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\mount06.py | 26578f752db82c652fe10a24623586ce7d8303ac2c795e693119a2f796e96656
C8131 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\p09_load06.py | 5fc838af2109bf27bfa0d5ecfbff74494dbe446ae0f3f33015fcd3b2ddb25a80
C8092 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\program_q7.py | 4bcb21fae0382c2a85c4a49a2d05b6353f439628ee5ac495b9f6e74548dfc068
C7972 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\link_q5.py | 4a331a47ab6430e845d50aaf8a79004c48712a6c0a1fd9337a1a314588bfa30a
C7932 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\routes_q3.py | de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec
C8097 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\CATALOG_Q7.json | ac1a31ad2e2ad63123b45f4d88a14ff19342ce468fd3915b2ac2dfb081bece55
C8060 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\pdiff_cuda_20261219\setB\cl449\realbind.py | 4975fe41ac15c66761e4be6cf64dc85aceb9126fc5f4287f334b7968eb79bc48
C8061 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\REVIEW.tsv | 3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0
C8701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\live_30g.txt | 94604dc68ddba02f959f3ffe3b326a01b9590652c21cd80189ac3031b60a23ce
C8702 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\live_30g.py | 99274f9f4bd8eabaa900095ad9d4cae72a09cd00f9d593746dd4cfd43a017b32
C8703 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\SW06_30F.md | ca18a382f3952bc904d28661438e996d0df1c46c2258684afdae6d62af3a9e1e
C8704 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\CLAIMS_SW06_30F.txt | 061c39c328260160e65e08e148f1be5e2a37ce8170fc74e8865412f6d12c9a72
C8705 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_CG_real_29o.json | 39c4ba35b2fdbea4eebca9f6c3c01a8ccd07cca00f8f484b446da900884b0760
C8710 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\G30_r2.md | fcc6633b20374ec4f0a32f5c4e98c404ab0f17b59e4791d52b005bdabb00f2b6
C8711 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\g\CLAIMS_G30_r2.txt | 143dc41f10e13516988f214f991db69b146180281b1a0f37e21212b8e286902d
C8712 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\f\F30.md | a9ae489d12fbfb233d5efbe8cffbecd399f98c4d8bc9ad581643ce71c206a73d
C8713 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\f\CLAIMS_F30.txt | 2deee81b3bf8db5fdff79311adfd7f9f11d65eb9130f7dcc42fb9e874adf24b8
C8714 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\f\once06.py | 2fea1666a9f51e28463e617949b755ee0caba084fba73759d2c523b1a38ea65b
C8715 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\step_30d\watch30d.py | 45c0401c1e82ed7509584002aae91091009ca841f7fb83028c4d9a971b0deeef
C8716 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\next_n\cg_ready_o\joint_o\origin2\landing_o\junction_o\step_p\group_source_p\step_q\step_q2\step_q3\step_q4\step_q5\sw02_pc\step_q7\step_30b\services30b.py | aa858a4fe41ef40a1b55c7a5626a749a547b819b8a76085661993b224e4b6995
C8717 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\source_batch.py | 11d986dafe67467751b269399d5b97c3c1552a8f0fb0b4bede6773514e383a60
C8718 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\custody2.py | 48f6b488b3ea4fc845427b5bbff7b5d4561c8675e33764b7afee48c786695b93
C8719 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\cg_supervisor_o.py | dcc37be53d382f88281427b37d72a8e2bce6462d5e7e572251a39f0f4b37c64d
C8720 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\joint_o.py | 05610f013af74f518b23c064309ba51ab123f14826b5964120e6e9cb240a48d5
C8721 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\junction_o.py | 4686837e3d6e2ccb287c47debf01eb5392bfe6ed6b835e7603f3b871fbd3967b
C8722 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\order2.py | 9fc7a1aead2526bfdfa6747d7f049c5ef8b75c2ea503764fbb73a705ab193b0b
C8723 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\transfer_o.py | af1443ea3491bf287e35083db63f5e587ead0abea3b7b667eeff080347ac8019
C8724 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\origin_ready.py | a5dc293c802ae266552aa62bbf9c5bdc384b84c07b833b522a3b98091a73717c
C8725 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\live_q2.py | 590fe712bab04ffe286d1e7136f2e7b91a952747e7d649a561bc69fc2a57391d
C8726 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\holder_o.py | a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a
C8727 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\native_dev_q.py | 98a08261b26be3489194770341597eec0aee7acf7d32562c3f0419714ebf58a1
C8728 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\guard131_q2.py | 26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa
C8729 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\reader_ready.py | 504e2e98fbfd74314ac8bdc21422c184a58857ff966c95b240da140c9abf8571
C8730 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\live_q2.py | b26dab15e2cc654bdeb76ad4a94efc7a0305986f1851701e10388ed0e9810632
C8731 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\local29p.py | c936b420dd50a970ca6cb35d6715b81b523023624ea0e9a6dfe808a8fee871b6
C8732 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\linux_q.py | 462e690fb4d3e7ffc0a2961478aff0d71ef42ef1eae41c8d550f91e5669237aa
C8733 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\bounded_q.py | 12f18c50a9a8dca632df81871c0f8e2ff21fb8e0557b1f26dd41b6091716d2b3
C8734 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\oversight\MODULES_Q2.sha256 | 09029e5bd3db09021c4eb28934028338aa25dcf428f426a09b8e693b175d514f
C8750 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\records\first.json | 7e85f84505901300a1a38e5a2bc5b3da402a8e5fd13d6247ad60043a1d3c2f42
C8751 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\show.ps1 | 13e30c87cce75254722a8e4d83ea4ebb89f8c64ff5e083e0318c208f9d2d4faa
C8752 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\reason.txt | 888720c03b544a58e22558606d7b518148362cd9f3f9c005f4b9cfa3640c42d5
C8753 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\paths.diff | ed6b726a93a9fec9309ccdf88e7ec46a5be376c5075fc73c07c7e6ffa0dd871c
C8754 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\lookup2.ps1 | f1c6cdfce9e55ed7a4a65df066c33eb55de1842b909447af4252d8dfe9df2dc9
C8755 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\route06.py | 3903c4fbb5defb954898a18ae193d4129b8867dcb197c9498ce01f687506cff1
C8756 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\scan_h.py | a576f2ad65987473b816baff6c85212f7b21b16e30b2772ec6639d78e0c86931
C8757 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\records\commands_h.json | 95027dbc40ffe51b6637db9c21cbc23238aecde8468c4fe0683da2c2ecc3ab3f
C8758 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\records\diag.txt | b1e6fc53e00af188e1948b37e5ba1b2a28a06fa82cc4d23d3cf03a42bdd53c88
C8759 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\records\lookup.txt | 9d14d94103d3786daefe794690e45a366ec2136efff8a170be46a71624b44d1c
C8760 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\records\audit_h.txt | bbfc07fa961fa5a49599eba974525f7d848bfe8f458809fa0e74ca6ecb2b121f
C8761 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\records\audit_h_rc.txt | e535660cdf0ba623aba9cea93c1d0185d6133614174ece565ca17db859116386
C8762 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\records\base_h.tsv | 8585adddaa5ceeb3144e46410f65f9f52cf53aeddd0adfcf3509dd6789e95a27
C8763 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\PORT_CG_30G.md | ea59c0c78696aac0b999d1314f24aa869d9a7232b1cd1956939c622dc4f61f54
C8764 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\CLAIMS_PORT_CG_30G.txt | 5417f35964a9c5be3a651d709ba683031f94e233bbff40a276d40ea00edf85de
C8765 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\step_q4\sw01\step_q5\sw02\step_q7\connect06\step_30d\step_30f\swf\g\records\gate_h.txt | dd14d1ca991e503cd9ffa29adf260e2c638b77e597539b5c8530ca52b87c6bcd
C8766 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\program\cg_single.py | 7c33b337283449fda040972c7aa44bc34f882b60f4eaf7759802460784cc0ae6
C6978 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C6979 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 本岗对验证边界、工程接法与未证现场条件的判断。
```
