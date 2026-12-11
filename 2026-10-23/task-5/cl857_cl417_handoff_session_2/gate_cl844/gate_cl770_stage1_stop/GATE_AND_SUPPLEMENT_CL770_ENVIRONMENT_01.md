# CL770 Stage 1 停止把关与环境接入补充
Tier 1 - 目标环境工程准备；失败保留证据，不改变科学判据或真实用途。
Action: read-only cl131_post_seed2_tools/phase_b/ssh_log.py
写于 2026-12-02 10:25。收件为交付 DELIVERY_CL770_TARGET_STAGE1_PREFLIGHT_STOP.md 的原 CL770 会话。[C01]

结论：接受本次停止，不接受 Stage 1 已验收。沿负责人已经批准的目标环境预检目的，纠正环境读取范围，推进有界只读核验与本机最小修订；本件不恢复上传、生成或生产运行。[C01][C02][N01]

审查方错误：我前件没有纳入历史已用的项目环境，且接受了排除该路径的启动器前缀规则。这是工程定位遗漏，不是科学约束，也不是执行方越权或恢复实现失败。历史路径已有来源，不应继续盲试已知缺包的系统解释器；但历史 NumPy/h5py 成功不证明当前四包在隔离内都可用。[C03][C04][C05][N01]

本件适用当前 research-core、派发规则与纪律 v4；输入为停止交付、原始回执及已审入口，写入新本机环境修订目录和运输日志。远端限环境只读探针及临时内存命名空间，CPU 前台、隐藏 CUDA，无持久写入或数据访问。研究用途为保留原生验收的可解释性，不产生效果量。[C10][C11][C12][N01]

## 三列独立把关

| 项目 | 来源 file:line | 结果 |
|---|---|---|
| 原始身份与停止 | 5208/meta.json；AUDIT_STAGE1_STOP.json [C06][C07] | 脚本、请求、双流摘要一致，远端 rc=24；运输包装器返回零不代表环境通过。18 项本轮核验成立。 |
| 系统缺包 | 5208/stdout.txt；preflight_241.sh:35 [C08][C13] | 两种视图均缺 h5py/OmegaConf；外部 NumPy/Torch 可导入，内部报 libblas.so.3 缺失。不能由此断言服务器没装 BLAS，具体加载链未测。 |
| 隔离范围 | preflight_241.sh:117；5208/stdout.txt [C14][C08] | 私有 PID/mount/net/IPC、解释器及替代投影只读、无 NVIDIA 节点的探针观察成立。不是尚未创建的 case/control/input 全部生产挂载已验收。 |
| 资源及目录 | 5208/stdout.txt [C08] | 可用 36,924,801,024 字节超过计划 536,870,912；两根和父目录在该采样时缺席。GPU 两卡均为100%利用率，本件仍不占卡。 |
| 载荷及未生成 | AUDIT_STAGE1_STOP.json；原请求 [C07][C09] | 独立重核72件载荷。单次请求无上传、目录创建或生成调用；所查调用未生成现场材料。无完整主机审计，不将报告的“未发生”扩大为全机证明。 |
| 事前计划与分类 | records/preflight_freeze.json；verify_stage1_preflight.py:66 [C15][C16] | 保存计划与工具摘要匹配，记录时点早于SSH start；当前核验器把拒绝返回1。该顺序依据保存记录，不是独立连续会话时间认证。 |
| 外部环境来源 | 5130/stdout.txt；旧 CPU 锁 [C03][C04] | 已定位项目环境；旧记录有 NumPy/h5py 实际导入，Torch仅来源/版本，不含本次隔离导入；OmegaConf未由旧证据关闭。 |

## 执行方下一步

第0步核本件旁置 PASS、C01及原始回执/脚本摘要，针对各理由列反证；保留本次失败。本件是对前件工程读取范围的具体纠正，不要求负责人重裁 S3、修订 r5 或裁定 r5。[N01]

新增只读环境目录限下列精确子树；其父目录只作路径解析所需元数据核验，不扫描兄弟目录、权重、数据或运行产物。[N01]

```text
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
```

执行方自行编写新的只读探针及观察/期望表，在本机保存并打印摘要后，通过 C17 既有运输包装器对241作一次有界环境核验。探针以当前锁定启动器的隔离性质为依据，只增加该环境的精确只读投影；记录规范解释器、实际加载位置/版本/摘要、四包内外导入及只读/网络/设备隔离。前台调用沿原预检90秒总预算，子命令有更短界限，超时或不确定回执不重发。[C15][C17][N01]

如要解释系统 BLAS 问题，可在同一探针中只读检查对应库路径、符号链接和系统动态链接配置元数据；不据猜测投影整个 /etc。依赖指向新增环境之外时记录精确目标并停止扩大范围，禁止以打开数据树或放宽隔离解决。环境中有可执行包代码，按已有项目环境处理；不安装、更新或写环境，不加载模型/真实输入、不做 CUDA 运算。[N01]

同时在本机新目录准备启动器最小修订：支持这一个精确环境及其已核必要只读依赖，保留规范路径、解释器身份、网络/设备隔离、输入只读与原有界限。不要把前缀改成任意 /mnt 许可，不搬迁/复制环境，不以软链接伪装成 /home。工程实现由执行方选择，交完整差异和新摘要；原启动器和72件载荷原件保留。[C05][N01]

| 验收性质 | 保护约束 | 应拒绝情形 |
|---|---|---|
| 实际四包在目标只读隔离中导入且身份可绑定 | 目标原生性 | 历史来源代替实际导入、错包或外逃依赖 |
| 读取边界限确切环境及系统依赖 | 不接触真实数据 | 整盘投影、访问兄弟目录或放宽设备/网络隔离 |
| 修订限环境接入，生产源/生成数值不变 | 科学与恢复判据保持 | 改阈值、改失败分类或另改生产算法 |

交付新的探针/计划及事前摘要、一次原始SSH回执、现场内外加载证据、最小启动器差异/摘要、更新后的载荷清单草稿与读写调用范围。判据工具结果必须附原始观察；首个非预期环境失败就停止，不继续试其他环境。只读故障定位不应被写成生成通过。交付后停，修订入口经审查前不上传、不创建case、不生成；后续生产运行段继续另签。[C02][N01]

允许子代理/工作流，同受范围限制，结论由保存脚本与原始观察复核。不得修改既有环境、使用sudo、处理他人进程或访问其他主机。继续使用已有认证机制，不打开/打印凭据。[N01]

```access
READ | pc | T5\cl770_cl417_eval_implementation\cl770_recovery_target_site_01
READ | pc | T5\cl770_cl417_eval_implementation\cl770_recovery_target_prep_01
READ | pc | T5\cl770_cl417_eval_implementation\cl770_real_entry_integration_01\IMPLEMENTATION_LOCK_REAL_ENTRY_01.json
READ | pc | T5\cl857_cl417_handoff_session_2\gate_cl844\gate_cl770_stage1_stop
READ | pc | T5\cl857_cl417_handoff_session_2\gate_cl844\gate_cl770_target_prep01
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\5208_10.4.42.241
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log\5130_10.4.42.241
WRITE | pc | T5\cl770_cl417_eval_implementation\cl770_recovery_environment_fix_01
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
READ | 241 | /usr
READ | 241 | /lib
READ | 241 | /lib64
READ | 241 | /etc/alternatives
READ | 241 | /etc/ld.so.cache
READ | 241 | /etc/ld.so.conf
READ | 241 | /etc/ld.so.conf.d
READ | 241 | /proc
READ | 241 | /dev
FORBID | 118 | /
FORBID | 142 | /
FORBID | 243 | /
```

访问块系统路径限动态库/解释器及隔离探针所需内容，/proc 与 /dev 限本任务视图和只读 GPU 元数据；运输包装器为本机工具，受本件远端命令限制，不调用其删除/信号选项。探针自编代码先审范围、保存摘要，非一次性真实访问。原停止之后没有默认重试权限，本件仅恢复上述一次只读环境检查。[C02][N01]

SUPERSEDED-OK ssh_log.py 本件沿用5208实际使用且已核相同摘要的CL131包装器；cl447_s15为其他任务的特定变体，不替换本链工具。[C15][C17]

阅读角色：报告、计划、freeze、探针、核验器、运输工具与5208原始记录全文；旧5130为环境定位前提，背景抽查5129（两份旧输出中最低摘要）；独立工具闭合为运输包装器全文。前轮代码按相同摘要关闭。未读当前远端及真实保护材料。未连接服务器。审查方前件遗漏由本补充纠正，不归责执行方。[C01][C03][C07][N01]

```claims
C01 | sha | cl770_cl417_eval_implementation/cl770_recovery_target_site_01/DELIVERY_CL770_TARGET_STAGE1_PREFLIGHT_STOP.md | 3b7573bccb5c20baf9c366e4ad855a90f5549fb4904f37bdb55b780a06bd1f60
C02 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_target_prep01/DISPATCH_CL770_TARGET_STAGE1_APPROVED.md | 047b96cc9d475e007194d7c809813b3917aea181842dcaa261e5bf9934bbb18a
C03 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5130_10.4.42.241/stdout.txt | a1e81fe279f63cd41b04e1cfb7f809a26a888020e894328e31969064151c53ae
C04 | sha | cl770_cl417_eval_implementation/cl770_real_entry_integration_01/IMPLEMENTATION_LOCK_REAL_ENTRY_01.json | 08f06bd47bb35f20b73e23262e628f85c72bd30cdf6c80860d732eb4d26764cc
C05 | sha | cl770_cl417_eval_implementation/cl770_recovery_target_prep_01/run_generated_target.sh | 17cf24b8512f53c5733b05ce4c8cdf6ceec087f9904d796de50637c9fa983306
C06 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5208_10.4.42.241/meta.json | 2b245c9251a278ac1f2413fb60a8e17e0ab950936397aa4922719ae7b86445a4
C07 | sha | cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_stage1_stop/AUDIT_STAGE1_STOP.json | 589d90bff57a84d11de39581ec76ca9bee1f2aaeb3411d4b6cd00d64b3898b07
C08 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5208_10.4.42.241/stdout.txt | bd35b93adcd2ac60a21531d5274d4b92bb3b2ec93ba97e473bfc06924edc4b7e
C09 | sha | cl770_cl417_eval_implementation/cl770_recovery_target_site_01/preflight_241.sh | c73f1b59cacaaeb0bebbe8f13c65657c4bd8215292404e44100ce223ced00ac8
C10 | sha | cl841_research_core_current_copy/SKILL_research-core_20261201_1301.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C11 | sha | cl634_replay_case_e2/SKILLS/executor-dispatch-writing.md | 73bba6ff356cbe8e65940b0ae4c1fa4f94983142ec71df142a9c546271c6f99a
C12 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C13 | line | cl770_cl417_eval_implementation/cl770_recovery_target_site_01/preflight_241.sh | 35 | contains "candidate=/usr/bin/python3.10"
C14 | line | cl770_cl417_eval_implementation/cl770_recovery_target_site_01/preflight_241.sh | 117 | contains "--ro-bind /usr /usr"
C15 | sha | cl770_cl417_eval_implementation/cl770_recovery_target_site_01/records/preflight_freeze.json | 7389c1131dcf6ddb82e9cd70e4566273cb60b4f0966ab0378ff48a8b146747ba
C16 | line | cl770_cl417_eval_implementation/cl770_recovery_target_site_01/verify_stage1_preflight.py | 66 | contains "return 0 if ok else 1"
C17 | exec | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 已批准目标预检中的工程范围纠正、未来要求与审查限度，不断言目标环境已通过。
```
