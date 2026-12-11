# CL770 环境修订把关及第一段生成恢复
Tier 1 - 有界 CPU 合成准备；失败保留现场和回执，可重新审查，不消费真实用途。
Action: run cl770_cl417_eval_implementation/cl770_recovery_environment_fix_01/run_generated_target.sh
写于 2026-12-02 10:44。收件：交付 DELIVERY_CL770_ENVIRONMENT_FIX_01.md 的原 CL770 会话。[C01]

结论：接受项目环境预检及最小启动器修订，恢复负责人已批准的第一段载荷落地、两支路生成及回取。C02 的批准范围继续有效；本件以 C04 清单和 C05 启动器取代该段的旧清单/入口摘要，并解除 C03 的待复审暂停。后续原生故障、恢复、负例和正式采用仍未授权。本件不改变科学判据。[C01][C02][C03][C04][C05][N01]

适用 research-core 当前同步版、派发规则及纪律 v4。研究用途为后续原生恢复验收取得可绑定的合成输入，不产生论文效果量。输入为既有准备包与本次入口修订；输出限指定 scratch 和本机回取目录；单线程前台 CPU，沿原计划预算和超时，不占 GPU。[C02][C10][C11][C12][N01]

## 三列独立把关

| 项目 | 来源 file:line | 结果 |
|---|---|---|
| 回执与报告身份 | DELIVERY_CL770_ENVIRONMENT_FIX_01.md:13；5209/meta.json；AUDIT_ENVIRONMENT.json [C01][C06][C08] | 报告与用户摘要一致；请求、双流和事前保存摘要核合，远端 rc=0，内外命令成功。34项独立核对成立。 |
| 四包实际导入 | DELIVERY_CL770_ENVIRONMENT_FIX_01.md:18；5209/stdout.txt [C01][C07][C08] | NumPy 2.2.6、h5py 3.16.0、Torch 2.11.0+cu128、OmegaConf 2.3.1 的实际加载路径、版本及入口文件摘要内外相同。不是整个环境树逐字节认证。 |
| 隔离性质与边界 | DELIVERY_CL770_ENVIRONMENT_FIX_01.md:19；run_generated_target.sh:30 [C01][C05][C07] | PID/mount/network/IPC 隔离、只读环境、无 GPU 节点成立；实际 case/control/input 挂载仍待其所处阶段观察。加载 CUDA 库不等于做了 CUDA 前向。 |
| 最小差异 | run_generated_target.sh:18、23、25；launcher_environment_01.diff [C05][C09] | 只增加精确环境准入及规范解释器摘要检查。其余启动逻辑与原件一致；没有把任意 /mnt 路径放开。 |
| 载荷 | TARGET_PACKAGE_ENV_FIX_01.sha256；AUDIT_ENVIRONMENT.json [C04][C08] | 独立重算72件，只有启动器摘要变化，另外71件一致；生成器和生产源未变。 |
| 工具、失败及时间顺序 | DELIVERY_CL770_ENVIRONMENT_FIX_01.md:29、33；本件审计 [C01][C08] | Bash/词法检查只证明局部入口性质。保存的计划/工具摘要早于调用开始且现件匹配；不作连续会话时间认证。首轮文档引用拒绝与修正保留，最终 PASS 绑定当前报告。 |
| 尚未执行 | DELIVERY_CL770_ENVIRONMENT_FIX_01.md:46；原探针请求 [C01][C08] | 所查本次请求为环境探针，无上传/建 case/生成；不把它扩大为整机审计，也不宣布 Stage 1 生成验收完成。 |

## 交给执行方的继续范围

第0步核本件旁置 PASS 与最终摘要，核 C01—C09 绑定，列出反证；有实据矛盾即停。先保存本次命令、计划与输入摘要。接着在241核身份、空闲空间和两根仍不存在，刷新只读 GPU 状态采样；规范解释器及已绑定加载身份若漂移则停。已有环境/隔离证据按其范围沿用，不无故重做整套预检。[C02][C07][N01]

载荷装配明确为：原准备目录的71件未变文件，加本次修订目录的 run_generated_target.sh；以 C04 新清单逐件检查，并额外携带该清单本身，保留其名称 TARGET_PACKAGE_ENV_FIX_01.sha256。不能用旧清单核新启动器，也不能修改原交付。装配、运输、摘要和回执工具由执行方选择并事前留摘要。[C04][C05][C08][N01]

固定两个根如下；任一个已存在即停止，不删除、覆盖、换根重试。父目录仅必要创建及元数据核验，根须符合已审入口的权限与规范路径约束。[C02][C05][N01]

```text
/tmp/cl770_production_recovery_acceptance_01/cl765gen01-healthy
/tmp/cl770_production_recovery_acceptance_01/cl765gen01-fault
```

ENV_ROOT 固定为已测的精确项目环境，PYTHON 固定为其 bin/python3.10；HEALTHY/FAULT 分别为上述根。载荷落地摘要一致后先健康后故障，顺序前台运行，仅 generate generated-only；沿原512 MiB预算、每支180秒入口界限。其他模式即使脚本支持也不获本件授权。[C02][C05][N01]

```bash
bash "$HEALTHY/package/run_generated_target.sh" "$HEALTHY" "$ENV_ROOT" "$PYTHON" generate generated-only
bash "$FAULT/package/run_generated_target.sh" "$FAULT" "$ENV_ROOT" "$PYTHON" generate generated-only
```

| 验收性质 | 保护约束 | 应拒绝情形 |
|---|---|---|
| 实际加载与新锁一致 | 目标原生性及来源可解释 | 旧入口、错解释器、环境漂移 |
| 生成输入与已审配方相符 | 健康/故障比较可解释 | 数值比较失败、少窗或少录制、提前退出冒充通过 |
| 运行到达生成且及时结束 | 阶段边界 | 进入 initialize/bind/run 或回执不明 |
| 双支路原始证据完整回取 | 后续绑定可复核 | 文件缺失、摘要不符或仅有成功总结。[C02][N01] |

沿 C02 已审交付清单回取环境/生成原件、comparison_recipe、数值审计、生成 H5 路径及 stat token、前后摘要和原始运行双流/退出码。验收工具逐行打印观察与预期来源，不另设科学阈值。真实 case 挂载的证据随本次生成获得；未来 control/input 生产挂载在相应阶段核，不伪造提前验收。[C02][C05][N01]

非预期失败、超时、返回不明或写后失败，保留现场，只读回取并核本任务子树已关闭后停止；不自动重发。工程工具问题按既有纪律处理，不能改交付载荷、判据或扩大访问。交付后停止；campaign 填值草稿可本机准备，site/operation 不提前伪造。禁止真实权重/场景/标签/用途日志读取、CUDA 运算、生产入口、故障注入和恢复操作；不得安装环境、sudo、动其他任务或其他主机。[C02][C12][N01]

允许子代理与工作流，同受范围约束；结论须由保存脚本和实际观察复核并附调用范围。运输沿既有认证机制，不打开或打印凭据。本件已完成前件要求的入口复审，执行方收到后可在既有负责人批准范围内继续，不要求重复签认同一第一段。[C02][C03][N01]

```access
READ | pc | T5\cl770_cl417_eval_implementation\cl770_recovery_target_prep_01
READ | pc | T5\cl770_cl417_eval_implementation\cl770_recovery_environment_fix_01
READ | pc | T5\cl857_cl417_handoff_session_2\gate_cl844\gate_cl770_environment_fix01
READ | pc | T5\cl857_cl417_handoff_session_2\gate_cl844\gate_cl770_target_prep01
READ | pc | T5\cl857_cl417_handoff_session_2\gate_cl844\gate_cl770_stage1_stop
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\5209_10.4.42.241
WRITE | pc | T5\cl770_cl417_eval_implementation\cl770_recovery_stage1_generation_01
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
READ | 241 | /usr
READ | 241 | /proc
READ | 241 | /dev
WRITE | 241 | /tmp/cl770_production_recovery_acceptance_01/cl765gen01-healthy
WRITE | 241 | /tmp/cl770_production_recovery_acceptance_01/cl765gen01-fault
RUN | 241 | T5\cl770_cl417_eval_implementation\cl770_recovery_environment_fix_01\run_generated_target.sh
RUN | 241 | T5\cl770_cl417_eval_implementation\cl770_recovery_target_prep_01\generate_recovery_fixture.py
FORBID | 118 | /
FORBID | 142 | /
FORBID | 243 | /
```

系统路径只限已审隔离/命令及必要无敏感元数据，根父目录的必要创建不授权遍历其他子树。输入为生成内容，不把路径中 truth 字样视为真实标签许可。[C02][N01]

阅读关闭：新报告、探针、计划、freeze、核验器、构建器、词法检查器、差异、启动器及原始回执全文；既有治理和生成依赖按相同摘要前轮全文审查关闭。环境历史背景按最低摘要抽5130；新增工具均全文，因此最低摘要工具亦覆盖。未读取当前远端或受保护材料，未新连服务器。此前漏纳环境的审查方错误已在 C03 记载，本件确认修复，不新增科学裁定。[C01][C02][C03][C08][N01]

```claims
C01 | sha | cl770_cl417_eval_implementation/cl770_recovery_environment_fix_01/DELIVERY_CL770_ENVIRONMENT_FIX_01.md | 0511d75e1ba2066bc05d0e7fb2a0d9eb08ab31e868125ce62e4a66168d3d628f
C02 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_target_prep01/DISPATCH_CL770_TARGET_STAGE1_APPROVED.md | 047b96cc9d475e007194d7c809813b3917aea181842dcaa261e5bf9934bbb18a
C03 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_stage1_stop/GATE_AND_SUPPLEMENT_CL770_ENVIRONMENT_01.md | ee6f40be02ee925bdf32463f9133f159ba30dffa25a384a64a77056d22dccbe3
C04 | sha | cl770_cl417_eval_implementation/cl770_recovery_environment_fix_01/TARGET_PACKAGE_ENV_FIX_01.sha256 | b24948eafcf92ed1d4d99aa899e83b5b878f9b6a6cdc2bbb634d65a7fe73da41
C05 | exec | cl770_cl417_eval_implementation/cl770_recovery_environment_fix_01/run_generated_target.sh | c56e2e052d62bc1761638b22631d48b2491b97dc2d814889d747ae8e8ed0c3bb
C06 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5209_10.4.42.241/meta.json | 0c964216fdf799c988e0c6ca0c1321776e77903a07eb605a3fba8b1339b7bbdb
C07 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5209_10.4.42.241/stdout.txt | 7aadc6ff2b64f72a5817cd564d5bee93bf99165f51e7305ea23b6e09f6bf5dda
C08 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_environment_fix01/AUDIT_ENVIRONMENT.json | 70924744a0502b55eefd000d33c784dd0123d207d193d6ad1ba0d4dc72a7cce7
C09 | sha | cl770_cl417_eval_implementation/cl770_recovery_environment_fix_01/launcher_environment_01.diff | 140c35e894db7c028eae37999a4b7f76cebbb5a663c55ab3b8d8cfd2d0197620
C10 | sha | cl841_research_core_current_copy/SKILL_research-core_20261201_1301.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C11 | sha | cl634_replay_case_e2/SKILLS/executor-dispatch-writing.md | 73bba6ff356cbe8e65940b0ae4c1fa4f94983142ec71df142a9c546271c6f99a
C12 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C13 | exec | cl770_cl417_eval_implementation/cl770_recovery_target_prep_01/generate_recovery_fixture.py | de6ea8eec9d4c5934c433472785aa81cfe9280b2d708d48e74ed37fb8daef22a
N01 | nocode | 本次独立审查结论、既有授权的继续范围和未来验收要求，不断言生成或生产运行已完成。
```
