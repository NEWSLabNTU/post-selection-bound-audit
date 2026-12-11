CL286 修订 07 / CL507：停止报告。尚未接续，最终验收未完成。

2026-11-22 20:40:43（Asia/Taipei），首次恢复前核对发现正式访问日志 SHA 与原保护基准不一致。precheck.py 退出码 1，停止于本机进程清单、任何 SSH、nvidia-smi、attach、登记与应答之前。本轮没有连接服务器，没有改变任务进程，没有重跑 a–h。

实际 SHA-256：
017709bb8eeb824d884bfc4244caca73f90ea9ab0dc7316155e5c5e18eeca416

期望 SHA-256：
f9d58ca5f0eae82cfa54e1af724bd5f1405a99e9d1f8954c50973dad096cc4c3

正式日志为 D:\Codex\2026-10-23\task-5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md。仅计算摘要，未输出正文。期望值由脚本从 amendment04_revision07_checks/PROTECTION_BEFORE.json 的 formal_log_sha256 字段读取，未手工更换。变化来源及授权情况未确定。

停止依据为 D:\Codex\2026-10-23\task-5\cl507_cl286_rev07_resume\PROMPT_CL286_REV07_RESUME.md 第 6 节核对纪律第 1 条“报不一致就停”及第 8 条“不绕过拒绝”。这是保护比较失败，不是可重试的 SSH/VPN 故障，也不是自动权限审批拒绝。

请审查方核实正式日志变化的来源、是否符合预演隔离要求，并裁定如何处理本次不一致后才能接续。不请求直接采用新 SHA 替换旧基准。

实际比较 21 项，20 项相同，正式日志 SHA 这一项不一致。完整的比较名、实际值、期望值已逐行保存于首次原始输出 precheck.stdout.txt。范围如下：

1. 派发 SHA、r242 freeze SHA、bindings SHA、manifest SHA：4 项相同。
2. manifest 的 14 个成员相同：authority/CODE_FREEZE_CL286.md、authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md、authority/RULINGS_2026-11-19_1658_addendum03_freeze.md、authority/SPEC_CL286_AMENDMENT_01_v1_0.md、cl286_analysis.py、cl286_constructed.py、cl286_controller.py、cl286_preflight.py、cl286_roles.py、cl286_runtime.py、cl286_truth.py、config.json、vendor/cl168_cross.py、vendor/wrap_cl168.py。
3. adapter SHA、单独按 identity 核对的 config SHA：2 项相同。配置同时列于 manifest，属于重复覆盖。
4. 正式日志 SHA：1 项不一致。

未比或未做：real pending 空检查、本机控制端清单、远端包/进程/回执及截止时间现场核对、attach、唯一登记应答、i/j 收尾、完整系统调用审计、结束后的保护/函数范围核对。不能将旧证据当成本轮现场结果。

首次原始输出目录：
D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\amendment04_revision07_checks\resume_20261122_2038\records\

文件为 precheck.stdout.txt、precheck.stderr.txt、precheck.before.json、precheck.after.json。全部原样保留。核对脚本先落盘，运行前后摘要相同：

| 脚本 | SHA-256 |
| --- | --- |
| precheck.py | 71326d8e243c342a5dafd02b2f7ca317d62d23f8b003d7e0900287489666e4ac |
| run_recorded.py | f583e39a59b922d71c48754b3122fea29f71297b1f271559dcd7760ce10d8d85 |
| controller_inventory.ps1 | eaf2aca31fa0980d21204d21e5a4ebf7b8bab84e3c796b6b12265f5f2da19166 |
| remote_precheck.py | 06bd939fa7889294bcf3d3f45f55c20ecf0f44b5352f15c55fde645461ab53cb |

只执行了 run_recorded.py 和 precheck.py；后两项仅落盘，未执行或上传。入口 Get-FileHash 发生在读到本次核对纪律之前；此后的正式核对采用保存脚本。

报告准备阶段的异常也保留，不隐去：

1. prepare_stop_report_v2.py 排他创建新的报告脚本，脚本 rc=0；runner 比较整套脚本路径/摘要映射时，因新增文件而报告 scripts_unchanged=false、非零退出。既存脚本未修改。原始记录为 prepare_stop_report.before.json / after.json / stdout.txt / stderr.txt。未修改或重跑 runner 的这个守卫。
2. stop_delivery.py 找不到它要求的上一份最终交付消息边界，报 Previous final delivery not found in this session; scan incomplete，rc=1，脚本前后摘要相同。原始记录为 stop_delivery.before.json / after.json / stdout.txt / stderr.txt。没有修改条件、缩小范围或换来源重扫；进一步原因未确定。
3. write_stop_notice.py 在加载阶段报 Non-UTF-8 code starting with '\xe4' on line 41，rc=1，未运行报告写入逻辑。原始记录为 stop_notice.before.json / after.json / stdout.txt / stderr.txt。未修改或重跑该脚本。此前两个 delivery_stop_report 生成器未运行。
4. 随后的报告写入工具调用发生 JavaScript 输入语法错误 Invalid or unexpected token，工具脚本未执行。此文件最终作为新文档直接保存，不冒充前述脚本的成功结果，不覆盖旧交付。

要求的“自上次交付以来全部工具调用”的破坏性命令扫描未完成，不能声称扫描为“0 处”。拟扫描范围为会话 01a1f36e-a5a2-7350-bebc-94cd46eba177，自上次交付 SHA 18cdc491b548ec655154bb78adbacf20df7ae63d339db6662f5b908118cfe957 之后；来源为 C:\Users\12254\.codex\sessions\2026\11\19\rollout-2026-11-19T18-51-17-01a1f36e-a5a2-7350-bebc-94cd46eba177.jsonl。扫描停于边界定位，没有完整清单。这项交付缺项一并报告，等待审查方裁定，不以另一个比较方法让它通过。

按此前 20:31–20:32 的证据，run 20261121T222804-1795271284802322700 的 a–h 已通过、等待应答。本轮未连服务器，不能确认此刻状态。此前 STATUS_READONLY_FACTS_20261122.json 的 receipt_expires 为 2026-11-23T07:08:07.372867+08:00；本轮未完成与远端实际回执的现场比较，没有改变截止时间。CL507 关于实际 ack_timeout 后重做的条件未核实，不能借此绕过保护失败。

控制端第二次意外消失的既有证据：2026-11-21 23:13:44 是最后成功轮询；2026-11-22 20:31–20:32 未见 PID 38640 或其他该 run 控制端，stdout/stderr 为空、无 exit.json，原因未确定。它与修订 07 规定的 22:38:54 人工切断是两件事，本轮无新增归因证据。

真实模式等待点逐行分析、控制端丢失发现方案、完整回执/保护/系统调用审计和最终差异报告尚未完成。不能标记最终候选 1/1 通过。后续若获准继续，须另存新版报告，不原地改本文件。

报告提交后停止，等待审查方裁定；不冻结、不部署、不进行真实访问。
