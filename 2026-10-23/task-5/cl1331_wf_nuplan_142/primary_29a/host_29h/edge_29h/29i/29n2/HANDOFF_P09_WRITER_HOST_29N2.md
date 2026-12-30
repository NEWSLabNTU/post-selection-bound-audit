# P09 主机与写端　29N 接续及 29N2 位置观察 [C1702][C1732][C1734][C1748]
Tier 1 - 限普通软件、本机手例和一次已批只读观察。工程候选可独立核回，无新业务许可 [C1705][C1711][C1734][C1748]。
Action: none
台北 2026-12-29 13:21。**补充分析，非登记终点。** 唯一观察 #12824 于台北 2026-12-29 13:15:56–13:15:57 真退 0，标准错误空，终态 OBSERVED_ONLY。原账户上级在当时可写可进入，拟用新根当时未占。上级路径、设备及解释器与原软件记录对应。已交还短口。没有在站端创建目录、锁、预约、执行新业务或评分 [C1745][C1748][C1752][C1759][C1760][C1761][C1762][C1763][C1797][C1801][C1810][N01]。

**下一接点。** 统筹可用 SOFTWARE56.json 和 init29n2.py 独立核准纯软件部署候选。历史原根不复用。此次观察不保留空根，不证明任何软件已装、持有人已认证或评分可运行。后续实装尚未获准 [C1725][C1734][C1748][C1754][C1786][C1790][N01]。

## 0　第零步、原停点与实缺 [C1701][C1731][C1733][C1747]

原派发、恢复 r2、准备单及观察单的相邻回执、填时后摘要与末行 RESULT: PASS 均符。观察单 20 项原摘要逐项核记。沿第 07 版 research-core、research-analysis 和纪律 v4。仅本岗写端和主机。此前工程令限本机，本轮唯一现场例外是 13:13 观察单指定的只读请求。未将工程任命当成真实数据许可 [C1701][C1702][C1703][C1704][C1705][C1711][C1731][C1732][C1733][C1734][C1747][C1748][C1764][C1772][C1793][C1796][C1810][C1880][C1881]。

逆核理由。29L 写端已经有持久预约，读端当时验证到原游标。CL812 后续 29N 接头已经给出同锁交接的人工依据，不能据此认定原站已有获准位置、持有人或登记。旧安装只提供本岗历史上级与解释器对应，未给本次新根。此前路径错误和恢复单的判断相合。未见与此次分工或只读范围相反的原证 [C1706][C1707][C1708][C1709][C1710][C1735][C1736][C1737][C1738][C1743][C1744][C1745][C1783][C1810]。

|外部出具方|仍需的最小实证|
|---|---|
|统筹及原部署受托端|本次软件版本、位置和一次实装范围的核准，原通道交接，解释器和运行环境对应，以及布置后同一受托端的实际位置、实装回读和部署清单。此次只证解释器本体及上级，不证明外部依赖加载 [C1725][C1734][C1748][C1786][C1810]。|
|原登记方与本岗受托源进程|原登记、绑定、写端身份、源进程启动实例与持有代次、有效区间、同锁撤回和不可重领的生产租约。需在原同步取窗时持有三颗原预测、同窗目标和掩码引用，并能归还。程序不会从旧输出补取或自签 [C1714][C1715][C1716][C1717][C1736][C1738][C1741]。|
|CL812 及原父端回执保管方|独立登记与物理回读、原进程核实及完整回执、主机和源持有两项归还的认证。写端不能代收。门槛涉及科学批准时只接受负责人，当前没有相应授权 [C1705][C1734][C1736][C1748][N01]。|

## 1　29n 唯一入口及验收 [C1714][C1726][C1741][C1776]

受托装载方在独立解释器中用已认证原字节调用 entry29n.load(manifest, members, additions)。原 writer29i.load 按 DEPLOY29I.json 仅接受版本文件及 48 个模块。additions 是 writer29i、producer29i、live29j、cursor29k、reservation29l 五个裸模块名到源码字节的映射。复用同一 file29 和 service_link.Binding，禁止重新装载同名副本。入口脚本本身及清单均另入 56 件核对 [C1718][C1725][C1726][C1727][C1728][C1739][C1741][C1754][C1777]。

唯一调用为下式。各对象由原域注入，不能用本轮人工对象补真实声明 [C1717][C1726][C1727][C1741][N01]。

```python
result = entry.run_once(registration=registration, mutex=mutex, owner=owner,
    snapshot=snapshot, clock=clock, current=current, order=order, observed=observed,
    scope=scope, packs=packs, day=day, services=services, reader=reader,
    host_budget=host_budget, read_budget=read_budget)
```

Registration 依次含 reference、binding、producer、start_ns、end_ns、objects、source、mutex，末三项各为绝对路径、设备号、节点。锁内 snapshot() 返回当下登记、锁对象、源持有人对象、有效写端身份、授权、撤回、停止七项。先核原 current，再核同一进程、登记、锁、主体和时限。各进程各持独立的本进程锁对象，跨进程共用同一文件及锁协议。首窗前的持久预约接原 acquire，单窗正文前再核。禁止持短锁等待独立读端、进入主机投递或递归取锁。归还不清已用标记 [C1714][C1715][C1716][C1717][C1718][C1720][C1724][C1741]。

PLAN_29N.tsv 20 行列出脚本与摘要、来源、基准及单项拒例。首次验收退出 0，18 件前后相同，115 组观察与预期。原 Mutex、Store 类型和生产接头在本机人工目录合用。人工源回调与人工主机的单窗顺序见 first_29n.txt 第 23–25 行。第 77、88 行撤回或停止均只到 head 后归还，错窗拒绝主机投递。没有复跑独立争锁、真实 49 件冷装载、物理回读或任何实际取窗。后置 render29n.render 仅在独立核定实际位置表后可生成检查文本。probe29n.inspect 手例只打开模拟软件，不读业务对象 [C1714][C1717][C1720][C1721][C1722][C1724][C1728][C1730][C1739][C1740][C1741][C1776][C1778][C1779][C1780][C1781][C1810][N01]。

## 2　29n2 初始化与验收 [C1734][C1754][C1786][C1790]

历史上级由原 put241.py 第 5、10、43 行和 s05_241.py 第 6 行定位。未借用旧私域。make56.py 只从旧清单及本次固定增量导出 56 个相对位置和摘要，49 个原成员加清单、写端装载、生产、同窗转换、游标、预约及入口共 7 件。首次生成退出 0，PC 清单逐字读回一致，软件实装仍需独立批准 [C1725][C1734][C1745][C1753][C1754][C1758][C1782][C1783][C1784][C1785]。

独立核准后可供受托端接入的函数为 collect_software(plan, read_approved) 和 install(plan, payloads, observed=observed, approved_sha256=approved_sha256)。前者只由原软件持有人按清单供字节。后者的 observed 是原观察 stdout 字节，摘要由外部独立核定。先核软件全体和现场即时观察，再排他创建新根。已占、位置变化、内容不符或部分失败时停止并原地保留。无原地恢复、补发或重用入口 [C1734][C1752][C1754][C1761][C1786][C1788]。

根内 software 放 56 件，source 与 objects 初始空，admin 只放未持有的 mutex。原 Mutex 要求文件长度至少 1，故仅写一个 NUL 字节。无业务标记。受托端成功才返回两个私域字节串，首件 layout 含 host、roots 和 software，第二件含根与管理目录的实际路径、设备、节点、56 项回读位置与摘要、观察和清单摘要。根与锁身份必须由同一受托端在实装后取证。登记方独立确证后才可对 layout 使用既有后置观察，不能由站端自报取得业务权限 [C1718][C1720][C1734][C1739][C1740][C1786][C1790]。

PLAN_LOCATIONS.tsv 与 PLAN_29N2.tsv 分别记录清单生成和 10 项接入验收。原脚本和预期先固定，首轮 34 组观察退出 0，10 件运行前后相同。观察函数用人工文件系统和解释器手例。安置函数只对本机人工字节、人工位置运行，覆盖已占拒绝及原内容未变、锁字节、无业务件、56 份回读和后置请求结构。Linux 下的实际权限、目录同步和软件交付未测。未在站端试写 [C1753][C1754][C1784][C1785][C1786][C1787][C1788][C1790][C1791][C1792][C1794][C1810][N01]。

## 3　#12824 只读收据与范围 [C1747][C1748][C1763]

统筹单独交口，本岗无本单已发、撤回或在途记录。原审查结果和 20 条依据逐一核符，先验 2035 字节请求、原固定主机与账户、首句设备帮助、收件规则、本机手例和号位。PLAN_OBSERVE.tsv 的正常帧通过，改退出值、改流摘要或截短请求均被拒。只从本机包装器的日志目录按原规则计号，预计未占号 12824 与实际相同。本岗未查他人进程，未重办其他作业 [C1704][C1747][C1748][C1749][C1752][C1755][C1756][C1789][C1793][C1795][C1796][C1797][C1798][C1799][C1801][N01]。

|原件|实核|
|---|---|
|发送与留底|原请求字节见 parent29n2.sh，原元记录采用发送字节摘要。包装器另以 Windows 文本换行保存 request.txt，去除 CRLF 差异后与发送原件逐字相同。两摘要分别保留 [C1749][C1752][C1760][C1763][C1797][C1810]。|
|双流与退出|stdout.txt 只有行政观察，stderr.txt 空，meta.json 记真实退出 0，外层也退 0。原口收件及本地校验均通过。原始时点和五项摘要分别见 observe_after.txt 与相邻原件 [C1760][C1761][C1762][C1763][C1797][C1799][C1801][C1810]。|
|位置|原账户上级设备 2065、节点 33751041，当时 owned_wx 与 absent 为真。仅在该次时点新根未占。原解释器版本 3.10.22，路径同 put241.py 第 10 行，本体摘要同 phase.py 第 148 行。未核依赖包、主机服务或持有人凭据 [C1745][C1752][C1759][C1761][C1810][N01]。|

## 4　原始异常、前提文件与破坏性命令扫描 [C1704][C1801][C1810]

- 首次尝试的内存显示辅助程序把两个摘要映射当字符串截取。原显示片段、原值、范围、两版和差异分别保留。只对原 13 条缓存命令和相同的显示输入再显示一次，映射转为文本，不变任何实质判断 [C1765][C1766][C1767][C1768][C1769][C1770][C1771]。
- 第 16 条原 PowerShell 命令漏定义 peer，使 Get-Content 的 mx 展开为 /mutex29j.py。只输出了前一件原准预约代码，误指路径不存在，没有读到该处内容，后续检索未执行。立即停报。统筹恢复 r2 仅准按原完整地址和摘要接续。保留首证及差异，恢复单 C4968 所指原锁源码先核符，再读原未完成的两项，未访问误指路径第二次 [C1720][C1731][C1732][C1735][C1772][C1773][C1774][C1775][C1801][C1810]。
- 第 E 条工具自修。初版审计于第 100 行统一按第三列取摘要，PLAN_LOCATIONS.tsv 在第二列，PLAN_OBSERVE.tsv 在第三列。留下初次原输出和退出 1，原值诊断显示两个脚本的登记值均与原摘要相符。另存范围和差异，仅按 sha256 表头取列并更名输出。同一底单、原比较数和预期全量审计一次，退出 0。没有重发观察或重跑工程例 [C1753][C1782][C1789][C1795][C1801][C1802][C1803][C1804][C1805][C1806][C1807][C1808][C1809][C1810][C1811]。

底单 records/commands_29n.json 由本会话 Codex 命令和新增补丁生成。分列 99 件前提、背景与工具及用途，55 条命令、29 件补丁新增文件、133 件本机人工文件。原样扫描 records/audit_29n_r2.txt 覆盖命令头、补丁范围、两份代码差异和新增程序调用。唯一远程为第 49 条 #12824，记录目录下 request.txt 全文、stdout.txt 第 1 行、stderr.txt 空及 meta.json 第 1–10 行。共用索引仅包装器按原设计追加，本岗未读。没有应有而未找到的本轮 PC 文件。外部实权和实装证明仍缺，未以猜测目录或现场枚举寻找 [C1749][C1752][C1760][C1761][C1762][C1763][C1801][C1809][C1810][C1811][N01]。

手工补齐未覆盖调用。entry29n.py 第 51–61 行按绑定编译装载的生产路径没有运行。check_29n.py 第 109 行与 check_29n2.py 第 39 行只加载固定的工程模块。check_observe.py 第 87 行仅数原日志目录名。parent29n2.sh 内嵌 Python 第 55 行仅写标准输出。初始布置的排他写入仅在人工目录调用。扫描未递归展开原依赖、解释器和工具内部。快照后仅有底单生成、审计、输出、表头原值诊断、差异与重审、本文及 v6 核验回执和对应读回。无新增远程操作 [C1719][C1741][C1752][C1776][C1786][C1787][C1789][C1801][C1805][C1808][C1809][C1810][N01]。

## 5　版本采用依据 [C1704][C1719]

SUPERSEDED-OK CLAIMS_DISPATCH_PRIMARY_29N.txt 原工程派发的填时核回 [C1701]。
SUPERSEDED-OK DISPATCH_PRIMARY_29N.md 仅沿第 3 项写端分工 [C1702]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 取指定第 07 版技能身份 [C1703]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 取现行核对纪律全文 [C1704]。
SUPERSEDED-OK owner_primary29h.json 原角色任命和评分权限边界 [C1705]。
SUPERSEDED-OK P06_P09_NEXT_29L.md 沿用原生产方接头范围 [C1706]。
SUPERSEDED-OK HANDOFF_P09_COMBO_29L.md 仅界定旧读端已覆盖内容 [C1707]。
SUPERSEDED-OK CLAIMS_HANDOFF_P09_COMBO_29L.txt 作旧读端覆盖范围的旁证 [C1708]。
SUPERSEDED-OK HANDOFF_P09_RESERVATION_29L.md 保留同代持久预约来源 [C1709]。
SUPERSEDED-OK CLAIMS_HANDOFF_P09_RESERVATION_29L.txt 核回该预约交接 [C1710]。
SUPERSEDED-OK owner_primary_29n.json 工程继续办理的行政依据 [C1711]。
SUPERSEDED-OK reservation29l.py 原跨进程预约实现 [C1714]。
SUPERSEDED-OK cursor29k.py 原顺序游标 [C1715]。
SUPERSEDED-OK live29j.py 原同窗引用转换 [C1716]。
SUPERSEDED-OK producer29i.py 原生产入口 [C1717]。
SUPERSEDED-OK file29.py 原主件写入及源标记工具 [C1718]。
SUPERSEDED-OK gate_all.py 沿用原 v6 总入口 [C1719]。
SUPERSEDED-OK mutex29j.py 恢复单点名的原互斥实现 [C1720]。
SUPERSEDED-OK registry29i.py 保留原登记依赖 [C1721]。
SUPERSEDED-OK supply29i.py 仅作原锁的导入依赖 [C1722]。
SUPERSEDED-OK claim29i.py 仅使用既有 Store 类型构造人工锁 [C1724]。
SUPERSEDED-OK DEPLOY29I.json 沿用核过的原 49 件计划 [C1725]。
SUPERSEDED-OK writer29i.py 沿用原单次装载程序 [C1726]。
SUPERSEDED-OK host29h.py 原主机守卫 [C1727]。
SUPERSEDED-OK service_link.py 原绑定类型 [C1728]。
SUPERSEDED-OK reader_edge29h.py 仅作互斥模块的普通依赖 [C1730]。
SUPERSEDED-OK CLAIMS_RECOVERY_PC_PRIMARY_29N_r2.txt 取恢复 r2 原核回 [C1731]。
SUPERSEDED-OK RECOVERY_PC_PRIMARY_29N_r2.md 只裁定本岗路径错误 [C1732]。
SUPERSEDED-OK CLAIMS_PRIMARY_BIND_AND_PREP_29N.txt 初始化范围旁证 [C1733]。
SUPERSEDED-OK PRIMARY_BIND_AND_PREP_29N.md 仅沿第 2 项软件候选范围 [C1734]。
SUPERSEDED-OK stop_path_29n.json 保留误指原路径的首证 [C1735]。
SUPERSEDED-OK HANDOFF_P09_RELAY_29N.md 取对端已交联调范围 [C1736]。
SUPERSEDED-OK P09_ENDPOINTS_29J.md 保留原职责边界 [C1737]。
SUPERSEDED-OK HANDOFF_P09_ENDPOINTS_29J_r2.md 取同窗来源原交接 [C1738]。
SUPERSEDED-OK render29n.py 保留已核定的位置表生成接口 [C1739]。
SUPERSEDED-OK probe29n.py 仅为布置后另核的候选 [C1740]。
SUPERSEDED-OK entry29n.py 原写端唯一入口候选 [C1741]。
SUPERSEDED-OK WF7B241_INSTALL_A01_r2.md 只作原账户位置的历史依据 [C1743]。
SUPERSEDED-OK CLAIMS_WF7B241_INSTALL_A01_r2.txt 原安装行政核回 [C1744]。
SUPERSEDED-OK put241.py 原解释器和上级文字依据 [C1745]。
SUPERSEDED-OK CLAIMS_P09_HOST_OBSERVE_29N.txt 单次观察令旁证 [C1747]。
SUPERSEDED-OK P09_HOST_OBSERVE_29N.md 唯一只读现场令 [C1748]。
SUPERSEDED-OK ssh_log.py 原指定记录口 [C1749]。
SUPERSEDED-OK parent29n2.sh 本次原发送字节 [C1752]。
SUPERSEDED-OK PLAN_LOCATIONS.tsv 位置表计划只覆盖计划生成 [C1753]。
SUPERSEDED-OK SOFTWARE56.json 本次独立布置计划 [C1754]。
SUPERSEDED-OK p09_probe_29n.py 统筹对固定请求的原审查范围 [C1755]。
SUPERSEDED-OK p09_probe_29n.txt 统筹原审查输出 [C1756]。
SUPERSEDED-OK s05_241.py 仅证旧父级路径 [C1758]。
SUPERSEDED-OK phase.py 原解释器摘要对照 [C1759]。
SUPERSEDED-OK request.txt 本号 Windows 文本留底 [C1760]。
SUPERSEDED-OK stdout.txt 本号原行政输出 [C1761]。
SUPERSEDED-OK stderr.txt 本号原错误流 [C1762]。
SUPERSEDED-OK meta.json 本号原时点和真退 [C1763]。
SUPERSEDED-OK step0_29n.txt 原工程派发第零步留痕 [C1764]。
SUPERSEDED-OK view0.js 保留初版内存显示调用 [C1765]。
SUPERSEDED-OK view1.js 仅修正字典的显示 [C1766]。
SUPERSEDED-OK view0.txt 首版显示异常 [C1767]。
SUPERSEDED-OK view_raw.txt 对象原值诊断 [C1768]。
SUPERSEDED-OK view1.diff 仅列显示差异 [C1769]。
SUPERSEDED-OK view_scope.txt 声明工具修正范围 [C1770]。
SUPERSEDED-OK view1.txt 内存显示另版输出 [C1771]。
SUPERSEDED-OK step0_recovery.txt 仅恢复与初始化派发核对 [C1772]。
SUPERSEDED-OK path_fix_29n.diff 补读范围差异 [C1773]。
SUPERSEDED-OK read_recovery_29n.ps1 恢复单点名的显式路径 [C1774]。
SUPERSEDED-OK read_recovery_29n.txt 恢复后未完成段原输出 [C1775]。
SUPERSEDED-OK check_29n.py 原主机手例 [C1776]。
SUPERSEDED-OK addition.diff 仅对写端三个新增程序 [C1777]。
SUPERSEDED-OK PLAN_29N.tsv 写端手例首轮计划 [C1778]。
SUPERSEDED-OK before_29n.txt 写端 18 件运行前记录 [C1779]。
SUPERSEDED-OK first_29n.txt 写端第一份验收记录 [C1780]。
SUPERSEDED-OK after_29n.txt 写端同次外退及运行后记录 [C1781]。
SUPERSEDED-OK make56.py 普通位置清单生成工具 [C1782]。
SUPERSEDED-OK parent_basis.txt 原行政核对与目录状态 [C1783]。
SUPERSEDED-OK make56.txt 位置清单首次生成结果 [C1784]。
SUPERSEDED-OK exit56.txt 清单生成出口证据 [C1785]。
SUPERSEDED-OK init29n2.py 单独保留的初始化候选 [C1786]。
SUPERSEDED-OK check_29n2.py 仅人工目录初始化 [C1787]。
SUPERSEDED-OK initialization.diff 仅对初始化新增程序 [C1788]。
SUPERSEDED-OK check_observe.py 原口收件绑定检查 [C1789]。
SUPERSEDED-OK first_29n2.txt 独立初始化手例输出 [C1790]。
SUPERSEDED-OK after_29n2.txt 初始化手例外退 [C1791]。
SUPERSEDED-OK before_29n2.txt 初始化手例运行前固定依据 [C1792]。
SUPERSEDED-OK observe_step0.txt 仅本次站端观察令 [C1793]。
SUPERSEDED-OK PLAN_29N2.tsv 新增初始化手例计划 [C1794]。
SUPERSEDED-OK PLAN_OBSERVE.tsv 观察收件手例计划 [C1795]。
SUPERSEDED-OK observe_before.txt 本次发前原证 [C1796]。
SUPERSEDED-OK observe_after.txt 真退后原号收件 [C1797]。
SUPERSEDED-OK rc_before.txt 发前工具退出 [C1798]。
SUPERSEDED-OK rc_after.txt 收件工具退出 [C1799]。
SUPERSEDED-OK commands_29n.json 取本次两段及唯一观察的底单 [C1801]。
SUPERSEDED-OK audit_29n.py 保留首版列号误判依据 [C1802]。
SUPERSEDED-OK audit_29n.txt 原首拒记录完整保留 [C1803]。
SUPERSEDED-OK scan_exit_29n.txt 初版扫描退出 1 的证据 [C1804]。
SUPERSEDED-OK raw_plan_columns.py 诊断仅读取原值 [C1805]。
SUPERSEDED-OK raw_plan_columns.txt 表头与原值诊断输出 [C1806]。
SUPERSEDED-OK audit_column_scope.txt 先固定解析修正范围 [C1807]。
SUPERSEDED-OK audit_columns.diff 取列及输出名差异 [C1808]。
SUPERSEDED-OK audit_29n_r2.py 原底单完整复核 [C1809]。
SUPERSEDED-OK audit_29n_r2.txt 原样附上最终扫描输出 [C1810]。
SUPERSEDED-OK scan_exit_29n_r2.txt 重审退出证据 [C1811]。

```claims
C1701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29N.txt | e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64
C1702 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C1703 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1704 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1705 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C1706 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_P09_NEXT_29L.md | 9878618d2c98e1c4a3213b0df53872c6cfcc8bf1b83f2f7d383c015ee8af8363
C1707 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29l\HANDOFF_P09_COMBO_29L.md | c48c08096ff3ed718eda03e819721339b275e6d8e300d123419efb86f108000b
C1708 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29l\CLAIMS_HANDOFF_P09_COMBO_29L.txt | 471e5571f35e12f00f6d67ce8a6df7f7d1893247a231c8932c534d32afee4396
C1709 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29l\HANDOFF_P09_RESERVATION_29L.md | 899ffc025a766302606962743962384828da930d560fad0eadee8238b48ac1e6
C1710 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29l\CLAIMS_HANDOFF_P09_RESERVATION_29L.txt | a820d76d305c40960db199ce4b6a4f6ec6b66a06b69c87de3545fa87a5ada090
C1711 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C1714 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29l\reservation29l.py | 2eb884796c862338652709a0c494e17f95b9f157fcca3f93d0077edccfddc797
C1715 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29k\cursor29k.py | d9440c4dcf77c086121fa5bcbff373bc5e1397ac1194e90c962ff4883136ce29
C1716 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\live29j.py | 3a7a76306ecbb4e457ffbc5cec4da46541dfbf47bf479d7b47279a90186859b8
C1717 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\runtime\producer29i.py | ae6ea17f37f6341559a1850064d3c526bec769790de6d64ed71351eab9c77bd4
C1718 | sha | T5\cl1331_wf_nuplan_142\primary_29a\file29.py | a3512fe5db650d5e349564707357264447c094aefef0753177024a0bfcb66205
C1719 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C1720 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29j\mutex29j.py | 5fd370a78e160377bb6e6c96a2bde18045e79566208c7657bcae6ddc9c25aa41
C1721 | sha | T5\cl_mainline_coord_resume_20261226\takeover\reg29i\registry29i.py | 6817457af0714ab7a617b98e3224180884636d5e00b4170f321c5d30a810a722
C1722 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\next_r2\supply29i.py | ffd2d810b250f9d543de76752061b1cd07ca6f4ce9d011b41a485330c306306f
C1724 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\claim\claim29i.py | 332b76f5f3024964ef14f55fcadfec84a260549e8d67f16832e013d169948d3a
C1725 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\DEPLOY29I.json | 34d4aad6b6757ea15d1e44764febdcdd1092ad0c0e9c00bbf91454aef9df59d7
C1726 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\next\writer29i.py | a18b0efb3ffcf22493dca0eed2c0d2dbb961a19d583d269d28a90c63ec09fd7e
C1727 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\host29h.py | 6478df60a0acfb63f4cdda2688b15fa3dc74280b6646a1ad959599873016dc65
C1728 | sha | T5\cl1331_wf_nuplan_142\evidence_link_pc_1228\service_link.py | 054f5e2ba3c6be05e7b665c7a19164ac4962dbcaf46da98ab6f2918f6069fc5b
C1730 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\reader_edge29h.py | bf631bfed39ee001b532b4ad44a4dc50545807bc01cf1dbc7990d9a95bf408b5
C1731 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECOVERY_PC_PRIMARY_29N_r2.txt | 01124a9729cec8600023bcb78bfa121727f6a9e81e735121eda0c2d60850c288
C1732 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECOVERY_PC_PRIMARY_29N_r2.md | a1e442faeb173709c03271498c959402cef184be2061e57e0845ea0d8f841709
C1733 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_BIND_AND_PREP_29N.txt | d5696f6f4cf82a1d0365e4faf484eedbe0adcff98cee331ad13ac43b4f387fbb
C1734 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_BIND_AND_PREP_29N.md | 74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287
C1735 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\records\stop_path_29n.json | 7ff0a27844f0d2f592a298e3d3167dcd6d0ec2b6796d90beebf25a5104396412
C1736 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29n\HANDOFF_P09_RELAY_29N.md | bc67e9cfc8d2ea042605de38d5c2311da462244d6ab6d37306d7e3d60e98f8d2
C1737 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_ENDPOINTS_29J.md | 7bd627ae2da17daa26db511337fbb61b826ecf4fcffaf33a59906204adcaf936
C1738 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29j\HANDOFF_P09_ENDPOINTS_29J_r2.md | ced4c8cd0078515e262382783ec797a77ce4c696a100ccd191f0f77d04c56ccc
C1739 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\render29n.py | 4874e15244bda47c41ac4204fdbbc639a2cb0607e13151840dd427af641c7e9e
C1740 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\probe29n.py | 3b5f821bd0047161b69e6b827e5963fd18fad22797c34b602e16b96d01ded13c
C1741 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\entry29n.py | 7b698185726c2079735efd14bb32459387bdffda5ba605a0e6b20949c1473ae3
C1743 | sha | T5\cl_mainline_operations_20261222\WF7B241_INSTALL_A01_r2.md | 47acb96c516a5335e11548a9966cbc5a95ac6e1f8c0ed7e84b7917d6a72745d3
C1744 | sha | T5\cl_mainline_operations_20261222\CLAIMS_WF7B241_INSTALL_A01_r2.txt | 0ed821cad0d785ac513e8d8fc06a29a0ac09c0b8fb5fb1451fe3c48fb21d5bcc
C1745 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\install01\put241.py | fd9c4d57b26c80663ef57aa3271a34e41ff7f3cf036c50996d20ad2dc374260c
C1747 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P09_HOST_OBSERVE_29N.txt | 9947bcd9c887b55bec2c55cd06d32c690f11a25c72d7de403fe04c69ef8d8031
C1748 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_HOST_OBSERVE_29N.md | 899c2b1434f30fc03da39f7b671d0ce19fb14fad83d038ae77e3d004892d8126
C1749 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C1752 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\parent29n2.sh | 788c8769e2281fa0174f27e02ec0e0e87c3b3d8e77d0e37978cca02d2ebaac75
C1753 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\PLAN_LOCATIONS.tsv | 6a4fffc17f485c16073d6ca85e7a79967f95cbd92bcbbf78230dc41f466ed532
C1754 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\SOFTWARE56.json | c66878293d1ef7678c6c39214decedcd4d8e33311f48401cab492d22113102c2
C1755 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p09_probe_29n.py | 6dff7011a218148d35df5602a6a2ddfce759603c7b9befbf3ae5f9b698d893e4
C1756 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\p09_probe_29n.txt | 368ba0544e345a4833548fe48dc339b7d0b1f9fa818674cdcc700a885ac949c2
C1758 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\s05_pc01\s05_241.py | a830a9803654692fe452c592c7b65b411bf14ee8ca0e51c245fb4ff06d63d490
C1759 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\phase.py | 0e5b94b219a6e4971a8fdb0c57658ecc47931c892b3ea6160ca9daa7923263fa
C1760 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12824_10.4.42.241\request.txt | 74ba58bcb9a2bc5ee8c42b1ea964a5934983ab066971570cfb399323489a6b2b
C1761 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12824_10.4.42.241\stdout.txt | 5c0b5059eebc3cde9448552bd5b493702048acfcf12f25f79123e98270f2aeaf
C1762 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12824_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C1763 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12824_10.4.42.241\meta.json | 39aee6954d10b55527c738c0d959652c8fcc73f0508339d85a6211688774ea57
C1764 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\records\step0_29n.txt | 49dc834d1565bdc222e49c30ef31cabb08fbe528b87392e271ad8a3514aedc1c
C1765 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\records\view0.js | b8702be487885e8661fbc846138e83b2be0b8a52fe4e1871b8b8c277a8aaf3e2
C1766 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\records\view1.js | 239c5cf64f45a26bfc82516af68c3d46384e2e293793774a0b066ca370d80de6
C1767 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\records\view0.txt | be7731a4a382c62cb4d93508966a7414fe8b4151dedc6955292fb6973dd056c7
C1768 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\records\view_raw.txt | b429bb781bd71d8f7307d3150eb8ce3f78e3d17f8a95e31b6212db4595d12c77
C1769 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\records\view1.diff | d17dfaf03afa084fec8faaff6712e080a7ee8873b174b0f1718044d0d2804cb0
C1770 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\records\view_scope.txt | 47bfe622f30cfd4091646230b23a920def8e2c1188ee526d894ec0a6d960c53b
C1771 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\records\view1.txt | 7dc8d3108fcf0eb6ca074c95809d2797f105aa3ab9dfa65038dd9d0e950a3a2d
C1772 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\records\step0_recovery.txt | 6e67260f0fc855f24f88222f67ae3568b46d6cf9550bcc15291ae4f1b85a4fd4
C1773 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\records\path_fix_29n.diff | 27134f8022eaa9f9fb5b376f6a82e71bc1f9cba7bd2c070ce3373bdeeceeb5c2
C1774 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\records\read_recovery_29n.ps1 | dc699489b82524ad3b880dd6dbc95f52290d1a5ffbd3187c7678c20fea51ad52
C1775 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\records\read_recovery_29n.txt | a9c52b04de1b38f57bcffbcd69d2da7720ad0276b721778bd0999eb6572d8519
C1776 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\check_29n.py | d809bc6e4e0cadcc95b03ff002768046addaaec780a4c5d7fee327204896d8ca
C1777 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\addition.diff | acf898e3d78a4e441abfb9d5c05d77420289126f9a06536ea508ccd402f69d51
C1778 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\PLAN_29N.tsv | 5d95c2b0f191a34da77578c11d7a915cbc9d5251c671996dc8e24057817ed1f1
C1779 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\records\before_29n.txt | b74b7851c4baf027e1163064781e370d0f8b24b618531300f5eaa27f77c54e65
C1780 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\records\first_29n.txt | aa30b3a89fe29890d8fcce3103f5b611f5932989beeafa0e4dede03042f9bce1
C1781 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\records\after_29n.txt | 567a1cba38f727c15e4782a48e5f0ba11ce04d4ff46d07bec6973cb8906b1b46
C1782 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\make56.py | 61305e9c5975f65be75a002525057bae381ddbd560b0d22201cd36b311f0f036
C1783 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\records\parent_basis.txt | 17bdbf0d9be395b6b828002b7d309df19318dc610cf88aa5ab0a5c6e43b6790e
C1784 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\records\make56.txt | 230156e7009943d25c5f78f4b18a43aa51a3b7ebd92c9a7d0fd353c58c0145ab
C1785 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\records\exit56.txt | 20cb28be93faf309d6521c420edc79571d907885fcc9578cd44b751e8bb6f9b3
C1786 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\init29n2.py | acd67501ada8e1a1989ae92b2a36033256935a8862ae44c568178ec7cbc6c926
C1787 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\check_29n2.py | 8ebbf802a339a3575c9bab69015b18ec3022999ec7a35ad45c2311303828eeef
C1788 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\initialization.diff | 0de75bffcf1650c696faf714ee144a7fb09b0769a260a8152c4258442cd154d2
C1789 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\check_observe.py | 449c88aa62bdf864eb53e097522eb47f4d04f6f20e48e9e8a47f3733b7ae25a5
C1790 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\records\first_29n2.txt | 5cbb0cf13a99d0b7d0c8c361d5c001492b06688d9a908651a670328262c6ff1a
C1791 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\records\after_29n2.txt | a914804709d823d8832442daea0b6879223b49a3fae668f0315d189e670baca2
C1792 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\records\before_29n2.txt | 58dd09000c5dc452db9a717ddb42f090cec93abc6609a7ded6dfa336bb9582f5
C1793 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\records\observe_step0.txt | ae263f90931bcff4483693b049ba5d20e21e4c7386583a0fe0ea08207784cd28
C1794 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\PLAN_29N2.tsv | c38f222894a40a1465f593f9290c1c3dfa9ecd46b87409d3c2de5a05329bb078
C1795 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\PLAN_OBSERVE.tsv | b9167a3b4996e8e1878a03d613dc97b2c26ea3b374e7e752a6eab4a7d6bee263
C1796 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\records\observe_before.txt | df9fda5c892690557c499f7ede411b9fa673b0ca2bcedb8725eb8b62695a8459
C1797 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\records\observe_after.txt | 8b4577213370a729dd2db3f9a7e380edb57b74878798acb43677bd1f28c1ce99
C1798 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\records\rc_before.txt | 1806b55df0ee7b2fd55d60aa5d746c0f568e09d5cd7a8a1f0b3d95bf8960386b
C1799 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\records\rc_after.txt | 5066418c58bf215d261450aa2cf8e67c7d8d9ae81c0c0f200538ce08ecfe06cc
C1801 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\records\commands_29n.json | 8ac141b412da7b86f748cb655b2f7b703068d5050cb4dc7773285a1ab3d1ae4c
C1802 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\audit_29n.py | b50fd8b9805f11da83595e889d491af50e0cb3812d2a7775520b9766f2a4b6dd
C1803 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\records\audit_29n.txt | 12adcc86810e5266168cda5fe1de2c8a7a8c6bfff0502701adb1a483fa598186
C1804 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\records\scan_exit_29n.txt | bdc01a2016c6ebf90ef6770e5f9a8f65d5cf5b941973dd1f762a8348ebea9ba3
C1805 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\raw_plan_columns.py | 1e2ae1a59c47828a55d8bd4779ae1ec92a4ff2777205e76b3f9df891c6dbe876
C1806 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\records\raw_plan_columns.txt | d1453b52459c45ca76f8f42ab1fa0ac4af42b63d2df06be81014c18332a841f8
C1807 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\records\audit_column_scope.txt | 508a866afe3cdb19d9f8aab837d927e0eff690fd73236ced56d7b2dd25758a35
C1808 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\audit_columns.diff | 41ff10ebd70687861a2d9aa6ecb0a484c285c6838b6f7b6bc59e7e20e7eac3aa
C1809 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\audit_29n_r2.py | 876d0ae42b27f40863b7a009c89d72a060e18bc744ea78ca4c4a60fdb7327abc
C1810 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\records\audit_29n_r2.txt | de3f54bfdf2c7a087df567a8951923b14d12ab29276bcf2e35d8f5b30c43a4db
C1811 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n2\records\scan_exit_29n_r2.txt | cf38ec5fca247a7a553e338dcaca03f11d8af1bfc3581e9d8d09f190f416436e
C1880 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 1 | contains "research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"
C1881 | line | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 2 | contains "research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"
N01 | nocode | 本岗范围、交口和未覆盖声明。仅一次指定的 241 位置观察，其余为本机工程，未实装、未领真源或处理研究数据。
```
