# CL417 影子演练三项工程收尾
Tier 1 - 本地更正和只读诊断可复核；误认共享设备或进程身份会使后续演练失去效力。
Action: none

本派发要求完成工程交付，生产与单次 GPU 尝试保持 HOLD。现场 CPU 加载验收已结束 [C05]。科学基线为用户已裁定的 S1–S6 [C04]。不要重开 CPU loader 验收或更改数据、正式入口、比较及评分标准。

一、修正影子设备判定。对照决策包和旧判定器 [C01][C02]，另存修订件并核对观察器是否能取得每项原始字段。保留候选按 index 选卡。接受条件是同次运行的同一个 entry、PID 命名空间映射、进程起始身份、逻辑设备、BDF 与物理 UUID 形成无歧义关系。禁止把环境变量的表面写法当作同卡证明。用离线合成记录验正例；分别只改 BDF、UUID、PID 起点验证不能通过，另验缺证据归 UNKNOWN。先保存计划、测试脚本、输入及摘要，再跑本地用例，交原始输出与新旧差异。现场实际关联仍留在单次尝试内验证。

二、查清授权来源。沿 C03 和 C01 已引用的原管辖条款、应用 schema、配置校验、既有负责人裁定逐条对照，区分软件要求的绑定、研究方案要求的独立授权、本次影子工具新增的字段。每项写明依据、适用身份、谁有权确认及最小载体。若独立第三方签署只是前次派发附加的条件，指出出处，提交可用的负责人审批草稿与绑定方式；若已有强制条款，保留原句和可追溯位置。材料未签仍须标未签，禁止复制正式授权或代人确认。不要把全部工作卡在不明签署人上。

三、核已有退出能力。先用决策包引用的 241 现场记录和原 job/受控停止代码，分别核正常结束、SSH 失联、PID 复用、分离后代与观察者退出。所需性质是能只认领本次作业、在时限内停止并独立确认无残留。cgroup 和 pidfd 是已有调查的实现选择 [C01]。有现成充分证据则抵扣；不足时可按原 SSH 包装器在 241 对本账户点名路径做定向只读核实。若确需新的现场行为测试，交一个无 GPU、无训练、无生产身份的最小 CPU 替身探针和冻结判据待审；本轮不向现场进程发信号、不启动远端替身。确有权限缺口才列需维护方提供的具体能力，不代发外部消息。

接收后只用本派发绑定原件及其明确引用的非保护文件，不从项目根、历史备份或服务器根目录遍历；缺路径记录引用并继续独立项。输出到新目录 cl417_exposure_retraining/checks/ab_engineering_closeout，旧件保留。交一份结论表：三项各自已解决什么、证据、剩余影响；给出下一项可裁定的精确动作、身份与预算，或单一最小阻塞。不得部署、建 GPU 尝试标志、占卡、改共享环境、触碰其他账户进程或正式签署材料。保留原监控。若连接或回执不明，不重发有副作用的动作。
```claims
C01 | sha | cl417_exposure_retraining/checks/ab_241_gpu_decision/DECISION_CL417_241_GPU_AB_REVIEW.md | aa4222c69562c83384d11796328902979dd2e7b925a2bd26267c0a079337c42a
C02 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/check_shared.py | 193f7871a14d974b6dea2c8cd43a2f745df4738dbb1cf49887358b9db3f541ca
C03 | sha | cl417_exposure_retraining/entry_rev11_cl612_r3/src/entry_ledger.py | 5a3d366c0061167f4e9a29d427cdbc7a1b45238f720b5b658a28ea7a6f518a7c
C04 | sha | cl612_cl417_measured_init_refit/RULING_CL417_INIT_MEASURED_REFIT_ADDENDUM_01.md | 7caabbe24641469d95040415129c82c63165fef758a444625d9a67a4d794308f
C05 | sha | GATE_CL417_241_CPU_ACCEPT_AND_GPU_PREREQUISITES.md | 2dadccf739c43868cf9c17eeb8921d8b3f4caa9f9688161ea02cb4b6145e6662
```