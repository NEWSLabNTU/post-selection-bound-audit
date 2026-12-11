# CL807 06：统一 NAS 输入准备交付及 WALK 差异

Tier 1 - 输入位置绑定错误可使续跑混用来源；本次可重新准备，未提交生产。保留原缓存、旧候选与准入拒绝。
Action: none

CL635 / reviewer-tools v5。当前 research-core 应用文本在记录快照中。执行依据为新 NAS 派发，摘要及相邻 PASS 在第 0 步核实，未发现有文件或现场证据与该派发的准备前提相矛盾。[C01][C25]

## 1 交付结论与现场位置

**NAS 输入已备齐，目标非前向计划通过；此交付没有解除生产准入 HOLD。** 原拒绝保留，未重新 admission-probe、未变更 1.10 或取新基线寻求通过。[C02][C11][C16]

既有挂载为 /home/thsxw/labdrive_home，来源 thsxw@140.112.28.100:/home，类型 fuse.sshfs。根目录可写，挂载下没有 thsxw 分支；因此按派发直接创建专属 wayformer_cl807 目录，没有改挂载或访问其它成员目录。[C26][C27]

实际解析后的缓存路径如下；父、子进程及续跑绑定同一路径。[C03][C07][C14]

```text
/home/thsxw/labdrive_home/wayformer_cl807/history_7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d
```

共 2,915 个历史 NPZ 加 INDEX.json，合计 2,916 文件、4,559,505,374 字节。每项名称、大小、摘要均在 NAS_COPY_RECEIPT_S06.json；索引身份沿用源 WAVE，分片摘要沿用已验收索引。#1969 对每项校验本地来源、NAS 暂存及发布后回读，最后发布索引，返回 0。原本地缓存没有搬走。[C03][C12][C19][C21]

实际完成回执与此前按来源清单生成的期望字节完全一致；期望文件在完成前不作为复制成功证据。发布完成的实际回执也由目标计划再次核对摘要。[C20][C11]

## 2 精确候选与模板

本机根目录为 T5/cl807_wayformer_noise_production；以下文件的目标对应件均在 /tmp3/thsxw_wf/cl807/s06_nas_input_prep。#1973 逐项验证目标摘要与交付字节相同。[C11]

| 材料 | 本机文件 | SHA-256 |
|---|---|---|
| 生产候选 r3 | code/run_cl807_production_nas_r3.py | 07e312a884b2d03f65f1dacaa4e26d0569560f6434ca1698b442962bbf8ac9dc [C04] |
| NAS 读取适配器 | code/cl807_nas_input_r1.py | e3cf1d70eba7fe1657050ec7fb4dc52ffba72e52814edbf3a28422654e3995b1 [C05] |
| 未放行模板 | PRODUCTION_RELEASE_TEMPLATE_CL807_S06_NAS_r3.json | 70e1bf3179990ee8c4b7e05584604203ed30af4f02d5b54b8b6239c90f7a5112 [C06] |
| NAS 输入绑定 | NAS_INPUT_BINDING_S06_r1.json | 623a916e127b23997522e5463b2441dc1a54faa0ddf8bbaa46250585025ef485 [C07] |
| 全量复制回执 | NAS_COPY_RECEIPT_S06.json | 0d68a41a337585908ce22614c5cee58d853effb636d8053fab0b3cf5a7953671 [C03] |
| 既有 MTR 控制模块 | code/cl807_mtr_control_r1.py | d914f2503f6d48eacd819c6ef38ae38e56afa4e39cf8408c884a89e8263c8ab0 [C08] |

模板维持 DRAFT_NOT_RELEASED、两个 approval 字段为空；其训练保护仍绑定既有 s06_admission_prep/MTR_WATCH_BINDING_S06_r2.json。没有移动或修改 GPU1 MTR 的输入与 checkpoint 归档配置。[C06][C16][C18]

## 3 最小 WALK 增量：实际 reader 和续跑

原 WALK 的份额顺序、模型、幅度、R/S、数值内核及本地预测目的地保留。完整工程差异在 PRODUCTION_MTR_R2_TO_NAS_R3.diff；原 share_worker AST 比对相同。[C10][C13][C22]

1. 将生产入口候选和未放行模板改绑为本交付 r3；新增 NAS 模块和输入绑定摘要。正式父入口仍需另收实际批准件，当前模板拒绝生产。[C04][C06][C13]
2. 统一构造入口调用 nas.initialize：先核原 WAVE、源代码清单和原缓存内容身份，再用 NAS 路径调用原 load_cache_index。已完成的门仍从原 records 读取；没有改写源 WAVE 的旧定位器。[C14][C21]
3. 生产工作者的 self.window 经 nas.window 调用原 load_window；原 npz_read 校验并解码同一批读取字节，随后复核 history 身份。路径核对在实际索引和各窗读取前执行，挂载丢失、路径改变或文件缺失即拒绝，没有本地回退。[C15][C28][C29][C13]
4. 输出头新增 NAS 绑定摘要、模块摘要及实际缓存路径。父层派生子进程使用相同入口、release 和摘要；续跑使用相同构造和 reader。原 Share 继续核头、键、输入摘要和已提交配对，不删除既有提交；不同 NAS 身份拒绝复用。[C17][C30][C13]
5. NAS 输入在生产中按只读方式打开；预测、份额索引、运行回执和最终预测清单继续写原 /tmp3 目的地。NAS 不可用时异常传播停止后续份额，保留原已提交工作，待同源恢复。没有新增自动回退、迁移或恢复进程。[C15][C17][C30]
6. 本次 plan 移除原候选中的 admission-probe 操作，并且不采集 MTR 基线；真正 parent 的原训练保护逻辑未放宽。这是准备计划的入口变化，不是对第一次拒绝的重判。[C10][C31][C02]

## 4 实际非前向证据及限制

#1973 的既有 plan 构造出 2,915 窗、20 份；通过 Python open 审计记录实际打开的 NAS 索引和原来 5 个选定窗口，其中一个候选数为 0。六个路径全部来自 NAS，模式均为 r；审计若触及原本地历史缓存即拒绝。生产目的地在检查前后均不存在；末尾计算进程读数仍为 GPU1 上原 PID 632320。[C11]

这不只是输出头声明路径：实际索引和负载经过生产候选共用的构造、窗口 reader，并经过原分片/历史校验。全量复制证明 2,916 个文件字节相同；此计划解码的是既有 5 窗，不冒称重新解码全部窗口或重新运行完整科学门。[C11][C12][C28][C29]

本机 11 项核对覆盖 NAS 路由、挂载丢失、缺文件、拒绝本地定位器、同源与变源续跑、子进程绑定、未批准拒绝和 worker AST。失败用例是新本地夹具，未破坏真实缓存；没有实际拔断 NAS，没有速度对照、模型前向或生产父/子进程提交。[C09][C13][C16]

验收计划逐项列出属性、来源、脚本及首次执行前记录的摘要、通过例和单字段拒绝例。复制字节损坏的拒绝沿用既有摘要机制并核代码，没有人为改坏已验收数据；区分于本机实跑的失败夹具。[C24][C12][C28]

仍需启动审查处理：原 MTR 准入拒绝及基线/后续采样窗口的适用性；再绑定实际批准文件和 approved release；启动时核资源与余量。真实 20 份生产和最终清单均属于后续启动，不在本交付内。本次没有给出 NAS 生产吞吐估计。[C02][C06][N01]

## 5 前提、生成和动作范围闭合

| 角色 | 本次决策所依赖材料与用途 |
|---|---|
| 前提：授权 | NAS 派发与相邻 PASS；原准入拒绝回执；当前 research-core 快照，决定准备范围和拒绝保留 [C01][C02][C25] |
| 前提：来源 | 源 WAVE、已验收索引身份和 step-1 清单；生产 r2、原 Run、history/storage、Share 的生产者及消费者，核对内容身份和读取/续跑语义 [C21][C26][C27][C28][C29][C30][C32] |
| 前提：现场与结果 | #1967–1973 包装器请求、原始输出；全量复制回执；实际 NAS open 轨迹与本机拒绝证据 [C03][C11][C13][C16][C19] |
| 工具 | 派发内发布脚本、候选生成器、模板/期望清单生成器、实际回执提取器、非前向计划脚本、SFTP 批次、本机核对及审计脚本；执行位置在同名 records，来源和调用见会话审计 [C09][C12][C18][C23][C24][C33] |
| 背景 | 原 WALK（本次背景集合中按最低摘要选中，全文复读）；原科学门沿用此前交付，不增加科学任务 [C22] |
| 自有附带闭合抽取 | 本次附带闭合集合为本机拒绝检查原始输出，按最低摘要选中并复读，11 项与原始输出相符 [C13] |

候选由已交付 r2 经 build_nas_candidate.py 生成；数值包继续经原清单验证。新 NAS 模块为本次源码，模板由原未放行模板加上 NAS 控制身份生成。期望复制回执由 #1968 清单生成；实际回执在 #1969 完成后提取并逐字节比较。没有从期望文件推定现场完成。[C23][C10][C11][C20]

审计覆盖本会话首次保存的 NAS 请求至 #1973 输出：父层 40 次调用、7 次目标包装器调用、0 个子代理，未命中进程信号或删除移动 shell 关键词；SFTP 另以批次和输出绑定。Python rename 限于新建暂存件发布至本次新缓存，没有删改原本地源。端点之后是本地回执及门检查，范围限制写在审计中。[C16][C18][C12]

自有工具偏差：首版审计把 Windows write_text 的换行转换误当成请求变更，失败后未作任何目标重试。r2 逐字核该转换后的日志，并核元数据摘要与执行前脚本原始字节一致；7 项均相符。一次过宽的包装器日志文件名枚举输出被截断，未作证据，后续使用确切 #1967–1973 路径。[C16][C33]

未读/未做：checkpoint 载荷、标签、其它成员目录；实际 approved release、正式预测目录和生产结果尚不在本交付中。没有新科学结论，也没有未获证据支持的完成声明。[C06][C11][C16][N01]

```claims
C01 | sha | cl807_wayformer_noise_production/DISPATCH_S06_NAS_INPUT.md | eea9611aaadf63bfe2e1d1dce97fce79af559edb039c246440e86fe8cd8e3c90
C02 | sha | cl807_wayformer_noise_production/final_delivery_20261203/TARGET_ADMISSION_MTR_R2_STOP_AND_WALK_DELTA.md | 2296867e9e15bd29e76379ae65f02e9b79d4538a8f6abf8ad1b7c99431eaac2c
C03 | sha | cl807_wayformer_noise_production/NAS_COPY_RECEIPT_S06.json | 0d68a41a337585908ce22614c5cee58d853effb636d8053fab0b3cf5a7953671
C04 | exec | cl807_wayformer_noise_production/code/run_cl807_production_nas_r3.py | 07e312a884b2d03f65f1dacaa4e26d0569560f6434ca1698b442962bbf8ac9dc
C05 | exec | cl807_wayformer_noise_production/code/cl807_nas_input_r1.py | e3cf1d70eba7fe1657050ec7fb4dc52ffba72e52814edbf3a28422654e3995b1
C06 | sha | cl807_wayformer_noise_production/PRODUCTION_RELEASE_TEMPLATE_CL807_S06_NAS_r3.json | 70e1bf3179990ee8c4b7e05584604203ed30af4f02d5b54b8b6239c90f7a5112
C07 | sha | cl807_wayformer_noise_production/NAS_INPUT_BINDING_S06_r1.json | 623a916e127b23997522e5463b2441dc1a54faa0ddf8bbaa46250585025ef485
C08 | exec | cl807_wayformer_noise_production/code/cl807_mtr_control_r1.py | d914f2503f6d48eacd819c6ef38ae38e56afa4e39cf8408c884a89e8263c8ab0
C09 | exec | cl807_wayformer_noise_production/records/test_nas_input.py | b575e210d5f6d36e881f1b9774017a8fefc0ababfabac7df31424d6b6df6b327
C10 | sha | cl807_wayformer_noise_production/records/PRODUCTION_MTR_R2_TO_NAS_R3.diff | 7ccee2a6d282a01dbf3561869a802022f577226942f71149f705c82a420e4d42
C11 | output | cl807_wayformer_noise_production/records/CL807_NAS_TARGET_PLAN_RAW.txt | regex CL807_NAS_NON_FORWARD_PLAN_PASS | exactly 1
C12 | exec | cl807_wayformer_noise_production/records/publish_nas_history_142.sh | 02216261459051224320e3e196062e4d005e03490c5978ad1f8e1aba18c3d87f
C13 | output | cl807_wayformer_noise_production/records/CL807_NAS_LOCAL_TEST_RAW.txt | regex ^PASS .+ | exactly 11
C14 | line | cl807_wayformer_noise_production/code/cl807_nas_input_r1.py | 71 | contains "run.cache=base.load_cache_index(run.cache_path,run.cache_sha)"
C15 | line | cl807_wayformer_noise_production/code/cl807_nas_input_r1.py | 99 | contains "return base.load_window(run.cache_path,run.rows[wid])"
C16 | sha | cl807_wayformer_noise_production/records/NAS_INPUT_SESSION_AUDIT.json | 3c455f3cb4d664a25003b0c293522d488ec1a11ba360a754060c1966d93cd9df
C17 | line | cl807_wayformer_noise_production/code/run_cl807_production_nas_r3.py | 142 | contains "command=[sys.executable,'-B',str(Path(__file__).resolve()),str(args.release.resolve()),args.release_sha]"
C18 | sha | cl807_wayformer_noise_production/records/s06_nas_upload.sftp | 7ee40a26385851efe24eb06c1b078b10c83021f51593e6ca02615b9eab3de62f
C19 | sha | cl807_wayformer_noise_production/records/CL807_NAS_COPY_RAW.txt | 3a1dd4a689e54fc7fc2791715084e78b864569f4753633e649a92796f40a0f91
C20 | sha | cl807_wayformer_noise_production/records/CL807_NAS_COPY_RECEIPT_ACCEPT_RAW.txt | 98518e0c60c6e81f10bcd9b17a541d7c43946bd6a1bdf964649f366cabaa06ef
C21 | sha | cl807_wayformer_noise_production/records/package_scopefix_r2/WAVE.json | 46b3ad57e28ae9006cc328195465a5c5ebeda946e75d6938bf5c65d23afa3f7c
C22 | sha | cl807_wayformer_noise_production/final_delivery_20261203/PRELAUNCH_WALK_AND_EVIDENCE_CL807.md | cfba4486593f8b07538068a4af0c13a58d724247e7147cc3c039b74b040d5215
C23 | exec | cl807_wayformer_noise_production/records/build_nas_candidate.py | 3efc25f01c0ea2609db63a17fcda06e0fe41ea34e0e8a1ba9383d87b40c3717a
C24 | sha | cl807_wayformer_noise_production/records/NAS_INPUT_ACCEPTANCE_PLAN.json | 36dbebec4e73354bf035499bd0f2b919bfd566788fa00107d8b4850e9433551b
C25 | sha | cl807_wayformer_noise_production/records/RESEARCH_CORE_NAS_APPLIED_SNAPSHOT.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C26 | sha | cl807_wayformer_noise_production/records/CL807_NAS_INPUT_STEP1_RAW.txt | 781d45cf458249ec560699fc6cde87ccdcc085b641d83946f2ede3b809ec9ec2
C27 | sha | cl807_wayformer_noise_production/records/CL807_NAS_INPUT_INVENTORY_RAW.txt | 3384684b2aa71ea2a97204e0338d2c3fe043ea90ef568d370c2ba11172b66cf5
C28 | line | cl471_wayformer_training/cl787_stage_a/wfledger/history.py | 250 | contains "values = npz_read(Path(directory)"
C29 | line | cl471_wayformer_training/cl787_stage_a/wfledger/storage.py | 78 | contains "data = Path(path).read_bytes()"
C30 | line | cl807_wayformer_noise_production/code/cl807_artifacts.py | 113 | contains "raise ValueError(f'existing share header differs:"
C31 | line | cl807_wayformer_noise_production/code/run_cl807_production_nas_r3.py | 50 | contains "if args.op=='parent' else None"
C32 | sha | cl807_wayformer_noise_production/code/run_cl807_r2.py | 41dddca1cc74eca8e116aa0bfa19a36c2c4fe6e54bcbb756746e37c019c5bc32
C33 | exec | cl807_wayformer_noise_production/records/scan_nas_preparation_r2.py | c6ada34180a41409df44fa969f2c6132450865639f23f42bdca2c93c0d4bac8f
N01 | nocode | 本段列出协调审查后续处置、未获当前执行授权的正式运行和未作的工作，不代表生产放行或科学结果。
```
