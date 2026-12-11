# CL862：接收 S5 本地回归，恢复剩余合成演练
Tier 1 - 错接本地结果会掩盖访问计数或接续缺陷；通过独立重算、保留原件和限定下一步范围恢复。
Action: none
Written: 2026-12-01 18:30
Release: cl635_skills_release_active；依据 CL849 r2、S1、S2 和 S5 补充，不修改科学判据。[C01][C03][C04][C05][C06]

## 结论

接收 S5 的本地回归及候选根比较。审查脚本独立重算了矩阵、跨代比较、故障和回执结果，并核对所有 10,049 项清单文件的摘要与大小，未发现不匹配。[C02][C07][C08]
可以恢复原派发尚余的 F4a–F4e、修订 11 负例及不读标签的主模块认证见证；实施范围见另附 S6。这里不签发候选整体通过、发行、安装、正式预检或开发集访问许可。[C03][C04][N01]

## 逐项核对

| 项目 | 来源与定位 | 结论及边界 |
|---|---|---|
| 报告及绑定 | 报告全文、相邻 CLAIMS；AUDIT_S5.json/claims | 用户所给摘要匹配；报告全部 SHA 绑定匹配，文档回执 PASS。[C02][C07] |
| 计划与原判据 | suite/PLAN.json；八份副本及原文件；AUDIT_S5.json/copies | 反向撤销位置与观测差异后完整源文相同，原有断言、用例与归一化豁免未变；运行前计划与入口 pin 已核。[C07][C09] |
| 历史矩阵 | suite/records；AUDIT_S5.json/matrix | 12 项符合原判据；rev07/distinct 在 B2 因导入身份不符停止是原定负例，其前五角色完成、B2 未打开。其余成功项保留原计数与逐次收益比较。[C07] |
| 跨代与完成恢复 | compare_rev08/10/11 对 rev12 的原始输出、载荷、报告 | 三组各 15 份载荷逐字节相等，独立重做原豁免下的报告归一化比较；三次恢复不重入 worker/journal。三份 raw 产品在保存的恢复记录中摘要、大小与 mtime_ns 相同；当前文件另核摘要和大小，不把 Windows 当前时间精度当成 Linux 纳秒重验。[C07] |
| 故障及文本 | fault_cases 原始终态、IPC、输出；receipt_test6 输出 | 七类结果及 45 条观察/预期值相符：四类 optional raw 失败保持 reduced，reduced_fail 停止，两类 hard_exit 为 73 且有 interrupted、无 completed actual。[C07] |
| 完整候选根 | ROOT_AUDIT.json；CANDIDATE_COMPLETE.diff、MEMBERS；AUDIT_S5.json/root | 当前 21 个源/authority 成员覆盖旧根 20 个成员；仅两份获准源码变化和新增测试。独立重生成完整 diff 相符。原 helper 的 11 个 s1_audit 缺失仍按原允许项分类，没有扩大豁免。[C07][C10] |
| 继承结果 | CREDIT_CHECK.json、原 S4/child-exit/journal 回执与流 | 六项身份比较及原回执/流摘要匹配，按原运行身份计入，不重跑；S4 的精确权限链使用审查方重建件。[C07][C11][C12] |
| 产物及保全 | ARTIFACTS.json、before/after.json | 10,049 项产物当前摘要与大小逐一核过。756 项保全清单及保存的零差异结果已核；未把它写成审查方重新逐个哈希全部历史文件，也不证明期间无临时改动。[C07][C13] |
| 实际调用与身份 | REGRESSION_WSL_LINKAGE.json、限定原始会话片段、模块记录 | require_escalated 请求对应 session 28839，16 次后续读取连接至同一进程退出 0；计划 pin 在先。196 项加载身份与当前绑定相同。[C07][C14] |
| 操作范围 | main 72 调用、agent 50 调用快照及原始对应片段 | 快照与原始片段相符；三个词法标记为生成扫描器/工具记录的源文字。未观察到 SSH 或候选修改；此结论限于已存调用及文件证据，非完整 OS 行为审计。[C07] |
| 工具错误 | TOOLING_NOTES.md、首败/诊断/diff、scanner 六控制 | cp936 根比较报错后改 UTF-8 及新输出目录，判据相同；权限扫描器误遮蔽引号属性名后另版修正，六控制相符。首败及修正完整保留。[C07][C15] |
| 缺失预 pin | credit_and_diff.py 及工具记录 | 摘要未在证据组装器执行前单独打印，不能追认。审查方已用预先保存并打印摘要的 audit_s5.py 独立重算其根差异与继承证据，关闭相应结果，保留流程缺陷，不要求重复候选实验。[C07][C08][C15] |

## 下一步与阅读记录

S5 已关闭本地回归与根比较；F4 和主模块见证仍无执行结果。[C02][C07] 新 S6 恢复原 r2/S1 的剩余有界合成演练，候选字节、计数、顺序、容量线及 S2 子进程退出处置不变。[C03][C04][C05][N01]
旧 CL827 模板不能直接发送：源驱动读取正式日志，计划和守卫绑定旧审批/旧案例，旧外壳还带 F3 专用故障。执行者须在新副本中完成当前审批绑定、合成日志隔离及 F4 故障选择，先写验收计划并固定源和配置摘要；不得修改候选来通过演练。[C16][C17][C18][N01]

前提全文读或完整解析：S5 报告、计划、pins、八份复制脚本及位置差异、生成/运行/汇总/根比较/保全/清单/范围/权限扫描工具，原始矩阵/比较/恢复/故障/回执产物、完整候选 diff 和成员清单、限定原始工具记录。八份原脚本沿用同会话同摘要全文阅读，且本轮反向重构全源一致；候选源本身沿用同摘要全文阅读，认证入口及调用处本轮重读。[C07][C08][N01]
后续前提：CL827 native/run_f3、payload 的 common/prepare/runtime/entry/roles/scope/writer/compare，以及 c849 的六份 F4 草稿已全文读，逐条追踪正式日志、旧 F3 注入、配置替换、父子认证和读标签之前的终止位置；这些是供新副本适配的源，不宣称现成可执行包已经通过。[C16][C17][C18][C19][N01]
背景抽查：报告 context 的 ENVIRONMENT 与 v5 README 中，按最低摘要选 README（92b26930…）全文读。自身附带闭合：六份 F4 草稿中最低摘要为 f4_main_auth.py（1a33362f…），全文核对其认证后、Access 前的终止边界。工具及背景按角色关闭；受保护数据、正式日志、封存判断未读，服务器当前状态未核，由执行者 step 1 取证。[C19][N01]
技能：research-core 直接读摘要 4707a609…（工作区外，未交给门禁绑定）；本轮使用的其余技能摘要如下。阅读沿用本会话同摘要版本；不将摘要检查等同科学审查。[C20][C21][C22][N01]

```claims
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C02 | sha | T5\cl286_noise_controls_execution\c849\s5_regression_01\REPORT_CL849_S5_LOCAL_REGRESSION.md | e5dbfa2276f80fbc9cf18e3b8a9c7f93bcb6daac18c041321cf72bdb9ec53e97
C03 | sha | T5\cl849_cl286_revision12_capacity_resume\DISPATCH_CL286_REVISION_12_CAPACITY_RESUME_r2.md | e43eca24d9f488cccf8ff0f5e0d2eda1f3c6d4c53eb990100f83209490834bd9
C04 | sha | T5\cl849_cl286_revision12_capacity_resume\s1\SUPPLEMENT_CL849_S1_FABLE_FINDINGS.md | a77fee4ebbc267329430b2abc366451f52dc678e005d435e85e2894425a8fa24
C05 | sha | T5\cl849_cl286_revision12_capacity_resume\s2\SUPPLEMENT_CL849_S2_KEEP_EXIT_REWRITE.md | 0fb904844d935667c7615cbfff5094525818b2658e01b56f7e34ce69444674dc
C06 | sha | T5\cl861_cl286_s4_gate\SUPPLEMENT_CL849_S5_LOCAL_REGRESSION.md | ee47049124a2525c75ebc6fb9082c14980f50b6bf154eede0dcc9657f294603f
C07 | sha | T5\cl862_cl286_s5_gate\AUDIT_S5.json | 0c049f365d14adb32fefb2da998e48802dd10b1c3cefe72802854ea75addfd81
C08 | sha | T5\cl862_cl286_s5_gate\audit_s5.py | 3576b936282ad2370b35212362fa86abfb8700f09de6b495bd7f1f39cd3eddae
C09 | sha | T5\cl286_noise_controls_execution\c849\s5_regression_01\suite\PLAN.json | 1933ddaae3be46858434275a6a322854caca293edda335d02824258217087968
C10 | sha | T5\cl286_noise_controls_execution\c849\s5_regression_01\root_review_utf8\ROOT_AUDIT.json | 4d27843b18655e5f82620d3836478daaa7efee5c83693f996b071ab060dbf1e4
C11 | sha | T5\cl286_noise_controls_execution\c849\s5_regression_01\CREDIT_CHECK.json | 9d19253119f5f7c1b1783cb7be5c9d8172282c2c53844d9244098d91c8374943
C12 | sha | T5\cl861_cl286_s4_gate\PERMISSION_RECONSTRUCTED.json | c6354bedc38e399576f28276c3255dbf783e33f6e4f6d01e3a5fa70e27704791
C13 | sha | T5\cl286_noise_controls_execution\c849\s5_regression_01\after.json | 687db08161e5e47acf6fc4314dbd4c4609682cb55f56de31036e0af7cdc87ae3
C14 | sha | T5\cl286_noise_controls_execution\c849\s5_regression_01\REGRESSION_WSL_LINKAGE.json | 0a38ad71ad6e66a4e642b4f06ef98127c7d4d2796f626912006acecef67855ab
C15 | sha | T5\cl286_noise_controls_execution\c849\s5_regression_01\TOOLING_NOTES.md | 1f47f809ad03bb91feafe57d751d2b26f1a1758883ca8801953525448e871548
C16 | sha | T5\cl286_noise_controls_execution\c827_go\p14_small_native_cl562.py | 181bdd7404dcdc2af11e38e90a988732a468fc9c88312fc9014f7925c8dd549a
C17 | sha | T5\cl286_noise_controls_execution\c827_go\p14_small_payload_cl562\p14_common.py | 721d0d2789e920ee8240a760d4139e4b175b9d93d5d3af8dda08522f21c78039
C18 | sha | T5\cl286_noise_controls_execution\c827_go\p14_small_payload_cl562\p14_runtime.py | 7599f77aa65c2244881c68e86fc08767fca4f1279c806314e70061ee4da26f15
C19 | sha | T5\cl286_noise_controls_execution\c849\f4_main_auth.py | 1a33362f93e3687358071a63f6dea34e504b045a264362f7a3cabb7d11908620
C20 | sha | T5\cl634_replay_case_e2\SKILLS\delivery-gate-procedure.md | 49ce8a793ab838ddcb0c7fe76cb69428753aab75f1d8e47a645618b2c681a054
C21 | sha | T5\cl634_replay_case_e2\SKILLS\executor-dispatch-writing.md | 73bba6ff356cbe8e65940b0ae4c1fa4f94983142ec71df142a9c546271c6f99a
C22 | sha | T5\cl634_replay_case_e2\SKILLS\research-gatekeeping-discipline.md | 44eb3fbeb75a63d5cdde0517bf59ae31dcee90016dc544b2fd641e57971fbb99
N01 | nocode | Reviewer disposition, reading record and bounded continuation; no remote execution or overall candidate acceptance
```
