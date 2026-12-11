# A4三任务与GPU空闲检查请求草案：未完成、不可执行

合同SF-OBS-BOUNDARY-20261026-v1；依据A4_CALIBRATION_GATE_DESIGN_V1和codec-1复用决定b7915ce244a7872754465c768404baee73cf8f22eefe0cbbf1fce7bf6249f546。只做第2级本地准备。**K已冻结：未满足；freeze记录、selection收据、用户决定SHA全部为null，不能以候选或占位值替代。** 当前全部动作未批准；v0b04收尾前不init/open真实条目、不连接服务器。

三个远端入口分别为 `a4_remote_stage_v1.py codec-1|raw|output_only --spec <单任务spec> --spec-sha256 <SHA>`；`--preflight-only`仅验证元数据，不打开数组、不训练。三个真实spec模板明确DRAFT_UNFINISHED_NOT_EXECUTABLE，缺K/controls/manifest/预算/输出/codec时拒绝，不能由模板直接运行。未来运行一次仅一任务，顺序codec-1→raw→output_only，各自逐动作批准，不自动串联、重试、恢复或清理。

codec-1按登记完整400 epochs过程、seed1；现有_TrajectoryVAE hidden128/LayerNorm/latent8/30×2；loss权重10/3/0.2/0.01及原定义，Adam lr1e-3、batch128、D0归一化、V0记录加权米单位重建ADE选择最佳epoch。不能为省时用短pilot代替本次复用路线。raw为full/raw_waypoint、output_only为full/output_only_frozen_D，seed1001、lr3e-4、同一SHA完成codec-1。两run共享显式provisional updates，≥20且可被20整除，20次V0验证，并受尚待明确的stage-2预算上限约束。U按登记最后25%两run均改善<1%的最小U选取，不自动冻结；不满足时如实报告，不无限加预算。

入口复用原formal_calibration_run_v3的专用calibration_pilot/A4_calibration_only/not_confirmatory、原training boundary、加载器、bounded child与completion。仅D0/V0 inputs+targets，A/B无通路；engineering_mode不允许。每个实际任务必须绑定原控制及代码/数据/模型SHA、唯一自身目录和明确墙钟/输出限制，实际GPU启动仍需其原专用批准。不得把本地counterfactual合成freeze搬入真实请求。

GPU状态为独立动作：`a4_gpu_idle_probe_v1.py --approval <单独批准JSON> --approval-sha256 <SHA>`，只运行一次两条只读命令 `nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits` 和 `nvidia-smi --query-compute-apps=pid --format=csv,noheader,nounits`。不创建CUDA context、不导入torch、不查进程命令/路径；不写服务器文件。必须恰好一个GPU、计算进程数0、memory.used严格<1024MiB。空闲exit0、忙exit3（不能启动或自动轮询）、格式/超时/查询失败exit2。每条10秒超时，失败kill后最多等10秒，不重试；输出上限64KiB。状态读取批准不批准训练，状态也不预留GPU；训练启动前仍沿用原gpu_idle_check现场复核。GPU查询与训练必须分别请求；本轮两者均不执行。

## 五条复用条件：逐条证据位置与检查

以下是未来证据的**预定位置**，现在没有将未生成结果填成PASS；实际请求须给绝对路径和SHA。

| 条件 | 启动前证据/核对 | 完成后证据/核对 |
|---|---|---|
| 1 完全登记codec规格/训练过程 | controls/request与preregistration固定SHA，codec配置400/seed1/上述架构、loss、优化器；仅D0归一化 | 自身codec-1/provenance.json的training_request/result、完整训练日志与V0曲线；核400过程完成、V0记录加权ADE最佳epoch、D0归一化来源 |
| 2 同一代码与最终全部D0/V0 inputs/targets | final_D0V0_manifest_pins.json中4份最终清单SHA和训练代码SHA，均待全部提取验收后填；与正式实验使用版本一致 | provenance.json.data_sha256与code_sha256逐SHA核对，子集/中途版本不晋升 |
| 3 完整来源账本 | 指定自身codec-1/checkpoint.pt、provenance.json、completion.json、训练曲线与资源/本地服务器双侧起止记录；均未生成 | 核checkpoint SHA、所选epoch、完整V0重建ADE曲线、代码/数据SHA、归一化来源、资源/双侧时间和成功完成收据，不以last/best文件名推断 |
| 4 两个native run仅校准 | raw/output_only请求not_confirmatory=true，正式网格索引明确不含这两run | 对照正式run清单与预算账本，校准成本含失败照计，不冒充正式trial/重复seed |
| 5 A4前审查并登记 | POST_20261103_CODEC1_REUSE_DECISION_V1原决定SHA b7915c…f546；fresh Codex回复SHA 221ca80626f25d952ab504c19c5c4298a68ff628ede4981a9e4eb04ca1e3e6b0；tracker/AMENDMENT的2026-11-03登记及启动前只读快照 | 核登记早于A4启动、回复身份/fresh记录完整；决定文本PASS不替代本次工具复审/逐动作批准或其余4条实证 |

只有全部满足才复用A4 codec-1为正式codec-1。否则按原路线另训仍需批准。codec-2的seed2、范围和预算回退设计不改。raw/output_only的codec引用必须是同一完成产物；输出暂未生成，不填伪SHA。

当前缺实际K冻结、最终4份manifest、完成codec、provisional U和stage2预算、每任务资源/唯一路径、clock/hold/共存/用户批准与Claude交付PASS。未来只在自己工作目录唯一A4子目录写产物，记录本地及服务器时间；每动作固定命令单独require_escalated，运行一次返回先close再验收登记。失败、超时、状态未知均保留证据交用户，不自动重试；完整网格天数按pilot实测另报，由用户确认启动。当前没有可执行真实服务器plan。
