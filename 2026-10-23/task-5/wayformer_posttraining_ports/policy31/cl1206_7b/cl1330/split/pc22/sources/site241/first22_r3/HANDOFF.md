# Wayformer nuPlan · 241 首段候选 r3 与后续套用边界

Tier 3 - 误配首次成功或重复取件会损害唯一使用记录。限本机程序和替身验证。〔[C07][C08][C12][C19]〕
Action: none

## 交接结论

新索引请整组引用本目录 SOURCES.tsv、COLD.zip、COLD.tsv、RECIPE.json、trust241.py 和 environment.json。原 r2 仍作基线。包内 54 件代码、10 件配置，逐字比较仅 code/apply_session.py 一件变化。外层 trust241 只换成员表和配方两项摘要。配方仍为 UNBOUND，输入根不变。不要把本件当作第 13 项、授权、开封或安装凭证。〔[C01][C02][C03][C04][C05][C06][C07][C08][C16][C17][C29]〕

原 r5 向 Context 提交旧开发树的公开件与封存件路径，会被 phase 第 46–50 行的输入根检查拒绝。改动只涉及后续套用。本次未改旧树、旧代码或权限，不在新根落开发副本。原三颗开发拟合与退出对账不受影响。〔[C12][C13][C14][C17][C18][C19]〕

## 父进程和受托服务

1. 首段 trust241.run_once(service) 只接 build、compare。后续 apply 由另行核准的受托父层在全新隔离子进程完成。先验签、核主机、解释器、依赖、整树来源和无同名遮蔽。固定 241、原 tmux、原解释器 -I -B、禁用优化、隐藏 CUDA、禁 core。按绝对来源以 phase、apply_session 为键依序预载并注册在同一 sys.modules，再调 apply_session.once_from_verified_bootstrap(authority)。不能作 __main__ 或重复加载。phase 第 162–174 行在加入代码路径前已导入 consume、application，bridge 第 14–17 行还检查类对象身份。〔[C04][C05][C12][C14][C15]〕
2. 服务给出 verified_grant_for_this_process() 的 inventory、permit。原阶段锁内 verify_and_consume 必须按完整 pins 一次持久核销，返回匹配的 consumed_for 和 durable_receipt_sha256。前序六阶段原链和已收比较通过后，写入带 grant 的 apply.access，再恢复投影、批次、三份账本并重核。核销后即使尚未置 STARTED 就失败，服务仍须跨进程锁停。〔[C12][C14]〕
3. 每颗 fits 绑定 launch_id、public、blob、binding、manifest、archive_proof。public 与 blob 各只有 sha256，不接受路径。服务按 grant_receipt、system、launch_id、receipt、handoff、binding、manifest、confirmation 验独立首锁、对账和封存证明。verified_first_success 返回 locked_and_archived_for、public_bytes 及 take_handoff_once 能力。先验齐三颗，按 06、07、08 逐颗取。能力先移出，服务按同一查询防二取，原不可变 bytes 验摘要后原对象送至 bridge 和 handoff.load，核内外种子及原账本检查点。没有合法同次供件能力或独立证明就停，保留失败，不借恢复权限、复制或重试接续。〔[C12][C15][C19][C20]〕
4. 私有暂存仍由 open_private_staging、stage_pair、finish_staging 负责。三份都要覆盖。外部留存失败、崩溃、原号及核销记录，另核完成。父层、跨进程防重、真实受托供件与私存须由服务端落实，候选本身不授予这些能力。〔[C12][C14][C27]〕

## 实物、引用与合成分界

开发回执记录每颗 2,915 窗，241 GPU0 只对 P_diff 使用 CUDA。原 06 首令在调用前停止，三颗首次成功均锁并完成声明级对账。静态比对覆盖 43 件开发代码绑定、166 包记录集、三颗各自的正式账本及第 150 轮权重。08 用本线终态，三颗检查点、账本头与索引各异，开发缓存索引、窗口、折分及特征清单摘要相同。未见本线串颗或跨模型错引。未重读任何权重、数据、输出或封存物。〔[C10][C11][C19][C20][C21][C22][C23]〕

正式账本批量 128，菜单 K31。开发数值绑定为 RTX 5090、torch 2.11.0+cu128。候选的留出构建和套用在 241 CPU，前向绑定 142 GPU0 的指定 MIG，不能用开发实绩代替留出设备验收。应用只作私存。另获准的后续同窗主表走 Host.push、Registered、Host.finish，保留覆盖与分带，使用 19、44 切点和原阈值，26、52 不用于本线主表。〔[C01][C04][C10][C11][C12][C14][C15][C21][C24][C25][C26][C27][C28]〕

本包替身结果为三颗同一对象送达原解码器、15 类拒绝符合预期，含未核销、错号、错序、二取、摘要错误、内部错颗。仅截取 phase 第 162–173 行并模拟服务、前序与存取，bridge 仅到检查点核对。未运行完整 phase、数值套用、真实服务或主表。〔[C07][C08][C09]〕

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\COLD.zip | 14b81a33751d9ab158f248c998811f5e4b6fa9c89af2b08b265ab91c625e42aa
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\SOURCES.tsv | e4bd859385743781b59df190757388a039fbf054a8c6cc691d4a760bea1485b2
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\COLD.tsv | e1a8b04ed614d90db36fd7a383ac9d6b26063f495bbdff44ea31421bdf63ee4c
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\RECIPE.json | e96b75160abae3964b547f7fbfe809c8b57a672c3378c7f382827f24aa4517a0
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\trust241.py | 42a41923761c37c087e8a79e63b2dc8aa7fa3c93360c62409540f0d79decc300
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\environment.json | 4b9861a3094ad87cebe940c8b568619f31cac9816f8eb0950251a81c151c8160
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\verify_package.py | d8bb769775e5d9139ca06df6f57811d9d3b919c484aaf1c3f705b39f6caea70d
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\result.json | e1d23dc64aa9a1a17b6751091c7a4bd325854838e504513370e7fca5a61ae32f
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\PLAN.txt | a6c082d6cc21bce18b46521d4139f7b78a15bd225afac79730951981d1ab9bab
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\check_bindings.py | dcaf8400ac139c7d0e63abb0eb8bb968e2e65aa5e316319e27f266b2bb49951e
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\IDENTITY.json | 464ba2b23efe0eeb7adcb832e39162ca7752fa83620879b004a423c678d9f9e3
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\verify22\apply_session.py | add107d48f49895f2cf86690686b52ad4e27435b3698f58aa25ae27d44309297
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\verify22\buffer.diff | fc04fed0a8f8b94d4508d332d9fd183c03837070e0efd38b750701716477921f
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\phase.py | 0e5b94b219a6e4971a8fdb0c57658ecc47931c892b3ea6160ca9daa7923263fa
C15 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\ref22\bridge.py | 40df866436a1682f5b36f7a13b8c41da5ed4e1e5a641a460c94289bc2af2538d
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r2\COLD.zip | 7bb54e976aeafb17fc8869d349c752fefcd537884431463710f959287e3b02bb
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r2\RECIPE.json | 096afd7b83848b9dc05cfa5ab77a1ced3d251fe9f2c5c245cb6744b5b9df7dae
C18 | sha | T5\cl1304_keyan10_execution\wayformer\apply_session_r5.py | c343e3ff3388d2f1b60d226e2bdd268ed59beba36879d3d41843237f79064d81
C19 | sha | T5\cl1330_keyan10\wf\WF241_RECEIPT_r2.md | 612f6c8dcfa465b254dff36dfe5b93021344540810793d066f13be969196d9ce
C20 | sha | T5\cl1330_keyan10\wf\approval22\desk22.json | 9b0b270a050f58c2661561e05f91bc2640b0341303feacbe1229fefe4a024b48
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\mig142_pc_r1\joint_lf\forward142.py | e37f483ba6d8101e3b8584fdcba9449e9e1ed4787fce623b6f3f55cf3311ca88
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\REVIEW.tsv | 3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\supplement9\terminal08.json | b8c79ed2d21a1425929c0c0077c82bd79c44c70e1232f718bde2f798e5276edc
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\r2\adapter.py | a2696fbc189dc4aacefbc2eb9072742ec02dfa782f1165a2c1871e8b7c32d9cb
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\audit22\strata.py | 216ba9c7125934649834e6eb8888aff4e305931c83cb55dd7bd8f8eba9271f56
C26 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\wf\nuplan_apply_pc\p7_pc\p7.py | 5fd547dccac625fa5c3438f5344d56f69feed6237f68becced18f604930d6499
C27 | sha | T5\cl1330_keyan10\wf\approval22\addenda\WF_READINESS22_r3.md | 1fc25eda46889ff5c3b2e37760702aed693ca8253780761faddebe46fb585002
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\wf_k31_day_mt\a13_22\host13.py | a82f64752f660d659525c6e183928bc806c8d47fa9e3d33f86238609770c2d38
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\rebind.py | 16d3e056925d99a20924e6352beb2987d11f09528228bb185482e57e78853ad9
```
