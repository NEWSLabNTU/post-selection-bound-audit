# CL770 正式评分调用链接入与 241 合成验收

Action: none

级别 3。提交独立评审。目标机 CPU 合成验收 **23 个场景、290 项检查通过**。241 在台北时间 12 月 2 日 00:33:21 收到冻结包，00:34:32 正常退出。证据于 00:36:54 取回，9,912 个普通文件逐件与远端摘要一致。有意生成的符号链接单独保留目标记录。正式评估仍待真实材料及访问签认。[C01][C02][C05][C06][C07][C08][C09][N01]

## 1. 环境与预先绑定

本地第 0 步核了 33 份摘要、9 项源码断言和 17 份最终回执。原 FIX02 程序依源锁复制，37 个上游依赖保持逐字节相同。原派发及目标环境补充件最终旁置回执均通过。收到补充时本地只做了代码准备和解释器探查，完整验收第一次直接走 241。[C01][C02][C03][C04][C10][C16][N01]

241 的原日志包装器先以 #5129 核默认解释器。默认 Python 3.10.12 缺 h5py。旧 CL770 B7 的 freezer 给出已使用的 `unitraj_cu128/bin/python`，#5130 复核该确切路径的 Python 3.10.22、NumPy 2.2.6、h5py 3.16.0、HDF5 2.0.0 和 Torch 2.11.0+cu128 包来源。Torch 仅采包元数据。#5130 采样时 GPU 0 和 GPU 1 计算利用率分别为 100%、99%，空闲显存分别为 22,371、28,505 MiB。本轮用该已绑定环境完成 CPU 路径，合成前向以生成的适配器进入原台账及评分逻辑。[C02][C05][C06][C14][C15][N01]

事前绑定记录位于 `records/cpu_20261202_r01_binding`。冻结 `acceptance_plan.json` 给出 P1–P6 预期来源、23 个对照、执行地点、CPU 边界、解释器和字节摘要。需要运行的 62 件按独占临时目录路径封包，原日志包装器复用其中运行和回取的请求字节。远端验账户、主机、解释器摘要、/tmp 实路径、目录归属和空间，以独占写入建立子目录。工作仅限 `/tmp/cl770_cl417_real_entry_integration_01/cpu_20261202_r01`，进程在前台有界结束。输入由冻结夹具生成，没有传送正式场景、候选、真值、派生切片或登记。[C02][C05][C07][C10][C11][C16]

## 2. P1–P6 首次现场记录

| 项 | 原始通过证据与故障证据 | 正式阶段尚待核 |
|---|---|---|
| P1 实际入口与加载 | 正常入口 `entry.py` 创建隔离 Python worker。#5132 与 `pass/entry_control/native_load.json` 绑定父子 PID、解释器、NumPy/h5py、CL149/CL131/CL169/CL173 的实际文件和 callable 摘要。原 F3 与评分加载器在同一 worker 约束到同一 CL100 源。错实现摘要被拒绝。[C05][C07][C08][C12] | AutoBot 权重及 CUDA 前向、目标 GPU 算术、实际部署源码加载与文件系统权限。 |
| P2 场景与支持 | 241 上的原 CL149 `assemble/rehearse/run_gate` 和 CL100 读取生成数据。正常例 raw 的共同支持为 20 窗、19 录制、18 车日。验收从原生逐窗记录独立按录制、车日分层重建；未过门、原生一个车日不可算分别走不同原因。场景 SHA、ego、锚点、缺字段、匹配但未来无效、不同掩码分别触发失败分支。[C07][C08][C10][C12] | matched 真实 40 条录制、场景字节、场地绑定与实际资格。 |
| P3 用途与先后 | B3→无标签身份→联合许可内 A1→专用登记和 A2 HDF5 打开→F3→另用途评分/T6→原评分持久化→CL169 store→离线转换与对账→seal。在 `convert` 故障保留 score/store，复用原摘要完成离线转换；改变 checkpoint 标识和选择新登记根均无法在演练里再领。错臂、错用途、漏 B3 都在读前拒绝。[C07][C08][C10][C12][C13] | 三颗正式原 B3 或批准盲比较、真实访问权、固定登记持久性、正式预承诺和每臂用途。 |
| P4 终局与公开 | 受限流仅出现状态或一位追加。两个合法第二对未过用例给出实际失败原因，真等待保持暂定，混合完整性异常优先停报，首对失败无触发。五种后续路径首对区间逐字节同一摘要。双对可用时 J/H/Hdel 各自齐备四种描述性 SE 支持。统计和 R1 的旧单元回归按 FIX02 原件同摘要继承。[C04][C07][C08][C09][C10] | 正式支持、实际有效触发回执和终局发布签认。 |
| P5 隔离 | 外根哨兵、符号链接、HDF5 外链、错用途、错臂、备用登记根和 live 模式均验。父进程读取观测为空，worker 观测与约束的生成路径顺序吻合；阶段保全独立的原 stderr。真实场景读取与校验路径本次未演练，依据为当前选用生成场景文件。[C02][C07][C08][C10][C12] | 实际登记权威路由、权限／挂载、真实输入与监控、真实场景读取披露。 |
| P6 保护与交付 | 生成的独立 P6 基线在首写者前、子进程和捕获关闭后核同一哈希。人造基线变化正确停止。只读回取确认每件证据摘要，源码锁和完整三件草稿已交。[C07][C08][C10][C16][C17][C18][C19] | 三地正式件保护、真实可信的最后写者及实际发布凭证。 |

## 3. 来源与消费对接

| 生产者 | 关键产物 | 消费方、约束与最晚时点 |
|---|---|---|
| 预承诺与本轮生成器 | 候选、窗口与台账索引、生成的 checkpoint 标识、配方／删表绑定、原冻结源码、joint/scoring 模拟登记 | `entry.py` 父进程验证摘要、用途和专用根，worker 以该输入身份生成全链收据。此材料是演练输入。[C08][C10][C11][C12] |
| 台账、缓存与标签前检查 | `HEADER`、`LEDGER`、`WINDOWS`、T1 和常规作用域测试 | `identity`、B3/F3 先决验证。与原盘的实际绑定必须先于联合 A1，持久记录供后来复核。[C07][C08][C10][C18] |
| 原 CL149 和资格模块、CL100 | joint A1 身份、hash/ego/anchor、两项 gate、层次聚合、资格和支持 | A2 核对原 A1 SHA 和 joint 登记，评分前需合法 F3 通过。真实 A1 信息披露由 01b 约束。[C01][C07][C08][C10][C18] |
| 固定登记、原 H5Truth、CL131 及 CL169 | 消费先记录，原评分 CSV/summary、T6、持久化摘要、store、同一真值计数与开闭证据 | CL173 口径下的单臂转换只读已持久化数值及其它准许来源。若转换故障先保全 spent，再以原件离线复核。[C07][C08][C10][C13] |
| 新臂转换、D5 与终局 | 同臂对账、seal、首对原始区间、盲态位和逐 Q 报告 | seed 20261008 启用看原位，报告方复核首对原记录与 M2 支持。最后写者关闭后再核 P6。[C04][C07][C08][C09][C19] |

## 4. 证据与交付边界

- 连接证据为 #5129、#5130、#5132、#5133 的原请求、stdout、stderr 和 `meta.json`。首轮执行与取回的退出码均为 0。首份目标记录已保留，本轮没有远端重跑。原始 SHA 索引在 `verified_readback.json`，来源差异和依赖锁在源码交付目录。[C05][C06][C07][C08][C10][C16]
- 本地执行投影、四个日志编号和原工作根在 `records/local_scope.jsonl`、`records/scope_summary.json` 中。投影生成后只写本地报告、门检与交付清单。本机探查只用于查解释器，基础统计和终局回归引用 FIX02，当前环境证据全部取自 241 原始记录。本轮没有分派新的代理或后台服务器作业。[C02][C04][C05][C06][C07][C20][N01]
- 完整 DESIGN、WALK、EVIDENCE 分别覆盖旧条目及 01b、两件 r5、确认状态和 P1–P6。初稿门检缺 `Action` 及逐行引证，修正文档后各自最终回执 PASS，原始拒绝回执留存。改动局限于文档元数据与引证，冻结的验收代码、夹具和目标运行未变。[C10][C17][C18][C19][N01]
- 域分离的最终口径为 **241 CPU 合成通过**。GPU、真实权重及训练环境验证、实际候选末轮字节、B3 正式来源、真实访问登记、封存正式根和 P6 三地原件另行闭合。候选及用途表的未知字段为 null，交付带其既有元数据来源。留出 7b 与本轮结果各循原流程。[C01][C02][C12][C17][C18][C19][C21][N01]

```claims
C01 | sha | cl857_cl417_handoff_session_2/gate_cl844/release_integration_01/DISPATCH_CL770_REAL_ENTRY_INTEGRATION_01.md | 415ac051131f7f416656b47648951b18a6e5ea151d4f1cfde6fddee674219c2a
C02 | sha | cl857_cl417_handoff_session_2/gate_cl844/release_integration_01/SUPPLEMENT_CL770_TARGET_ENVIRONMENT_01.md | 67fd853e481fa260adc2c304a7f056f9b1dcfac4343a2084ccd380f5a4f556b1
C03 | sha | cl857_cl417_handoff_session_2/gate_cl844/release_integration_01/CLAIMS_SUPPLEMENT_CL770_TARGET_ENVIRONMENT_01_2.txt | 56bd63e7eef70da7687f6964bbd7a14903d6ed32b2c8536fa5dc1cbc60c3fca4
C04 | sha | cl770_cl417_eval_implementation/cl770_amendment01_fix_02/REPORT_FIX02_r2.md | 8f4ce939c1fbacb6408b68186e1fc2550058ae277aea52032a49790865a01603
C05 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5130_10.4.42.241/stdout.txt | a1e81fe279f63cd41b04e1cfb7f809a26a888020e894328e31969064151c53ae
C06 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5129_10.4.42.241/stdout.txt | 7710bec6d835dc97fabcbe47c06fbc236396290cc0539aa1685c75d8060ea71b
C07 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5132_10.4.42.241/meta.json | aebd590ba0c3e719c858a871f6ab79064c1a3ea2fa188156513c2f24db0e1aa4
C08 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/records/cpu_20261202_r01_binding/raw_target/target_acceptance/summary.json | c94a30ed51a7457e794800a023a21e6c10c94252c3877ae77afd5196b7df96cf
C09 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/records/cpu_20261202_r01_binding/raw_target/target_acceptance/first_pair_invariance.json | ce51072cfd1126c56a8fb565d3ffeada4e653bbca716818f66c6a5a9d96a2486
C10 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/IMPLEMENTATION_LOCK_REAL_ENTRY_01.json | 08f06bd47bb35f20b73e23262e628f85c72bd30cdf6c80860d732eb4d26764cc
C11 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/records/cpu_20261202_r01_binding/acceptance_plan.json | 4724fbe6459d0644d833ea86ffae9daedaf0abadfd66bc41b5317781d72626f1
C12 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/records/cpu_20261202_r01_binding/raw_target/target_acceptance/pass/entry_control/native_load.json | f4bdbd8dc4628835df2c4b7da67245e2ec8d5fe21fbc83c43fa770e4cce7be33
C13 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/records/cpu_20261202_r01_binding/raw_target/target_acceptance/convert/offline_recovery/slice/reconciliation.json | 22a2122ef10aa406d7e7f13002cba24fa253ceef690c433f5b1ce8e9fcaa4fde
C14 | sha | cl770_cl417_eval_implementation/cl770_resume_01/b_eval/freeze_b7.py | 694d57230711bdf083126d0de78ebdffb555d6119c40d59c9092a50e0f8eb93f
C15 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5130_10.4.42.241/meta.json | c21e39bb0aafa64db73d7f0318c895e7aec0e9ada67296bc323905382d205390
C16 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/records/cpu_20261202_r01_binding/verified_readback.json | bd95c04b2fe150839b3d3a8d3b78a2c1d140246579f48cce0e7762780fa57a77
C17 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/CLAIMS_DESIGN_CL417_EVAL_REAL_ENTRY_DRAFT_2.txt | dc968ffe928cd46ccbd6aab789a38c0060d2e291e20dd16f1133dde9f263e7f4
C18 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/CLAIMS_WALK_CL417_EVAL_REAL_ENTRY_DRAFT_2.txt | 1af909c856e073ae2b9c28efaebd5033cff63ab793d7b8aab0d5a4e64278ecbc
C19 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/CLAIMS_EVIDENCE_CL417_EVAL_REAL_ENTRY_DRAFT_2.txt | f09379c2352708c74c599f769e3570af0b52bb9423590dea9dc67fb0aa0f97fc
C20 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/records/scope_summary.json | 30a92870ae1a9fe8d05f21d9cf6c3f476e618bbf2226fcfeefad5a6c02cc9caf
C21 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/DRAFT_CANDIDATES_AND_ACCESS.json | d398b7c6e084274267dce0e2378a1ec03dadefd0c623916f58676ced20fb858a
N01 | nocode | Records observed scope, delivery disposition, resource sample and unclosed formal actions. No actual access or formal release is asserted.
```
