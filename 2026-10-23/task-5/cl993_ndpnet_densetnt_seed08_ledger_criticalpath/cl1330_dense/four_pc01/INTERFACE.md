# 四组汇总的原岗接法

仅供复核。提取标识 DenseTNT-CL1330-T1-a01-four-r3，实验号仍为 DenseTNT-CL1330-T1-a01。PC 版没有命令行自动调用，未在真实环境验证。原件和 six_anchor_pc01 均未更改。旧单摘要方案不适用。

## 交接

- 原保管人确认收齐两端零退、三颗闭合、主补签收、最新执行指示、唯一 241 槽和未发未撤回。使用既有行政交接中已认证的完整 #10458 收件 SHA 和原 configuration SHA。不能从候选数据倒填，不能用前缀或合成中的假值。receive.py 第147行的 receive_once(config=...,receipt=...,preconditions=...) 为未来唯一原岗入口，工作目录 T5，以原隔离 Python -IB 运行。preconditions 的 11 个事实必须由原岗现场如实提供。软件只作格式、固定来源、同号绑定及交接一致性检查，不独立裁定调度、历史身份或收件已获批准。禁止重调首收或读取旧表。
- 仅在接令后由该入口核准主线已给的 1939 字节、24 键指纹件，默认不接收可选路径。本轮没有接触此件。原主表由主线按名称取 B/N6_S0/S_S0/W1/W2/W4，对应 C_eval/N6/S/W1/W2/W4。four.py 第98–125行按成员名和字段核对原始有限点值，拒绝布尔，不假设列位置。restricted_summary 和 joint 是同源双份核对，均须对上各自的 24 格。restricted_summary 用于第四组，joint 另核第四组，取联合比值、普通照搬、原缺对名单和 receipts。不把同源核对当作独立认证。
- 原 241 根 /home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1。仅五份 JSON 与 reader-journal/closed-20261006、closed-20261007、closed-20261008 各一次，三个同名 .done 只 lstat。不得另开目录内容。按原号、reader、configuration、stage 和三份 seed 原字节 SHA 核对，不查其他日志或汇总，不补验整条链。没有任何站点写入。原口受限账户新建独占 EVENT 为一次性门，私有日志和 EVENT/four.json 为两处受限收件，只有通过返回结构和绑定检查才落 four.json。所有异常保留锁，禁止重发。不向工作区打印内容或逐格指纹。
- 固定授权依据为 OWNER_DENSE_FOUR_20261222.json、DENSE_SUPPLEMENT_SCOPE_20261222_r3.md、DENSE_FOUR_AUTH_REFERENCE_20261222_r4.md 及其相邻回执。原 SSH 审计、主机校验、保管人 ACL 沿原 exit_log 与 owner_only。正式请求摘要取决于实交行政绑定与指纹，未在本轮制作。

## 字段核源

相对 join30/tree/cl436_womd_reader_implementation。k31_cl1027/cl1257_main/main_candidate_CL1318.py 第192–219、234–301、303–315、357–378行。k31_cl1027/cl1084_g/candidate/reader_r2.py 第213–226、301–346行。k31_cl1027/cl1114_h/projection/projected.py 第209–284行。s12/records/cl885_candidate_and_A/candidate/dev35/womdr 下 common.py 第13–34行、items18.py 第188–200行、wrappers.py 第180–209、232–264、442–451行。原登记身份见 join30/tree/registrar24.py 第84–105、161–172行。

- 第一组保留原支持、空池数、抑制和未定义。H/E、Hcomb/E 取原字段，联合取 mean_of_ratios。
- 第二组按原 pair 两方向精确选表，均值原前 2000 抽 P95 和名义 P9875，目标上界与比值只取点。T 取已存原 A98（20000 抽，98.75%），缺入向留空。只保留已存 missing_pairs，不反推缺方向。
- 第三组保留窗间两种秩相关、窗内均值与剔除、相同动作和同弃、原 07 界下来源有动作的三类计数及六方向换出、换入、交互三项均值。禁极值、分位数、自向和完整分解。
- 第四组按 cl298/cl298_core.py 第207–235、299–303、351–381、384–406、434–443行与 cl259_core.py 第29行固定 13 臂。N6、S 只用 W4、W1，不把 W2 当臂。N6-1se 保留原附加臂身份，不作新增认证。所有点与带均直接取已存值。
- 缺可选项留空，抑制保留，不作补算。关键身份、原摘要或 24 点缺失和不符即停止。失败只回固定字段名，不能定位时只报 schema 或 custody。

## PC 模拟

从 T5 用 python -IB 运行本目录 synthetic.py。内存 Linux 文件描述符、目录元数据、SSH、Windows ACL、日志、时序和凭据均为替身，执行了请求中同一段 Python，不启动远程解释器。早期模拟缺少 sys.dont_write_bytecode、sys.float_info 和虚拟路径 parent，均在替身侧补齐。实站文件权限、原接收账户、真实指纹及数据仍未实测。
