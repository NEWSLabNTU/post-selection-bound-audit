# P06 首笔独立环境测量与交接　30L [C9578][C9579]
Tier 1 - 原 118 环境岗交原统筹。仅开发 06 的 01_s06_f3 独立行政测量 [C9602][C9605][C9606][C9043]。
Action: none
台北 2026-12-30 14:38。本笔第 12902 号，包装器和 SSH 实退均为 0。台北 14:33:36 在本会话先行交还共用短口。原接收器通过，实测包在 records/P06_JOIN_12902.json，SHA-256 为 54ad31baa01bb609d41c58e3b212e7ec2651bd899fe39ce812ca6570c541b575。授权位为假。本次未办理判定、评分、签发、预约或核销 [C9587][C9628][C9633][C9634][C9635][C9643][C9657][C9658][C9659][C9673]。

## 第 0 步　两阶段的授权 [C8903][C8904][C9100][C9101][C9578][C9579]
- 沿第七版两技能和纪律 v4。先核相邻回执存在、末行通过、填时后正文与所记摘要。早先只在本机绑定，统筹独核后另交本笔正式令。受理为台北 2026-12-30 的 14:30 至 15:30，左闭右开。交口在 14:31:17。 P12 的时段和实测均未替用。负责人原判定决定与本件测量权限分开 [C7012][C7013][C6720][C6721][C9580][C9581][C9600][C9601][C9602][C9500][C9501][C9553][C9619][C9672]。
- 发前按本件 35 项文件逐件核对，另有 1 项计划标识。所列 15 项来源及命令与原入口一致。只核本会话和包装器目录名取号。未见本笔先发、重复、冲突或撤回证据。末号 12901，预计 12902 未占。核发前摘要、首句静默帮助、设备计算禁用和窗口有效。未见与派发理由矛盾的原证 [C9582][C9583][C9607][C9608][C9609][C9610][C9611][C9614][C9615][C9618][C9620][C9621][C9622][C9623][C9624][C9625][C9626]。

## 第 1 节　程序与唯一入参 [C6730][C6731][C6732][C9422]
- 由原 pack_join_j.py 的 bind 绑定 P06_JOIN_30J.sh.in。保管方给定的是路径 UTF-8 字节的摘要，核值见 records/bind_30l.txt 第 84 行。旧模板偏移 14740 处唯一 18 字节占位换为 58 字节，前后缀逐字节一致，无回车或残余占位。随后发前以原 15 项来源复成模板，独立重绑并核最终字节 [C9420][C9421][C6882][C9502][C9503][C9504][C9505][C9508][C9509][C9510][C9513][C9557][C9611][C9612][C9613]。
- 实发 P06_JOIN_30J.sh，24181 字节、107 行，SHA-256 为 40449877ecd723aa4df2bd2b4371f9ca44ea80aae9e38dc566dc40dc0d5dbb8c。原相对路径和完整命令见 records/bind_30l.txt 第 91 行。实际命令、控制台原输出、用时和退出码留 records/issued_p06m_l.json，同号时间见 meta.json。均按受托范围留存。命令已经用完 [C9422][C9506][C9507][C9511][C9512][C9551][C9604][C9627][C9584][C9589][C9667]。
- 原程序按设计导入获准软件、核设备和目录元数据。控制根逐级检查，指定日志仅取常规文件、身份、长度、写权和前后一致性。未打开日志正文、业务输入或历史实物。未动在途作业 [C9603][C9605][C9617][C9514][C9515][C9516][C9674][C6730]。

## 第 2 节　原号和观察 [C9585][C9586][C9587]
- 台北 14:33:19 至 14:33:22。实际帧起止纳秒为 1798612401500948770 和 1798612402741220487。原包装器将请求留为 CRLF 文本，留存 24288 字节与核准 LF 原字节逐行核符。原 meta.json 共 10 行，stdout.txt 单行 8191 字节，stderr.txt 空。标准输出 SHA-256 为 709eace80407b52a656c1b4aac8b24a0b82a9c791ee8fed47131ef0c6ccedf53。原命令、记录、控制台、两流、两级退出与同窗取样按 receive_join_j.receive 核回 [C3895][C6732][C9588][C9589][C9590][C9591][C9629][C9630][C9631][C9632][C9633][C9636][C9637][C9638][C9639][C9640][C9641][C9642][C9652][C9659]。
- 两轮采样时间为 1798612401734425918 和 1798612402740672221 纳秒。home 两次可用 192854065152 字节，写扇区数均为 2496496280。evo 两次可用 147715256320 字节，写扇区数均为 3449539900。短间隔内两卷写增量均为零。未代填扣项或选定主备 [C9653][C9654][C9655][C9656][C9554][C9555]。
- 工作解释器和 21 个模块与 06H 参考完全相符。控制目录模式 0700，可写可进入，两次检查均无 attempt。保管方仍独核保护、未用和独占。原包给 disks、runtime_observed、log_meta，另带 control、时间窗、compact、origin 和假授权位，不自出独立收据 [C5811][C6315][C6730][C9644][C9645][C9646][C9647][C9648][C9649][C9650][C9651][C9519][C9556]。

## 第 3 节　有效性与受理输入 [C9431][C9432][C6123]
- 接收器同时限定包装器时刻和站端帧。实际准入用 volume29j.py 第 92 至 125 行的独立证明，须满足 start ≤ 首轮 < 末轮 ≤ 决定时刻 < end，均为纳秒，且 fresh_at_handoff 与 disjoint 均真。没有默认延寿。命令超时 90 秒、两轮间隔 1 秒和估算时长各有用途。不得将本笔沿用于下一步 [C9517][C9518][C9521][C9522][C9523][C9512][C9515][C9540][C6110][C6100][C6101]。
- 统筹已完成初始对账。首步 receive_first 复用其 initial、authority 和本次 log_meta、disks，接齐同组独立的 receipt、projection、origin、group，核两端末号、长度、前缀与站端身份。costs 由保管方给已齐的 charges，分列 obligation、dev、kind、total、reflected，另接 estimate 的成本、时长、来源和 proof 对 disks、keeper、estimate 的原件绑定。未反映的承诺不得当零。软件另以原 runtime_expected 和本次 runtime_observed 同组异收据核对。上述依据在原域衔接，无需重取本次观察 [C9603][C6111][C9524][C9526][C9527][C9528][C9529][C9530][C9531][C9532][C9533][C9534][C9554]。
- 正式受理时再接本笔受限执行单及独立核准的用途件、issue 和 lease、真实回读请求。final_inputs 不签发。review_first 仍核相同用途和运行时、六项批准与回读标识、主备及日志去向、历史和当次的 path、size、mtime_s，以及 checks 和保管人当时的独占、无冲突、未用和无在途。已有软件及初始对账沿原证。正式执行单、实际业务回读、历史属性和保管证明均未由测量生成，也未据此声明缺失或过门 [C9119][C9315][C9316][C9552][C9520][C9525][C9535][C9536][C9537][C9538][C9539][C6129][C5046]。

## 第 4 节　首拒和订正 [C9426][C9427][C9570][C9571]
- P06 的 30K 原稿把同一行中的竖线一并用于引注。只将 purpose06_k.py 第 170 行的两个标志拆为分引。保留首拒和诊断，差异见 records/c9343_l.diff，原程序、原 25 项和预期未改，未重测。交 HANDOFF_ISSUE_30K_r2.md 和相邻通过回执。办理方及独核方仍沿 CALL_ISSUE_30K.txt 第 25、29 行原接口 [C9130][C9131][C9132][C9133][C9134][C9548][C9549][C9550][C9423][C9424][C9425][C9541][C9542][C9543][C9544][C9117][C9118][C9127][C9381][C9383][C9426][C9427][C9428][C9545][C9546][C9547][C9315][C9316]。
- 另一笔第 12900 号首稿将内层字段直接列为全长摘要，原门拒绝。经统筹同意，除填时外只改第 11 行引注，指向原 receive.py 第 45 行和 records/receive_30l.txt 第 42 行。原值和外层文件不动，差异见 records/citations_p12_l.diff，另版 HANDOFF_P12_30L_r2.md 附通过回执。未复测或重做原接收 [C9497][C9498][C9499][C9671][C9592][C9593][C9594][C9660][C9661][C9662][C9663][C9664][C9665][C9666][C9415][C7107][C9570][C9571][C9572]。

## 第 5 节　验收计划、前提文件与命令底单 [C6734][C6735][C9043][C9044]
- 原计划按 A 至 E 合计 37 项已验。沿用 PLAN_JOIN_30J.md 逐项的程序版本、原预期和正反例。范围含单路径替换与错摘要拒绝、控制根与占用拒绝、软件和卷与身份漂移拒绝、原口回执与错号拒绝、同源投影与回读冲突拒绝。发前只核原程序及本次路径，实退后只收同号原件。没有重跑替身或业务 [C6733][C6734][C6735][C9043][C6881][C9616][C9582][C9583][C9585][C9586]。
- 附本会话 records/scan_30l.txt 与 records/scan_p06m_l.txt 原底单，按行标前提、背景或工具。前段 38266 至 38602 含第 12900 号和本机绑定，后段 38603 至 38854 有 33 条 shell、34 条工具调用和 10 条编辑记录，事件口径重叠，未解析行为空。后段只有第 38744 行为本件实际发站，其他命中为原文、代码或检索表达式，未见删除或发信号。第 12902 号留存 request 第 1 至 107 行、meta 第 1 至 10 行、stdout 第 1 行，stderr 空。包装器按原设计追加索引，未开索引或别号。截止后补列本底单回读、本稿、原文证门、相邻回执及 records/gate_HANDOFF_P06_BIND_30L.txt 和各自摘要。无另行声称应有而缺失的文件 [C9433][C9434][C9478][C9479][C9480][C9481][C9484][C9595][C9596][C9667][C9668][C9669][C9670][C9675][C7012]。

SUPERSEDED-OK P06_MEASURE_30L.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C9578]。
SUPERSEDED-OK CLAIMS_P06_MEASURE_30L.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9579]。
SUPERSEDED-OK HANDOFF_P06_JOIN_30J.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C9043]。
SUPERSEDED-OK P06_JOIN_12902.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C9587]。
SUPERSEDED-OK P06_JOIN_30J.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8903]。
SUPERSEDED-OK CLAIMS_P06_JOIN_30J.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8904]。
SUPERSEDED-OK P06_ISSUE_PREP_30K.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C9100]。
SUPERSEDED-OK CLAIMS_P06_ISSUE_PREP_30K.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9101]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK P06_AUTH_30J.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6720]。
SUPERSEDED-OK CLAIMS_P06_AUTH_30J.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6721]。
SUPERSEDED-OK step0_p06m_l.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9580]。
SUPERSEDED-OK step0_p06m_l.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9581]。
SUPERSEDED-OK before_p06m_l.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9582]。
SUPERSEDED-OK before_p06m_l.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9583]。
SUPERSEDED-OK probe_join_j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6730]。
SUPERSEDED-OK pack_join_j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6731]。
SUPERSEDED-OK receive_join_j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6732]。
SUPERSEDED-OK P06_JOIN_30J.sh 只引用本单指定原版及其对应角色，旧许可不沿用 [C9422]。
SUPERSEDED-OK bind_30l.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9420]。
SUPERSEDED-OK bind_30l.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9421]。
SUPERSEDED-OK P06_JOIN_30J.sh.in 只引用本单指定原版及其对应角色，旧许可不沿用 [C6882]。
SUPERSEDED-OK issued_p06m_l.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C9584]。
SUPERSEDED-OK meta.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C9589]。
SUPERSEDED-OK receive_p06m_l.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9585]。
SUPERSEDED-OK receive_p06m_l.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9586]。
SUPERSEDED-OK ssh_log.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C3895]。
SUPERSEDED-OK request.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9588]。
SUPERSEDED-OK stdout.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9590]。
SUPERSEDED-OK stderr.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9591]。
SUPERSEDED-OK RUNTIME_06H.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5811]。
SUPERSEDED-OK REFERENCE_06I2.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C6315]。
SUPERSEDED-OK window_30l.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9431]。
SUPERSEDED-OK window_30l.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9432]。
SUPERSEDED-OK volume29j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6123]。
SUPERSEDED-OK desk29j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6110]。
SUPERSEDED-OK P06_VOLUME_ORDER_29J.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6100]。
SUPERSEDED-OK CLAIMS_P06_VOLUME_ORDER_29J.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6101]。
SUPERSEDED-OK receive06.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6111]。
SUPERSEDED-OK CALL_ISSUE_30K.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9119]。
SUPERSEDED-OK entry29.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6129]。
SUPERSEDED-OK admin_link.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5046]。
SUPERSEDED-OK HANDOFF_ISSUE_30K_r2.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C9426]。
SUPERSEDED-OK CLAIMS_HANDOFF_ISSUE_30K_r2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9427]。
SUPERSEDED-OK HANDOFF_P12_30L_r2.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C9570]。
SUPERSEDED-OK CLAIMS_HANDOFF_P12_30L_r2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9571]。
SUPERSEDED-OK HANDOFF_ISSUE_30K.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C9130]。
SUPERSEDED-OK CLAIMS_HANDOFF_ISSUE_30K.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9131]。
SUPERSEDED-OK gate_HANDOFF_ISSUE_30K.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9132]。
SUPERSEDED-OK diag_c9343_k.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9133]。
SUPERSEDED-OK diag_c9343_k.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9134]。
SUPERSEDED-OK fix_c9343_l.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9423]。
SUPERSEDED-OK fix_c9343_l.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9424]。
SUPERSEDED-OK c9343_l.diff 只引用本单指定原版及其对应角色，旧许可不沿用 [C9425]。
SUPERSEDED-OK purpose06_k.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9117]。
SUPERSEDED-OK review06_k.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9118]。
SUPERSEDED-OK accept_issue_k.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9127]。
SUPERSEDED-OK gate_HANDOFF_ISSUE_30K_r2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9428]。
SUPERSEDED-OK HANDOFF_P12_30L.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C9497]。
SUPERSEDED-OK CLAIMS_HANDOFF_P12_30L.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9498]。
SUPERSEDED-OK gate_HANDOFF_P12_30L.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9499]。
SUPERSEDED-OK citations_p12_l.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9592]。
SUPERSEDED-OK citations_p12_l.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9593]。
SUPERSEDED-OK citations_p12_l.diff 只引用本单指定原版及其对应角色，旧许可不沿用 [C9594]。
SUPERSEDED-OK receive_30l.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9415]。
SUPERSEDED-OK receive.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7107]。
SUPERSEDED-OK gate_HANDOFF_P12_30L_r2.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9572]。
SUPERSEDED-OK PLAN_JOIN_30J.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C6734]。
SUPERSEDED-OK CLAIMS_PLAN_JOIN_30J.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6735]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_JOIN_30J.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9044]。
SUPERSEDED-OK accept_join_j.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C6733]。
SUPERSEDED-OK resume_e1_j.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C6881]。
SUPERSEDED-OK scan_30l.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9433]。
SUPERSEDED-OK scan_30l.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9434]。
SUPERSEDED-OK scan_p06m_l.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C9595]。
SUPERSEDED-OK scan_p06m_l.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C9596]。

```claims
C9578 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_MEASURE_30L.md | 6ddc18f021f43038a6e8ab5d339c4d15a82189f1743d3fceea4acaa39d889075
C9579 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_MEASURE_30L.txt | 5af3a0547ff583021d3b5256dc61a2798c1438c3dd598b6687fccea3ea604ab2
C9602 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\step0_p06m_l.txt | 12 | contains "统筹批准原 118 环境岗一笔"
C9605 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\step0_p06m_l.txt | 17 | contains "只按原两轮间隔一秒"
C9606 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\step0_p06m_l.txt | 18 | contains "只收原限定单行行政输出"
C9043 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P06_JOIN_30J.md | 9201c97146f986b70fcdd01644fc9fc9a3cef3f0db19ef49a798a25550ee2a82
C9587 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\P06_JOIN_12902.json | 54ad31baa01bb609d41c58e3b212e7ec2651bd899fe39ce812ca6570c541b575
C9628 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 89 | contains "wrapper return observed= 0"
C9633 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 98 | contains "wrapper time"
C9634 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 99 | contains "SSH exit observed= 0"
C9635 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 100 | contains "number observed= 12902"
C9643 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 109 | contains "authority observed= False"
C9657 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 123 | contains "P06_JOIN_12902.json observed="
C9658 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 124 | contains "SUMMARY original receiver accepted"
C9659 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 126 | contains "RESULT: PASS"
C9673 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_p06m_l.txt | 96 | contains "RELEASE 12902"
C8903 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_JOIN_30J.md | 8ca2fd08a3466cd1346d7939754836e6d4f93ab0b8572b4205167e2c62fda3c5
C8904 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_JOIN_30J.txt | 3ca9ecdf04313c5d1b8e01d4521c10fd53ae6b88f9715fff0f445a39bad51bec
C9100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_ISSUE_PREP_30K.md | 3b9a5b75dfbc204d674a0447a0eb4564193a2858aad5cbf6fb7fa107541554d8
C9101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_ISSUE_PREP_30K.txt | 3837e27c1085d0145363f4a4bf63adf753bfeeb9018631a5b9b10a23b216b05e
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C6720 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_AUTH_30J.md | f97d2c1c18461a7c672fbc786bad1cecd1ee7a14a048a2928ff9adf40d090672
C6721 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_AUTH_30J.txt | 2360c4e548130b2f3ee8922665f98eeb8981f4543449dc2b53f9dba0509fa41a
C9580 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\step0_p06m_l.py | 2322d2d81441b1b5d6029fa52e61f8dff66ca43ebb514381287e12b5dea240a9
C9581 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\step0_p06m_l.txt | a5fdd7b3a01b69bfa0c89be11b751b0a0df24c04e064eea39ba0a6437ec24232
C9600 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\step0_p06m_l.txt | 4 | contains "last observed= RESULT: PASS"
C9601 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\step0_p06m_l.txt | 6 | contains "recorded SHA observed= True"
C9500 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\bind_30l.txt | 82 | contains "HANDOVER 38373"
C9501 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\bind_30l.txt | 83 | contains "approved binding observed= True"
C9553 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\bind_30l.txt | 286 | contains "one template slot bound offline"
C9619 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_p06m_l.txt | 124 | contains "order handover row"
C9672 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_p06m_l.txt | 95 | contains "HANDOVER 38684"
C9582 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\before_p06m_l.py | bc14fb3bd3b2ac0583aa7850b79fe532db88f1108688e8a2b00ddfd2ccfa7c4b
C9583 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_p06m_l.txt | 078ec066330af565bd090be9504844f4b692f2af152f751984f7056908a49b33
C9607 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_p06m_l.txt | 10 | contains "bound count observed= 35"
C9608 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_p06m_l.txt | 11 | contains "P06_JOIN_30J.P1-P3"
C9609 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_p06m_l.txt | 82 | contains "exact command observed="
C9610 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_p06m_l.txt | 84 | contains "source pins independently named observed= True"
C9611 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_p06m_l.txt | 85 | contains "source count observed= 15"
C9614 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_p06m_l.txt | 116 | contains "nvidia-smi --help"
C9615 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_p06m_l.txt | 117 | contains "no GPU compute observed="
C9618 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_p06m_l.txt | 123 | contains "independent review 5"
C9620 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_p06m_l.txt | 125 | contains "prior submit in session observed= []"
C9621 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_p06m_l.txt | 127 | contains "next 12902"
C9622 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_p06m_l.txt | 129 | contains "unused observed= False"
C9623 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_p06m_l.txt | 131 | contains "pre-send C9207"
C9624 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_p06m_l.txt | 132 | contains "pre-send C8715"
C9625 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_p06m_l.txt | 134 | contains "valid slot observed= True"
C9626 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_p06m_l.txt | 137 | contains "RESULT: PASS"
C6730 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\probe_join_j.py | 76ed299b48052c1df1eae043b5252a1744215925fc900f8a4eea2e0cb8c870fb
C6731 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\pack_join_j.py | 18a78166cee2dc9224acb6900d4d7a31b46b9a89263ad9c4e597159ceada439e
C6732 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\receive_join_j.py | ca6199c03f8a3fbca8578bc888074235025036f31ef0683ae85b14978eac4c99
C9422 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\P06_JOIN_30J.sh | 40449877ecd723aa4df2bd2b4371f9ca44ea80aae9e38dc566dc40dc0d5dbb8c
C9420 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\bind_30l.py | 84f9b5dfc5e51cb3e1d8fc959fe818ed3ad4fe39ddd30cc1afbce253be51bf9a
C9421 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\bind_30l.txt | 187eaf23df0c73d561ab39e6efa8111b21a53f3f547e5891f26c8da6398a6d9f
C6882 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\P06_JOIN_30J.sh.in | c7991e9e893c7fc68a45abd6da0e4224386e4a370bba1c8a897c2a3658554d29
C9502 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\bind_30l.txt | 84 | contains "path string UTF8 only observed="
C9503 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\bind_30l.txt | 85 | contains "original slot count observed= 1"
C9504 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\bind_30l.txt | 86 | contains "exact prefix and suffix, one change observed= True"
C9505 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\bind_30l.txt | 87 | contains "(0, 0, 1)"
C9508 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\bind_30l.txt | 92 | contains "CHANGE offset 14740"
C9509 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\bind_30l.txt | 285 | contains "final readback observed="
C9510 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\bind_30l.txt | 288 | contains "RESULT: PASS"
C9513 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\pack_join_j.py | 111 | contains "def bind(draft, draft_pin, real, real_pin)"
C9557 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\pack_join_j.py | 117 | contains "custodian_path"
C9612 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_p06m_l.txt | 114 | contains "template observed= True"
C9613 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_p06m_l.txt | 115 | contains "confirmed actual request observed= True"
C9506 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\bind_30l.txt | 90 | contains "24181 bytes 107 lines"
C9507 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\bind_30l.txt | 91 | contains "COMMAND python -B"
C9511 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\pack_join_j.py | 66 | contains "DEST ="
C9512 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\pack_join_j.py | 67 | contains "--timeout 90"
C9551 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P06_JOIN_30J.md | 22 | contains "拟用的 T5 相对路径"
C9604 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\step0_p06m_l.txt | 15 | contains "--timeout 90"
C9627 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 88 | contains "terminal command observed="
C9584 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\issued_p06m_l.json | 369d0445113a9976e3473d03e26615518d975a2f2a6a532ae7bb222ea8913f52
C9589 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12902_10.4.42.241\meta.json | dc84cf42a92c342aa8757a741df3d3a264d956379f41b52fb658bdc08c935452
C9667 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_p06m_l.txt | 48 | contains "P06_JOIN_30J.sh --timeout 90"
C9603 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\step0_p06m_l.txt | 13 | contains "禁止打开内容或写入"
C9617 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_p06m_l.txt | 121 | contains "log identity, never opened observed= True"
C9514 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\probe_join_j.py | 16 | contains "Never open it"
C9515 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\probe_join_j.py | 63 | contains "interval_s=1"
C9516 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\probe_join_j.py | 70 | contains "authorization=False"
C9674 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_p06m_l.txt | 97 | contains "No stream content of private log"
C9585 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\receive_p06m_l.py | 7a1763c301c4b25a4bcf118655560aecc9c471b8aeacd05c2138d2cd324291be
C9586 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | d1b791182e8e8a3d1ebe8cc85c2f276e75099d1dd789b8497ff0d39b470ce4eb
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C9588 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12902_10.4.42.241\request.txt | 9536030555f4d691bded7adfe149dac90261a59d42e481b92a013abf3891d686
C9590 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12902_10.4.42.241\stdout.txt | 709eace80407b52a656c1b4aac8b24a0b82a9c791ee8fed47131ef0c6ccedf53
C9591 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12902_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C9629 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 91 | contains "lines 107 bytes 24288"
C9630 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 93 | contains "lines 10 bytes 393"
C9631 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 95 | contains "lines 1 bytes 8191"
C9632 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 97 | contains "lines 0 bytes 0"
C9636 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 101 | contains "original LF digest observed="
C9637 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 102 | contains "request retained observed= True"
C9638 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 103 | contains "stdout observed="
C9639 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 104 | contains "stderr observed="
C9640 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 105 | contains "empty stderr observed= 0"
C9641 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 106 | contains "single frame observed= 1"
C9642 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 108 | contains "receiver origin observed= P06_JOIN_30J/12902/"
C9652 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 118 | contains "FRAME ns"
C9653 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 119 | contains "evo available_bytes 147715256320"
C9654 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 120 | contains "home available_bytes 192854065152"
C9655 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 121 | contains "evo available_bytes 147715256320"
C9656 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 122 | contains "home available_bytes 192854065152"
C9554 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | 6 | contains "每小时至多 10 GB"
C9555 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | 7 | contains "268435456"
C5811 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\RUNTIME_06H.json | a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5
C6315 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\REFERENCE_06I2.json | ac280e3f3b9cde2a53af9c9f12f552d374624203f3b4229d6bbdff2507265eef
C9644 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 110 | contains "packets returned observed="
C9645 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 111 | contains "approved runtime exact observed= True"
C9646 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 112 | contains "runtime module count 21"
C9647 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 113 | contains "attempt_absent observed= True"
C9648 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 114 | contains "writable observed= True"
C9649 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 115 | contains "searchable observed= True"
C9650 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 116 | contains "CONTROL mode 0o700"
C9651 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_p06m_l.txt | 117 | contains "metadata only observed= True"
C9519 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\receive_join_j.py | 83 | contains "'disks','runtime_observed','log_meta'"
C9556 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\receive_join_j.py | 84 | contains "# No self-receipt"
C9431 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\window_30l.py | 9b2f69b4dd303dfd4b5845947ba057b55f15e3306baa39d6f1c2f3e6bbcd3950
C9432 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\window_30l.txt | f8a85365cf76c630fbe48094dceba0c1958cb2a1430e69ab138631b513c09915
C6123 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | aa061b41c2e0bdbabd03a4bf1869770c4d08f6a532f1febb38290bb403a1fa6f
C9517 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\receive_join_j.py | 30 | contains "a<=b<=c<d"
C9518 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\receive_join_j.py | 71 | contains "sample_window"
C9521 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 94 | contains "No default lifetime."
C9522 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 112 | contains "fresh_at_handoff"
C9523 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 119 | contains "<= now_ns < end"
C9540 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 84 | contains "evidence for every step"
C6110 | sha | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad
C6100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb
C6101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_VOLUME_ORDER_29J.txt | 5c67993fa75a14c38ccf133d303d67e98d26d2c5697839b6c9e444b12a961263
C6111 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33
C9524 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 176 | contains "'initial','log_meta','costs','disks'"
C9526 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 80 | contains "receipt projection origin group"
C9527 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 145 | contains "recipient custodian pc_log_id origin evidence group"
C9528 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 146 | contains "pc_log_id pc_head station_head station_log"
C9529 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 154 | contains "heads"
C9530 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 189 | contains "receipt"
C9531 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 214 | contains "PAIR_ONLY"
C9532 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 220 | contains "obligation dev kind total reflected"
C9533 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 108 | contains "'estimate', estimate"
C9534 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 120 | contains "duration_ns"
C9119 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CALL_ISSUE_30K.txt | 0f92379d5827979e203777a0dd01490a57223fe55f82f8f7d780b4e9e76dc974
C9315 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CALL_ISSUE_30K.txt | 25 | contains "packet = maker.issue"
C9316 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CALL_ISSUE_30K.txt | 29 | contains "approved_gate_ref = checker.review"
C9552 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P06_JOIN_30J.md | 24 | contains "final_inputs"
C9520 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\receive_join_j.py | 91 | contains "'issue','lease'"
C9525 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 195 | contains "approved, received, checks, historical, current"
C9535 | line | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | 103 | contains "six_pins"
C9536 | line | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | 108 | contains "owner_pin"
C9537 | line | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | 118 | contains "'path','size','mtime_s'"
C9538 | line | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | 125 | contains "'exclusive','womd_clear','unused','in_flight'"
C9539 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 98 | contains "womd_clear"
C6129 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8
C5046 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C9426 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_ISSUE_30K_r2.md | 923091991111964ab18bfd306943701937ac648d60de43f96def2c2efdb57e16
C9427 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_ISSUE_30K_r2.txt | 6623e08370c03bbdf67718161288b1f036ff2ed1c796123770fd14bab2a528cc
C9570 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P12_30L_r2.md | e63baa962c49486316f5f15d7ba0fce9e0ca3c4d6f003e091bca9b12cae96afa
C9571 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_P12_30L_r2.txt | fd23af609bd78987767e4140c90d81ecbd92d1e9a00b89c261d365eb1e09b883
C9130 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_ISSUE_30K.md | 9780d50ed45fe5ba56e4fabd0a0940670b09cd5272027f9ea2928096aa83ce6a
C9131 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_ISSUE_30K.txt | 229aa107f7f2fcc021f4c33f3b7f47c8d04c1b0e5483083f3a3d566e63bba981
C9132 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\gate_HANDOFF_ISSUE_30K.txt | 985324c2bab128f158429c9ea3ddd713e1bdb1c83e9276304bbb6d209a64957b
C9133 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\diag_c9343_k.py | 3eb01751358593b76f1828689a3dc6038708346aa47b43aecd60df13a1c8d0f6
C9134 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diag_c9343_k.txt | 8821f747f962c170808161347355d2d87d19723d3ccc31dec0097c42e460a96d
C9548 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diag_c9343_k.txt | 12 | contains "SOURCE 170"
C9549 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diag_c9343_k.txt | 17 | contains "LITERAL BAR FIELDS 144"
C9550 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diag_c9343_k.txt | 27 | contains "RESULT: REFUSE"
C9423 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\fix_c9343_l.py | b734235c7e8eaee816580a35897afad49af4c4218705bf89790ac73a1c0dd0d3
C9424 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\fix_c9343_l.txt | 78896c13a15f0b1dfe74e1a9b0f5d13945078e80531731f67e5637e6c7029943
C9425 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\c9343_l.diff | 783d163eaac78d6c069a763c64a5a77d8078831c69133ac7538290fddac1dbe4
C9541 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\fix_c9343_l.txt | 41 | contains "first refusal observed="
C9542 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\fix_c9343_l.txt | 44 | contains "citation-only outside timestamp observed= True"
C9543 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\fix_c9343_l.txt | 46 | contains "one source line covers both observed= True"
C9544 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\fix_c9343_l.txt | 73 | contains "no program change"
C9117 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\purpose06_k.py | 9c35fd5363d6bc41710fbdd3ec697dbcd3d35ccabfd29ba8f6010aa819ce774d
C9118 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\review06_k.py | 6257195e7637e61c9038d3874d0d13511585d80d219876284980f4deaf5f09ba
C9127 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_issue_k.txt | 0a4864c63180d4fb2131738b54582e95d70c771093b3c2b98db8efdb685757e5
C9381 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_issue_k.txt | 78 | contains "SUMMARY 25 planned fixture checks"
C9383 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_issue_k.txt | 80 | contains "RESULT: PASS"
C9428 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\gate_HANDOFF_ISSUE_30K_r2.txt | 6d9ff3073c733d4cd49f49552c5c099f6b94bf37bb5d062ef347f888742dab10
C9545 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\window_30l.txt | 4 | contains "last observed= RESULT: PASS"
C9546 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\window_30l.txt | 6 | contains "recorded SHA observed= True"
C9547 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\window_30l.txt | 418 | contains "RESULT: PASS"
C9497 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P12_30L.md | 053e48943d7cb9ce5b4961aa29d1cc8c7d70971ce69d470ca9ecd243b8429dd1
C9498 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_P12_30L.txt | 3468005485dc8d7404f9ad586e0e6b34034a8843fa8e2352197b0d852100b227
C9499 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\gate_HANDOFF_P12_30L.txt | 27a2cba3e07f09b8b48342b806f0fcb34030fd6df9c0ba89b8986e36534d598f
C9671 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_p06m_l.txt | 94 | contains "HANDOVER 38676"
C9592 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\citations_p12_l.py | a3a3fbdf1337247746f616f1c3f5f90268f3e48612ef8d9fbed796c2c6ea90ba
C9593 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\citations_p12_l.txt | 4156a53ab071c695f1675fba22112fa084c2c4e1e5fd52080c26b6e36ebe6d3d
C9594 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\citations_p12_l.diff | ee9fdb500e9685b4c1d6e21cc26216c9449f117890be54905f88ae72e60f6508
C9660 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\citations_p12_l.txt | 28 | contains "original refusal only observed= True"
C9661 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\citations_p12_l.txt | 30 | contains "only approved citation changed observed= [11]"
C9662 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\citations_p12_l.txt | 32 | contains "SOURCE receive.py 45"
C9663 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\citations_p12_l.txt | 33 | contains "EVIDENCE receive_30l.txt 42"
C9664 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\citations_p12_l.txt | 34 | contains "same inner value observed= True"
C9665 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\citations_p12_l.txt | 35 | contains "same outer value observed= True"
C9666 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\citations_p12_l.txt | 40 | contains "RESULT: PASS"
C9415 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\receive_30l.txt | aa29d09407ceee883cc9b7a99c48255fbbe2b52a811eae09dc2bfb89ad523be2
C7107 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_measure_29p\receive.py | 339fb3b511efa7a39dfdac96ae2519d95512e3c3ebdc201b853df7512317c14c
C9572 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\gate_HANDOFF_P12_30L_r2.txt | d8118eb197803f6da9b9ce65a1c537c4c4e4be0093149c17637a84bbb44445ed
C6734 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\PLAN_JOIN_30J.md | 29922a9dc6e9bf5fb6bc983084eb257d69e503cd5181dc0f031aa290fa78fe75
C6735 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_PLAN_JOIN_30J.txt | af3895c79f46d3c378f5e7b63b34feea8d22141e61ffa5166f78af0645f0a6f5
C9044 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_P06_JOIN_30J.txt | 1298e59d53d6b8051cd5f5b95ffb4bc743f9fd7535f886c5c9682dd23580fd3d
C6733 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\accept_join_j.py | 6d31b544b074f46ecb9c16f523605a86489c7018805df003a3e33df2bc0a63bd
C6881 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\resume_e1_j.txt | 129cf0d4fcd893c64f5981f2f373e8007c80a1785040656ec8998b4f74fc4a33
C9616 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\before_p06m_l.txt | 118 | contains "graded prior exercise observed= True"
C9433 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\scan_30l.py | 7744fa6702863af36650d65387cfd6e650421e1acfe2df441d14a809c6c2d241
C9434 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30l.txt | bbcdc5bd02d6ce80358d003b920eca3d02ac2d2304310979673eb2815d756ced
C9478 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30l.txt | 67 | contains "combined_29p.sh --timeout 90"
C9479 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30l.txt | 122 | contains "SUMMARY 38266 38602"
C9480 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30l.txt | 123 | contains "FLAG lexical occurrences only"
C9481 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30l.txt | 125 | contains "SSH #12900"
C9484 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_30l.txt | 234 | contains "RESULT: PASS"
C9595 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\scan_p06m_l.py | 42306f4597de740c93145d54806b93e5bb260a40614172c1ee8c9f6f6a10a5d7
C9596 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_p06m_l.txt | d45b4f1554010b285875020a2e429c5013705377aed509fa413083eed0c8cca9
C9668 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_p06m_l.txt | 90 | contains "SUMMARY 38603 38854"
C9669 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_p06m_l.txt | 91 | contains "FLAG lexical occurrences only"
C9670 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_p06m_l.txt | 93 | contains "SSH #12902"
C9675 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_p06m_l.txt | 186 | contains "RESULT: PASS"
```
