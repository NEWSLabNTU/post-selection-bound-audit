# CL770 第一段现场预检与生成输入派发
Tier 1 - 有界 CPU 合成准备；失败保留现场并纠正，不消耗真实用途。
Action: run cl770_cl417_eval_implementation/cl770_recovery_target_prep_01/run_generated_target.sh
写于 2026-12-02 10:11。收件：交付 DELIVERY_CL770_RECOVERY_TARGET_PREP_01.md 的原 CL770 会话。[C01]

负责人对“241 环境与隔离预检、锁定载荷落地、两支路合成输入生成及绑定回取”回复“批准。”。转交本件即执行该第一段授权；后续原生故障与恢复运行仍须现场绑定独立审查和另签。本件在此范围内替代旧服务器禁令。[C02][N01]

研究用途：取得目标环境事实，支撑同次评分来源、已花用途及恢复链的后续验收。本阶段不产生论文效果量。输入为锁定载荷与生成器；写入下述新 scratch 和本机回取目录。执行方原计划的单线程 CPU、512 MiB scratch 预算及各次生成 180 秒上限保留，不视作现场实测。[C03][C05][N01]

## 执行

0. 核本件及旁置 PASS、C01 来件、C02 把关、C03 计划和 C04 载荷摘要；列出与把关理由相反的文件/事实，有实据矛盾则停。先保存本段命令、脚本与计划摘要、观察/期望及来源，再执行。原载荷不改。[N01]

1. 在 241 只读核 hostname、UID、既有解释器/环境规范路径、NumPy/h5py/Torch/OmegaConf 版本和来源、scratch 空间；先作只读 GPU 状态采样，CPU 导入隐藏 CUDA，不占 GPU。按 C03 检查无特权 bwrap、私有 PID/设备/网络视图和只读投影。环境定位限既有候选解释器与包路径，不递归扫用户目录/数据盘，不安装依赖、不 sudo、不动他人进程；不满足入口即保留原始拒绝并停。[C03][N01]

2. 使用下述两个新根，任一个已存在即停，不清空或换根重试。父目录可创建；已有父目录限必要元数据核验，不访问其他子树。将 C04 的 72 件载荷放入各根的 package，并额外携带校验清单本身；清单不混算为载荷。本机 local_evidence 不上传。逐件摘要校验通过后生成。[C03][C04][N01]

```text
/tmp/cl770_production_recovery_acceptance_01/cl765gen01-healthy
/tmp/cl770_production_recovery_acceptance_01/cl765gen01-fault
```

3. 健康支路后故障支路，顺序前台执行下列已审入口；HEALTHY/FAULT 固定为上述两根。ENV_ROOT/PYTHON 由第一步实际读数确定并事前记录，不另索工程许可；不满足脚本准入则停。[C05][C06][N01]

```bash
bash "$HEALTHY/package/run_generated_target.sh" "$HEALTHY" "$ENV_ROOT" "$PYTHON" generate generated-only
bash "$FAULT/package/run_generated_target.sh" "$FAULT" "$ENV_ROOT" "$PYTHON" generate generated-only
```

允许本机封包、既有认证运输和回执收集；工具自行实现、事前留摘要，不改载荷。远端限上述生成入口及必要有界环境/摘要探针。非预期失败、超时或返回不明时保留现场，先只读回取并核本任务子树关闭，再停止，不重发或另造根。启动器原 timeout 对本调用子树的处置保留。[C05][N01]

## 验收和交付

| 性质 | 保护约束 | 不应接受的情形 |
|---|---|---|
| 解释器、依赖、隔离及加载身份相符 | 本机成功不能替代目标事实 | 错副本、错环境、挂载不满足或关闭未核 |
| 两支路来源和生成配方一致 | 后续健康/故障比较可解释 | 源漂移、配方不同、输入无来源 |
| 生成数字与已审配方相符 | 原比较函数提供数字来源 | 少窗、门失败、提前退出计作通过 |
| 止于生成及回取 | 不提前消费生产用途 | 进入初始化、操作绑定或生产运行 |

执行方验收计划逐行保存观察、期望来源及原始证据，沿 C02/C03 的数字依据，不另设科学阈值。[C02][C03][N01]

交付环境/隔离回执、实际命令与运行前摘要、启动结束及退出码、原始 stdout/stderr、上传与回取逐件摘要；两个 staging/GENERATION.json、ENVIRONMENT.json、comparison_recipe.json 及生成审计输出；生成 H5 路径和 Linux stat token；载荷前后摘要、原始失败与文件角色/调用范围清单。回取生成材料保持字节并校验。[C03][N01]

可在本机提供两份 campaign 填值草稿供下段审查，明确待签，不作执行授权。site/operation 在初始化后才产生，本段不要求伪造它们。当前不运行 initialize、bind、run，不调用生产入口、注入故障或执行恢复/负例/消费者。生成器内部原数值比较属于生成过程，不写成生产故障恢复链已经验收。[C06][N01]

交付后停。真实权重、场景/标签/访问日志、正式 B3/P6、真实登记及封存内容不在范围；其他主机禁止访问。工程问题范围内自行处理；载荷变化、远端已写后失败、未知停止类或范围扩大交回。允许子代理/工作流，同受约束，采用结论须由保存脚本及观察值复核并附调用范围。适用 research-core 当前同步版、派发规则及纪律 v4 全文，门检 v5。[C07][C08][C09][N01]

```access
READ | pc | T5\cl770_cl417_eval_implementation\cl770_recovery_target_prep_01
READ | pc | T5\cl857_cl417_handoff_session_2\gate_cl844\gate_cl770_target_prep01
READ | pc | T5\cl841_research_core_current_copy
READ | pc | T5\cl634_replay_case_e2\SKILLS
READ | pc | T5\cl635_skills_release_active
WRITE | pc | T5\cl770_cl417_eval_implementation\cl770_recovery_target_site_01
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
READ | 241 | /usr
READ | 241 | /opt
READ | 241 | /home
READ | 241 | /proc
READ | 241 | /dev
WRITE | 241 | /tmp/cl770_production_recovery_acceptance_01/cl765gen01-healthy
WRITE | 241 | /tmp/cl770_production_recovery_acceptance_01/cl765gen01-fault
RUN | 241 | T5\cl770_cl417_eval_implementation\cl770_recovery_target_prep_01\run_generated_target.sh
RUN | 241 | T5\cl770_cl417_eval_implementation\cl770_recovery_target_prep_01\generate_recovery_fixture.py
FORBID | 118 | /
FORBID | 142 | /
FORBID | 243 | /
```

系统路径限必要命令、既有解释器/包及无敏感内容的进程/设备元数据；不是对用户目录的通读许可。认证由既有机制处理，不打开或打印密钥。真实受保护载荷禁止打开、列举或写入。[N01]

阅读关闭：计划/启动器全文复核，生成器与依赖沿前轮相同摘要全文审查和独立复算关闭；前轮把关为背景，检查器按工具角色。当前服务器与真实受保护数据未读，现场事实留第一步。[C02][N01]

```claims
C01 | sha | cl770_cl417_eval_implementation/cl770_recovery_target_prep_01/DELIVERY_CL770_RECOVERY_TARGET_PREP_01.md | 30ef8b668f7f38ec697d0d2d73234894257299ab6aac1c359255c3b9e64c0c02
C02 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_target_prep01/GATE_CL770_TARGET_PREPARATION_01.md | 0d83cc86c8e27353715632270b4c967c3d00e8e96600fa121878eb179ca02a73
C03 | sha | cl770_cl417_eval_implementation/cl770_recovery_target_prep_01/TARGET_241_CPU_PLAN.md | b4ed7266d83d11c9685259215607274352b8cdc3b5436d2e6aee34ab23f8fb68
C04 | sha | cl770_cl417_eval_implementation/cl770_recovery_target_prep_01/TARGET_PACKAGE.sha256 | 1ba8b93c0da00256d79c5a287e2a311758d62c7f8ee4bb9ff72ed74f1618ab31
C05 | exec | cl770_cl417_eval_implementation/cl770_recovery_target_prep_01/run_generated_target.sh | 17cf24b8512f53c5733b05ce4c8cdf6ceec087f9904d796de50637c9fa983306
C06 | exec | cl770_cl417_eval_implementation/cl770_recovery_target_prep_01/generate_recovery_fixture.py | de6ea8eec9d4c5934c433472785aa81cfe9280b2d708d48e74ed37fb8daef22a
C07 | sha | cl841_research_core_current_copy/SKILL_research-core_20261201_1301.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C08 | sha | cl634_replay_case_e2/SKILLS/executor-dispatch-writing.md | 73bba6ff356cbe8e65940b0ae4c1fa4f94983142ec71df142a9c546271c6f99a
C09 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 负责人本轮批准原话、授权边界及未来交付要求，不断言现场已执行。
```
