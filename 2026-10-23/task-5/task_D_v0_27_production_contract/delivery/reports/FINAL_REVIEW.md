# v0.27：实际生产入口已接线，仍待单独批准

结论：可以向用户申请部署本版本并串行执行第 2–20 批（仅转换及 AutoBot 冻结压力样本门控）。本轮没有部署、连接服务器、启动生产、写生产账本或重跑转换/H5；不能把本机接线通过表述成正式 19 批已经验收。需要审批的是这个精确计划，不是 v0.24 的旧 review/接口计划。

最终计划：`outputs_final/MACHINE_PLAN_V0_27.json`。

完整 SHA-256：`29da9469d2c5a2eeb44a07ae7df4442cb6b20f6d25a7bb65455f6f736a5f2c47`。

`outputs_final/PRODUCTION_APPROVAL_PENDING.json` 的 approved=false；计划 production/continuation/wayformer/full_h5/training 均 false。实际 run 只能读取另行获准、绑定上述完整 SHA 的外部批准文件。没有创建可用于真实生产的 true 批准。此前本机草稿 a5708e… 仍保留，但不是本次申请对象；最终版增加了实时账本预算 cap/fixed-overhead 与冻结配置的严格一致检查。

## 实际调用链，不再是 advance_once 或仅注入接口

`production_cli.py run` → 全部名单/代码/配置哈希、外部批准 → nvidia-smi、原服务 PID/start-ticks/argv/code/fuser、旧 HELD 原始 checker、首批复用证据、实时预算/df → 创建本次新运行根 → 每批 `c_dispatch_adapter.py` → C v1.8 `RecordingDispatcher.dispatch` → 每 recording 使用完整子名单、原 converter、唯一既有 v1.2 RPC 预占/写前授权/提交 → 独立索引提交 → D 全量廉价场景身份闭合 → `e_writer_adapter.py` → E v0.13 真实动态 AutoBot writer → 原生 process_data_chunk/native H5/fileobj → 修正 checker → RPC 提交 → D 独立核完整目标计数表和场景 sdc 证据 → 本批接收回执/预算外推 → 下一批。

实际代码完整 SHA：

| 文件 | SHA-256 |
|---|---|
| D production_cli.py | 9081154a8837774c3b457833ce6a2659f921af8b1692fc9b8945719f5ff8ee35 |
| D c_dispatch_adapter.py | 9472e9b5eb53d6985b146a35f2600f94d998f6ec72ee5a7023fdb55545ce1e35 |
| D e_writer_adapter.py | 3ac951f8e14fe35700e8efc0ddc6592d85a231dc367c72be0e13b100a968a2a4 |
| D budget_forecast.py | 51f7f726ddd1239c0366547e523e769b9b4997a36b194340a7fd3397dc5daf0d |
| D completed_batch_proof.py | d4907a14daca568beefa4d086d02fe1f769d28984299486069ad06d99165a2e5 |
| C recording_dispatcher.py | 394ccd7f47cc99f177ea3eca74f036ebdda070d97215cc3e20cc73ac645ff829 |
| E run_dynamic_autobot_sample.py | 5139a1c87e1457383bb0391b14f667817acc050cdccd7f571373a6685d9d7d1f |
| E external_approval_contract.py | e580c43c98dbc63d4a1b91e117206053a499b2b45caa438080cd95dc4d7c23bc |
| E corrected_target_gate.py | dee552547910bbef51bc5eaf9fd0af4edcf87139862304a186fa20021a10d14f |
| C/E 唯一 shared sizing | 7c6935403f60cc34eec04b7536b8b7b90cb5a7f7b0ff918a6945e56d29c12cfe |

全部 125 个部署/既有文件绑定的本机字节校验 PASS，见 FINAL_BINDING_AUDIT.json；这不是声称服务器已经部署。本机正式输入验证从真实入口进入，覆盖 20 批身份/顺序、A 全集、每批冻结样本及精确模型期望。正式样本并非测试脚本手填 PASS。

## E 实际合同接合

E v0.13 保留 D 的外部批准 JSON 字段；具体传递接口采用 `controller_plan/controller_request` 和 `--approval/--approval-sha256`，不是早先提议的 d_execution。D 已按 E 已交付接口实现，未修改 C/E 文件，也未增加另一份授权体系。

D 将实际 ereq 通过既有 AccountedFiles 落盘，附同一个 external_approval 与 admission 绑定；在 H5 reserve 前调用 E 的实际 validate_production/validate_boundary。实际子 writer 再验证一次。E receipt.external_authorization 与写前证明逐字段比较。D 比 E 旧 authorize 源多一个严格类型检查：资源字段必须是 int 1，不能用 bool true 冒充 1；D 最外层和 adapter 都执行该检查。

生产 E runtime 由 false 模板派生，不把模板改为自批准。C execution view 只在 D 外部批准已校验后派生 production/continuation=true，携带原计划与批准绑定。原始机器计划和批准历史不改。E checker 使用 READ_ONLY_PRODUCTION 标签，不再伪装隔离；native H5 读入和 evaluate 算法未变，合成 JSON 目标仍仅限 synthetic。

## 本轮测试到底证明什么

- 最终入口 CLI 合成回归：14/14，真实子进程调用桩；覆盖顺序/次数/参数、plan/sample/model/approval 哈希、预算、df、新 HELD、目标及 SDC 失败、回执错配、派发失败和超时。失败没有进入下一批，也没有重试。
- 首批既有证据及纯授权：11/11。原目标摘要和 SDC 证据匹配通过；目标摘要变更、SDC 错误、缺失已提交记录拒绝。false、错计划、错批次、隔离批准冒充生产、越权字段、bool worker 拒绝。
- 最终 D quiescent → 原 C bridge → 原 D exact checker：关闭前/后本机历史副本 2/2。前副本因额外 HELD 拒绝；后副本保留唯一旧 HELD 可通过。只在测试中将五个历史服务器文件路径映射到哈希相同的本机镜像，并使用本机 absent-root 夹具；不能据此声称当前服务器根仍缺失。原副本哈希未变。
- 最终 D `run()` 到 E 生产授权/进程调用边界：7/7。正例 C 派发桩恰好一次、H5 reserve 测试钩子一次、携完整批准参数的 E spawn 钩子一次后硬停止；原生进程实际启动数 0。false 批准/错误计划/实时预算 cap 变化/df 不足均派发 0 次；E 输出根或 admission 错误在 H5 reserve 前拒绝。现场预检、服务状态、账本计费和 C 转换在这些本机夹具中明确替换为测试替身，不冒充真实服务测试。
- E 自有 18 项测试仅引用其已交付报告；本轮没有把它们重复算作 D 新增测试。

夹具早期失败已保留：held_entry_run01 因相对路径不能转 file URI，在验证前停止；production_wiring_run01 因本机不具备服务器解释器路径在环境检查处停止。修复只在测试路径映射，最终结果还断言拒绝理由，不能仅凭“调用数为零”算负例通过。没有改生产参数以迎合测试。

原生证据沿用 v0.26：两个登记微批共四锚点，42/42 与 36/36，各 2/2 ego 目标、2/2 SDC；真实 SDK→逐 recording RPC 提交→批末索引→原生 H5/fileobj→checker→下一批，exit 0。原 FINAL SHA `429ab38772e6f20270b3a5f8f6c664d9f27ec03a22361aa949fe444ae85f1cbd`。本轮核实 C 九个代码 SHA 均相同；E native_write/BoundedFile/Quota/limits/native_inputs/expectations/validate_gate/validate_cohort 以及 checker.evaluate 的 AST 全部未变，因此没有重转或重写 H5。它不是新的 production-mode 原生执行证明。

## 冻结范围与预算

v0.24 科学名单计划 SHA `ce6cd0d19ee4b1bfcdaaaf8a600392c3ca42ba0d4df1cc0389913befc2e1e7a4` 原样绑定；A SHA `355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3`。原 20 批顺序/整 recording 边界不变，首批不重转。第 2–20 批为 556 recordings / 67,733 anchors / 690,054 全目标；样本为 556 anchors / 17,020 目标 / 520 预期 ego 训练目标 / 556 待验 SDC。最后一项尚未验收，零 ego 训练目标合法。

每批期望从其独立 sample/A/model 表推导，未把首批 292/7/8 硬编码推广。首批原有证据单独复用：全部 1,416 场景已提交及廉价身份闭合，AutoBot 冻结 8 锚点的 292/292、7/7 ego 训练目标、8/8 场景 SDC。不是独立 ego 评估入口验收，不证明所有地图/非目标内容，也不把 CLOSED_RESIDUAL H5 登记为训练 COMMITTED。

scene cap=900,000,000,000 B；AutoBot=1,100,000,000,000 B；Wayformer=2,250,000,000,000 B（本任务不使用）；每阶段既有 fixed overhead=4,294,967,296 B，只计一次。旧 HELD `973eb53b534e4845af2ae608751484f2` 保持 HELD/actual0/reserved1,073,741,824 B，全额进入预算及 inflight；没有新例外。任何其他 ACTIVE/HELD 拒绝。

运行只用同一原 v1.2 RPC；没有整批额外预占。逐 recording 上限沿已绑定 v0.25 的固定分层 2 倍工程容量；index 显式上限为 max(16MiB, 2×(24,576 + 5,376×batch anchors))。H5 逻辑上限调用 E limits_for：N×1,048,576 +65,536+67,108,864，硬顶 2GiB；预占只用 C 唯一函数取整并加 65,536，绝不反传 reservation 当 logical。

首批极端样本不更新普通均值；普通批场景已提交后按完整逐场景分配字节更新固定 Q1–Q4，未有普通观测的层用 E 原估计，H5 压力样本不替代总体均值。完成外推和下一笔预占都执行 cap 与真实 4TB 磁盘底线；实时 cap/fixed overhead 与冻结配置不符也停止。C 每笔 RPC 仍重复实际闸门，预测通过不绕过它。

conversion=1、reader worker=1、内部线程=1、CPU；future4 未实现且禁用。转换子进程每批 21,600 秒、样本 writer 3,600 秒、checker 600 秒、RPC 30 秒。任何失败/超时/新 HELD/哈希变更/预算超额停止，不恢复、不重试、不派发下一批。超时直接子进程可能仍活着，记录身份后停止控制器；不能把控制器退出说成所有 writer 已退出，需只读核查，不自动杀进程或释放额度。

## 部署和审批边界

需要部署本次新的 D/C-client/E 包及小名单/证据，路径固定在 `code/task_D_continuation_v0_27`；需要在启动时重新核验已绑定服务 PID 893054/start_ticks 629264735、实际代码/配置和 DB/WAL/SHM/socket 唯一打开者。无需部署新的服务端、无需重启现有服务、无需 schema 迁移、无需 close-held。若现场身份或状态变化则停止报告，不自行改计划或重启。

生产配置 SHA：`1fea061fd6537ea27f01a47fafac49291ede93b0faae82860f2a567474e7d7a3`；唯一 endpoint：`/mnt/disk1/thsxw/unitraj_av2_v1/runtime/cross_stage_scheduler_v1/scheduler.sock`。转换环境 convert_nuplan，门控 unitraj_cu128；已验 UniTraj commit `dea7c7447bb5ea68d907ef7e6f50cbcad80e7476`，base_dataset SHA `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3`。

还没执行的事项：外部用户批准、实际部署及部署后字节校验、现场新 nvidia-smi/资源/预算/旧 HELD/唯一服务预检、正式 19 批及其样本验收。它们不能写 PASS。本轮未发现仍只许 isolated 的实际入口门禁或尚缺生产参数；正式 SDK 时间戳映射仍在每批现场按 A 校验，失配即停，不能提前宣称全部正式转换可用。

Wayformer 今天不跑：Correct Wayformer gate binding 延至 Wayformer 建 H5 前。无全量 H5、模型前向或训练；以后发现共同缺陷仍追溯既有场景。后续消费者从通过的批次登记表取路径，不扫描目录树；使用前核 manifest/index/artifact，门控待验收读入是明确例外，不每 epoch 重哈希。
