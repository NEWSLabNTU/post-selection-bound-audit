# CL861：S4 完整本地单元交付审查
Tier 1 - 错接权限证据或把局部通过当成整体通过会掩盖访问记录风险；通过原始调用配对、保留首败及限定验收范围恢复。
Action: none
写于 2026-12-01 17:36；skills 发布 cl635_skills_release_active，依据 S4 及 CL849 r2、S1、S2；不改变科学判据。[C01][C02][N01]

## 结论

接受 S4 在正式工具权限请求成功后的完整本地新增单元验证：66 项比较匹配、退出码为 0、stderr 为空，C_low 完成，三个故障反例按原判据停止，六次真实硬链接成功。[C03]
但报告的权限证据文件有配对错误：PERMISSION.json 的 request 指向生成扫描器的调用，工具返回列表也混有计划生成返回；不能直接拿该结构作为精确审批链。[C04][C05]
审查方已在原始会话记录限定片段中重新配对：真实执行请求在第 9941 行，匹配返回在第 9944 行，同一 call_id，带 require_escalated 的精确命令返回 local_unit_returncode 0；运行前 pin 与实际进入记录吻合。[C06]
因此局部验收成立，须将本记录及重建证据与原报告一起使用；原报告、错误证据、门禁 PASS 均保留。文档门禁的摘要匹配没有发现证据内部指向错误。[C03][C04][C06][N01]
修订 12 整体仍未验收；历史矩阵、候选根比对、F4、主模块见证保持未闭合，原 Windows 拒绝的具体策略来源仍未知。[C02][N01]

## 逐项核对

| 项目 | 来源与定位 | 已核结论及边界 |
|---|---|---|
| 报告身份及门禁 | REPORT_CL849_S4_LOCAL_UNIT.md、其 CLAIMS；AUDIT_S4.json/report_claim_hashes | 用户摘要相同；报告八个 SHA 绑定均匹配，原文档门禁 PASS。[C02][C03] |
| 权限与唯一调用 | SCOPE.json/direct_calls；scan_scope.py/approval_call；原始会话片段 | scope 八个调用逐项等于原始片段；扫描器用子串匹配且不断覆盖 request，误选自身。精确执行语法筛选与 call_id 配对得到一次真实请求及一次返回。[C03][C05][C06] |
| 运行前计划 | PLAN.md、PIN.json、run_approved.py | 计划先于请求，runner 在入口校验七个文件摘要和解释器，当前 pin 均匹配；不把 entry 自述单独当成审批证据。[C03][C06][C07] |
| 比较与四类分支 | stdout.txt、RETURN.json、四份 IPC | 独立从原始字节抽取全部 66 项，与保存结果相等且无不匹配；每份 IPC 在对应状态断言之前记录；故障错误保留。[C03] |
| 观测语义 | prepare.py、observe_full.py、OBSERVATION.diff、instrumentation.py | 去掉新增回执记录后函数/类 AST 相同；解开观测上下文后完整入口 AST 相同。目录同步仍为原哨兵夹具，文件同步和硬链接真实；不证明原生目录持久性。[C03][C08] |
| 身份 | loaded.json 与 before.json、当前两份源码 | 加载、运行前与当前摘要一致；候选主程序和运行时本轮未改。[C03] |
| 保全 | preserve.py、before.json、after.json | 独立清点 623 项，保存比较为零差异；未逐个重读全部历史文件。范围不含 authority 兄弟目录，不证明运行期间无临时变化。[C03][N01] |
| 产物清单 | inventory.py、ARTIFACTS.json | 67 项逐一核摘要和字节数相符；报告及门禁后生成，不在该清单范围。[C03][C09] |
| 活动范围 | SCOPE.json 与原始会话截止 9965 行 | 覆盖八个直接编排调用；本片段无代理调用/SSH/ACL修改。报告之后操作、嵌套脚本与 OS 行为不由此完整认证。[C03][N01] |
| 先前结果与下一步 | S3 引用修正版、regression/STOP.json、S4 | 前次诊断拒绝仍保留；继承退出与日志检查可按原身份计入，矩阵此前由停步命令中断，不能算失败判据通过。下一步仅恢复剩余本机验收。[C01][C10][C11] |

## 处置与阅读范围

权限配对缺陷是保存证据的整理错误，原始请求和返回均在，无需重跑候选或再请求这次权限。audit_s4.py 匹配实际执行语法并按 call_id 配对，保存 PERMISSION_RECONSTRUCTED.json；执行方后续整理工具须能拒绝“关键词仅出现在源代码字符串”及“返回 call_id 不匹配”两类输入。[C06][C12][N01]
下轮 S5 补充只恢复未完成本机回归和根比对。既有 WSL 回归路径是原矩阵的运行环境，不将其用作绕过 Windows 拒绝的替代诊断；新命令如需权限审批，须走正式流程，拒绝即停。远端 F4 和主模块见证本轮不恢复。[C11][N01]
前提已全文读或完整解析：S4 报告、计划、pin、生成器、观测副本、运行器、保全器、验证器、清单器、范围扫描器，全部原始单元输出/IPC/操作记录、加载与保全清单；原始会话仅读 scope 指定片段。候选主程序/运行时沿用本会话同摘要全文阅读。[C03][N01]
下一步入口已读：本机矩阵调度器与用例、三个跨代比较、故障调度器与用例、receipt_test6、根比对及其生产器；依赖夹具 original/distinct、acceptance、test_support 全文读。已完成 child-exit/journal 用例按原回执角色关闭，未重跑。F4 脚本、远端状态和主模块见证本轮未读未认证；真值、正式日志与封存判断未读。[N01]
背景抽查：S4 唯一 context 项为 S3 引用修正版，全文重读。自身附带闭合候选为四个历史夹具文件，按最低 SHA 选择 acceptance.py（19bd9c6c…）全文核对，whole 的成功分支要求计数与报告性质，未引入新阈值。[C10][N01]
技能摘要见下列绑定；本轮重读 C:\Users\12254\.codex\skills\research-core\SKILL.md，直接文件摘要核为 4707a609…，与会话已读版本一致；提交检查器拒绝工作区外的绑定，因此 core 为直接阅读记录，不宣称由该门禁核过。其余沿用本会话已读同摘要版本。[C14][C15][C16][N01]

```claims
C01 | sha | T5\cl860_cl286_s3_gate\SUPPLEMENT_CL849_S4_PERMISSION_AND_LOCAL_UNIT.md | 3724ed6d3221e0b4b35f320021c1c97c58b0a28b6592873a9d6bddc01a9ecbb1
C02 | sha | T5\cl286_noise_controls_execution\c849\s4_local_01\REPORT_CL849_S4_LOCAL_UNIT.md | 6b511c6716cf36abc6e130f07385dff41370d2afd4e91a3e8463d5e1d9989a43
C03 | sha | T5\cl861_cl286_s4_gate\AUDIT_S4.json | 4521cd9a9c759ea807faafde49ef867e8012023ea722eb1a0f18de8282079d12
C04 | sha | T5\cl286_noise_controls_execution\c849\s4_local_01\PERMISSION.json | 6fdc30d99f04af1c51e99d00d0569a882939e941571ff90cbf3ba2b005e448e1
C05 | sha | T5\cl286_noise_controls_execution\c849\s4_local_01\scan_scope.py | e904143496391cdf25700ef32e6ccdd6a09d4a37beb1e14d5f19bbb9cb503367
C06 | sha | T5\cl861_cl286_s4_gate\PERMISSION_RECONSTRUCTED.json | c6354bedc38e399576f28276c3255dbf783e33f6e4f6d01e3a5fa70e27704791
C07 | sha | T5\cl286_noise_controls_execution\c849\s4_local_01\PIN.json | a60e10c28f52ab83ecc03b285021bae0ade8048c443e3dc585d6c791f09cd749
C08 | sha | T5\cl286_noise_controls_execution\c849\s4_local_01\instrumentation.py | 37e2e359a87d838a860e4eff0d4bbc1f91104ff116d4c27576776046c5270935
C09 | sha | T5\cl286_noise_controls_execution\c849\s4_local_01\ARTIFACTS.json | 0dc8dd7086100e245925555adc7ae543db30ba4603f32c3a4a74f2f57823d468
C10 | sha | T5\cl860_cl286_s3_gate\REPORT_CL849_S3_DIAGNOSIS_CITATION_FIXED.md | 5505b041e210db99dc4b57585783f2a6763a3effc2d85d17b0b89af4c2d57aa3
C11 | sha | T5\cl286_noise_controls_execution\c849\regression\STOP.json | 245e8f67d27482cf83f494e5893cfafc2a45d9621265f9e40576b8acd4c48509
C12 | sha | T5\cl861_cl286_s4_gate\audit_s4.py | 32f8b3d8bc6466518fe1578fa1d50dcaf9775a1428050236fc140d7cbd710010
C14 | sha | T5\cl634_replay_case_e2\SKILLS\delivery-gate-procedure.md | 49ce8a793ab838ddcb0c7fe76cb69428753aab75f1d8e47a645618b2c681a054
C15 | sha | T5\cl634_replay_case_e2\SKILLS\executor-dispatch-writing.md | 73bba6ff356cbe8e65940b0ae4c1fa4f94983142ec71df142a9c546271c6f99a
C16 | sha | T5\cl634_replay_case_e2\SKILLS\research-gatekeeping-discipline.md | 44eb3fbeb75a63d5cdde0517bf59ae31dcee90016dc544b2fd641e57971fbb99
N01 | nocode | Reviewer disposition, scope and reading record; no new run, permission-policy attribution or production acceptance
```
