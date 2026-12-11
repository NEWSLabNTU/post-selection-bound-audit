# CL770 241 CPU 合成集成独立把关
Tier 1 - 判断错误可由同摘要生成输入复核恢复；本件不消费真实访问，也不作正式放行。
Action: none
写于 2026-12-02 01:02。依据 research-core 当前副本、纪律 v4、交付规程和提交检查 v5。[C01][C02][C03]

结论：ACCEPT_TARGET_CPU_SYNTHETIC。接收本轮目标 CPU 集成和完整三件草稿；不等于真实模型、CUDA、真实 dev 或正式发布通过。原已确认的 S3、修订 r5、裁定 r5 及解释附记不变，无新增科学选择待签。[C04][C05][C06][C07][C08]

研究用途：为两臂按登记范围比较 J/H/Hdel 提供可追溯的评分及终局链。此轮工程证据不产生暴露机制或实际模型效果的科学结论。

## 三列把关记录

下表源路径以本任务根为基准；交付根简称 P = cl770_cl417_eval_implementation/cl770_real_entry_integration_01，审查根简称 G = cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_real_entry01。事实引用在末尾绑定。[N01]

| 项目 | 来源 file:line | 结果 |
|---|---|---|
| 交付身份与数量 | G/AUDIT_BYTES.json:2；P/IMPLEMENTATION_LOCK_REAL_ENTRY_01.json:2 [C09][C10] | 独立逐件重算 21 项交付清单、9,912 个回传普通文件、37 个原源依赖、62 个包内文件，摘要相符。23 个场景逐项与原结果对应，重计 290 条检查；这是对保存证据复核，不冒称第二次服务器运行。 |
| 原生环境与执行结束 | ssh_log/5130_10.4.42.241/stdout.txt:1；5132/meta.json:1 [C11][C12][C13] | 实际执行使用已绑定的 unitraj 解释器，CPU 包导入来源可追；四份 SSH 请求和流摘要复核通过。结束时间及退出码来自原包装器回执，非当前服务器观测。默认解释器缺 h5py 已由既有目标环境解决，没有把本机环境冒充原生环境。 |
| 计划先于执行 | P/records/local_scope.jsonl:90；P/records/cpu_20261202_r01_binding/frozen_requests.json:1 [C14][C15] | 投影记录先封包及固定计划，再以固定请求发送；包内计划、源码与本机确切副本一致。保留首次完整运行。文件时间不是此结论的依据。 |
| P1 正常入口与加载身份 | P/amendment01/workflow.py:254；P/entry.py:51 [C16][C17][C13] | 父子进程身份、实际加载文件摘要与包内源一致；正常入口走原 CL149/CL131/CL169/CL173。模型仍固定为生成适配器，不认作 AutoBot 权重加载或 GPU 前向。 |
| P2 支持与层次均值 | G/AUDIT_SCIENCE.json:2；P/accept_target.py:67 [C13][C18] | 独立从 21 份完整 F3 逐窗结果重建录制内均值、车日内录制均值及等车日总均值，均相符。正常例为 20 窗、19 录制、18 车日；不等录制/窗口数确实经过原算法。 |
| 支持不足与异常区分 | P/accept_target.py:227；P/records/cpu_20261202_r01_binding/raw_target/target_acceptance/summary.json:1 [C19][C20] | 一个共同车日导致合法不可算，合法阈值未过是另一原因；未来帧或掩码异常走完整性停止。接受此区分，不再把旧替身空帧例解释成 CL100 合法不可算。 |
| P3 联合 A1/A2 与用途 | P/amendment01/coordinator.py:1；P/amendment01/native_provider.py:1；G/AUDIT_SCIENCE.json:2 [C21][C22][C13] | 原场景组装、联合授权、A1、持久消费记录、H5 打开、专用 F3 和独立评分用途已接通。逐份复核 A1 时间早于打开、打开回执绑定已花记录。已花文件本身不带单调时钟，不虚构其写入时刻；顺序同时依源代码守卫和打开时已存在的摘要见证。 |
| 评分→store→离线转换 | P/amendment01/same_arm.py:208；P/accept_target.py:182 [C23][C24] | 原评分与 store 持久化后转换、同臂核对可计入。恢复演练保留原评分/store，修复了新副本特征 MANIFEST 中的人造错误；不宣称全部输入字节原封不动，更不外推为真实失败后的任意修复许可。 |
| P4 三指标与第二对 | P/accept_target.py:205；P/records/cpu_20261202_r01_binding/raw_target/target_acceptance/first_pair_invariance.json:1 [C25][C26] | 合法未过及不可算进入重复不可用，实际等待暂定；混合损坏优先停报。五条后续路径保留同一首对区间摘要。三指标及四支持 SE 的既有算法按 FIX02 同摘要继承，目标集成证据另计。 |
| P5 受限流及访问隔离 | P/entry.py:18；P/accept_target.py:86 [C27][C28] | 保存证据覆盖错用途/臂、外根/别名、H5 外链、另登记根和 live 模式拒绝。观测器只记录指定场景/H5 打开，不能扩称整个进程的一切 I/O 都被审计。生成数据来源由生成器及固定包提供，不靠路径名推断。 |
| P6 最后写者与回取 | P/accept_target.py:104；P/records/scope_summary.json:1 [C29][C30] | 已保存前后 P6 同基线及关闭后检查，人造变化拒绝；普通文件回取摘要全部相符，有意符号链接单列目标。正式三地原件保护尚未据此关闭。 |
| GPU 资源口径 | ssh_log/5130_10.4.42.241/stdout.txt:1 [C11] | 采样利用率 100%/99%，空闲显存 22,371/28,505 MiB；显存有余不表示算力空闲。CPU 先行符合补充，不要求抢占或守候 GPU。此读数不是当前资源状态。 |
| 完整 D/W/E | P/WALK_CL417_EVAL_REAL_ENTRY_DRAFT.md:19、38、44 [C06][C07][C08][C31][C32] | 接受为整合后的完整草稿，保留真实入口、权重、GPU、自检、候选/训练身份、历史 B3、正式用途/根和 P6 的待核项；四个文档最终回执与交付字节对应。不能拿文档门检 PASS 当正式实验批准。 |
| T3 疑点独立判别 | P/amendment01/native_provider.py:241；冻结设计:252 [C33][C34] | 无效槽 T3 原始结果有保存，当前生成实例适用项逐位一致。源码合成总标志不能证明完整 CL143。冻结 P4 规定重复对照一致时，扰动差异披露而非自动阻塞；撤销“未将扰动变化作硬失败就是缺陷”的初步猜测。正式接入必须保留归因对照及幅度披露。 |
| 失败、偏离与会话范围 | P/records/local_scope.jsonl:1；P/REPORT_CL770_REAL_ENTRY_INTEGRATION_01.md:43 [C14][C04] | 读完 118 项投影操作（99 条命令）及四次连接记录。工具定位/依赖探查失败和文档初次拒绝被保留；实际验收包未见事后改判据重跑。投影不含全部原始工具返回，末段文档操作覆盖限制按报告保留，不宣称全机连续审计。 |

## 决定、限制和下一步

1. 认可目标环境补充已解决“全链只在本机验证”的问题；不为制造测试数量重复相同 CPU 矩阵。工程接受限确切交付字节及生成输入，后续源码变更按实际影响补回归。[C09][C10]
2. 下一步准备正式模型接入与现场核验包：将生成适配器、模拟登记、生成 B3/P6 与实际生产输入接口逐项对应，保留尚待授权的真实材料清单及读入时点。只做已授权的代码/说明工作；真实权重、CUDA 检验、真实 A1/A2、评分及访问登记要依确切脚本和现场范围走既有放行，不从此次接受自动推出许可。[C16][C31][C32]
3. 正式核验在目标环境完成。先走不会读取 dev 的真实模型加载及 GPU 自检，再按登记走联合 A1/A2 与评分；不得先花标签来找环境错误。GPU 当前可用性由执行方届时实测；没有新增排队、后台任务或第二对训练授权。[C34][N01]
4. 完整三件仍进入既有最终独立审查，跨家族程序及真实访问前审查不能由本件替代。已确认的科学选择不重新提请签字。[C05][C01]

阅读角色：新增入口/provider/inputs、三个改动模块、生成器、验收与传送代码全文；报告、源码锁、计划、完整三件及候选表全文；原 CL149/CL100/HDF5/评分链按同摘要旧记录和本轮关键消费者复核。其余未变模块按 FIX02 已审范围继承，文档生产/打包工具按工具角色关闭。原件 9,912 份逐件做字节核验，未把每个二进制当作源码精读。背景抽查在旧正式三件中按最低 SHA 选旧 EVIDENCE；工具抽查在准备、传送、验收交付三个工具中按最低 SHA 选 verify_delivery.py，均全文读取。未读取服务器现状、真实模型文件、真实场景/H5、真实访问日志或封存科学数值。[N02]

审查方错误：审查脚本首次把原源映射当作同名路径、第二版把结果键误写 cases；另一个脚本错误假设已花文件带单调时钟。均系解析已存材料的工具错误，保留旧版，依原始字段另存修正版；未改被审源码、输入或科学判据。未将工具失败算为执行方问题。初步 T3 怀疑在对照原条文后撤回。后续核对先读取结构再写解析；三次工具问题如实计入 TALLY。

```claims
C01 | sha | cl841_research_core_current_copy/SKILL_research-core_20261201_1301.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C02 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | cl634_replay_case_e2/SKILLS/delivery-gate-procedure.md | 49ce8a793ab838ddcb0c7fe76cb69428753aab75f1d8e47a645618b2c681a054
C04 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/REPORT_CL770_REAL_ENTRY_INTEGRATION_01.md | ff109f722cdea83e8f98ef672e5d6bc899eda474382a526561f9c4554fd20c48
C05 | sha | cl857_cl417_handoff_session_2/gate_cl844/RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md | e292b86cfc9d9d3bbb1deb2774bf4b81895c9a4d33513c2ce8d4859b51981998
C06 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/DESIGN_CL417_EVAL_REAL_ENTRY_DRAFT.md | 6f37a1b055742ef61666e2483ff3719d156919e4af00fb44ffba4e862cd0fad5
C07 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/WALK_CL417_EVAL_REAL_ENTRY_DRAFT.md | 84d564b91ba800a155157e1668a2e1f066bfe5169d0c94ff21bfc0afeaec84c5
C08 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/EVIDENCE_CL417_EVAL_REAL_ENTRY_DRAFT.md | 33d25ebc5d5696b4199e60460aba84b26f24df361c9dbd16d1057fe70183c870
C09 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_real_entry01/AUDIT_BYTES.json | 942d08b19622cf69803a40980c3759a13b7bbc7dc1714ff37077d9d46314dc80
C10 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/IMPLEMENTATION_LOCK_REAL_ENTRY_01.json | 08f06bd47bb35f20b73e23262e628f85c72bd30cdf6c80860d732eb4d26764cc
C11 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5130_10.4.42.241/stdout.txt | a1e81fe279f63cd41b04e1cfb7f809a26a888020e894328e31969064151c53ae
C12 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5132_10.4.42.241/meta.json | aebd590ba0c3e719c858a871f6ab79064c1a3ea2fa188156513c2f24db0e1aa4
C13 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_real_entry01/AUDIT_SCIENCE.json | fedc0a8adbc43a910ca65e910c523eea307cb907cdaeb5868a097aa165e124fe
C14 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/records/local_scope.jsonl | ce53df77bacec8260d6cefe7143f2b74e0230fc05729ad04e33f1f24ea2c7b47
C15 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/records/cpu_20261202_r01_binding/frozen_requests.json | 54107d846be4e9d4f4a25ba91a4cdff97ba17df1375755ac71518b5b541d3d21
C16 | line | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/amendment01/workflow.py | 254 | contains "fixtures/model_forward.py"
C17 | line | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/entry.py | 51 | contains "def launch_observed"
C18 | line | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/accept_target.py | 67 | contains "def verify_hierarchical"
C19 | line | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/accept_target.py | 227 | contains "waiting preserves provisional state"
C20 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/records/cpu_20261202_r01_binding/raw_target/target_acceptance/summary.json | c94a30ed51a7457e794800a023a21e6c10c94252c3877ae77afd5196b7df96cf
C21 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/amendment01/coordinator.py | c6cd25c8ef444428add1b30adf34c3eb37c6b20eb6e9d455811d861e423130d7
C22 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/amendment01/native_provider.py | 0ab729f7d484096a27d87a521e7ebcdd815d145d5ee442ed0da311f183f97324
C23 | line | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/amendment01/same_arm.py | 208 | contains "def score_and_store"
C24 | line | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/accept_target.py | 182 | contains "corrected ="
C25 | line | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/accept_target.py | 205 | contains "mixed"
C26 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/records/cpu_20261202_r01_binding/raw_target/target_acceptance/first_pair_invariance.json | ce51072cfd1126c56a8fb565d3ffeada4e653bbca716818f66c6a5a9d96a2486
C27 | line | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/entry.py | 18 | contains "def valid_public"
C28 | line | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/accept_target.py | 86 | contains "def verify_access"
C29 | line | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/accept_target.py | 104 | contains "P6_"
C30 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/records/scope_summary.json | 30a92870ae1a9fe8d05f21d9cf6c3f476e618bbf2226fcfeefad5a6c02cc9caf
C31 | line | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/WALK_CL417_EVAL_REAL_ENTRY_DRAFT.md | 38 | contains "没有真实执行入口"
C32 | line | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/WALK_CL417_EVAL_REAL_ENTRY_DRAFT.md | 44 | contains "当前交接"
C33 | line | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/amendment01/native_provider.py | 241 | contains "self.invariants.run_all"
C34 | line | cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 252 | contains "不自动阻塞打分或改模型"
N02 | nocode | 本轮实际阅读角色与未访问范围的说明，不是程序行为断言。
N01 | nocode | 下一阶段必须满足的既有科学边界，不断言未实施脚本的行为或当前服务器资源。
```
