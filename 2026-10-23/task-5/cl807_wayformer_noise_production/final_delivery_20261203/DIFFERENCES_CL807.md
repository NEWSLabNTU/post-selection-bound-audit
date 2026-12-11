# CL807 与冻结底本的逐文件差异说明

Tier 2 - 漏报计算差异会把模型绑定误当成数值等价；保留完整文本差异、内核绑定及门证据供逐项复核。
Action: none

本表按原派发 1.1–1.3、计划第 136 行和修订 04 分类。六份完整 unified diff 的源、目的与摘要见差异索引；它们是架构迁移的对照，不声称目的文件是逐行改名后的底本。[C01][C02]

| 冻结底本 → 本任务文件 | 实际差异 | 授权及不变量 | 验证 |
|---|---|---|---|
| cl286_forward.py → cl807_forward.py | 接入 Wayformer Window、四字段、地图、对象动作引擎、128 窗内批及三数组 adapter；增加 R/S 构造和输出裁剪 | 派发 1.1.2–4，1.2；32 槽、31 非目标槽，随机流、幅度及向量分配按冻结内核 | P/T/U/K、ZERO_RS、RECON、R/V [C03][C04] |
| cl286_gates.py → cl807_gates.py | 固定 AutoBot 计数改为登记表和实数计数；增加适配器边界与独立 ID 参照，两个范围分开 | 派发 2.1.1–11；容差与失败含义不改 | 26 份真实回执及原 23 个反例 [C03][C05] |
| cl286_gpu.py → cl807_gpu.py、cl807_gpu_admission.py | Wayformer 模型绑定和 MIG；按正式批处理 R/V；证书互斥、任务卷 1 TB 线 | 派发 1.1、1.5、2.1.8/11；补充 01/04 | 完整零幅、GPU 测量和原始证据调查 [C03][C04] |
| cl286_constructed.py → cl807_fixtures.py，构造检查在 cl807_gates.py | 32 槽合成数据；使用实际 Wayformer Top-1 入口和生产打分；只完成已存在依赖的子项 | 派发 2.1.5–7、2.2；其余分析子项留待另派 | 原 23 个反例；本次补足 4 个伪参照/零幅/并列反例 [C05][C06] |
| cl286_rinv.py → cl807_gpu.py 内调查函数 | 使用同颗正式批、重复 S0 批、批大小扫描，接入 Wayformer 输入/输出 | 派发 2.1.8；调查线 1e-4 m、失败线 1e-3 m，Top-1 改变失败 | 一窗调查重现 0.00017070770263671875 m；正式首行及重复结果逐位一致 [C04] |
| cl286_analysis.py → cl807_selector.py | 此交付只绑定原 aligned_mask 通用函数，k=31 时 N1b 对齐到 992；其余分析和读数器未建 | 派发 2.1.5、2.2；这是范围延期，不能宣称分析已迁移 | PREFIX 回执；旧 448 截断反例 [C03][C05] |

新增文件职责：[C01][C03]

| 文件 | 职责与边界 |
|---|---|
| cl807_frozen.py | 按冻结源摘要提取常数及 n_angles、draw_vectors、shift_row、noise_moves、build_noise_rows 的原 AST；无复制后手改公式 |
| cl807_reference.py | 只导入 numpy；按对象 ID 独立生成向量、平移及稳定排序，保护 T/U 独立性 |
| cl807_artifacts.py | R/S 份额身份、NPZ 元数据、索引、严格续跑和确切文件集；N1/N1b xy30，N2 full |
| cl807_selector.py | 对冻结 aligned_mask 的摘要绑定接口 |
| run_cl807.py | 已完成 CPU 源入口；生产总量门与五窗演练分别写回执 |
| run_cl807_r2.py | 用户授权修复范围切换的 GPU 生命周期；R/V 与访问检查的范围计算主体 AST 相同，改为顺次独立子进程 [C07] |
| run_cl807_production_candidate.py | 本次启动准备候选：相同已验证计算/存取函数，扩为 20 份和全窗，另加生产入口及放行文件摘要身份；默认模板不执行 [C08][C09] |

CPU 证据采纳：源运行完整完成后，以依赖字节相同和 CPU 方法 AST 相同为依据，只重新绑定代码清单摘要，保留原证据及 18 份源摘要。此前因训练护栏停止的 1,112 窗没有合并入完整 CPU 结果。[C10]

生产候选仍属待审工程交付。它继承原源入口的模型、缓存、账本、门和护栏，使用相同 produce/finish 路径；控制层真实目标机验证范围是计划枚举和未放行拒绝，本次没有以此代替未来正式运行或把 06 回执用于 07/08。[C08][C09]

```claims
C01 | sha | cl807_wayformer_noise_production/final_delivery_20261203/DIFF_INVENTORY.json | 2e9ad12198f38ab3fab274e13b47204290b1e6d84b033ce3839465705e71b84e
C02 | sha | cl807_wayformer_noise_production/DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0
C03 | sha | cl807_wayformer_noise_production/final_delivery_20261203/FINAL_EVIDENCE.json | 1895ae799d500c75665d586f5293ec09aa5ae27a381d367c9f13f95977e210c1
C04 | sha | cl807_wayformer_noise_production/records/CL807_POSTZERO_STATUS_02_20261203_RAW.txt | e061ccdd943565905cae7ae4e7ebc7b0b419d965422b0675d1f7c37809279b13
C05 | sha | cl807_wayformer_noise_production/records/CL807_FIXTURE_V1_RAW.txt | 1d35cb8999a69913ce43ae076dedbb035a4fc6774b16bb3cf6ce849510a18f75
C06 | sha | cl807_wayformer_noise_production/records/CL807_FINAL_NEGATIVE_CASES_RAW.txt | 95d560e33d7e0d41d07d928f72bd39643b2f521f58375b13496a02fbbbdc7c50
C07 | sha | cl807_wayformer_noise_production/records/CL807_SCOPE_REPAIR_TEST_RAW.txt | 991855c918a580b59a76e669c7a5ecc1050a12bb9cf6a42ccdab7c70b40581cf
C08 | sha | cl807_wayformer_noise_production/records/CL807_PRODUCTION_CANDIDATE_TEST_R2_RAW.txt | 99ad648d07ee7558e2e7299195e45b248670aea18e6c1e6d0f3dded90769b533
C09 | sha | cl807_wayformer_noise_production/records/CL807_FINAL_CANDIDATE_PLAN_RAW.txt | 3764a8b2398de33f9c54eb91ce132ded2d6aeeac3b84b1969b496c61c65fff91
C10 | sha | cl807_wayformer_noise_production/records/CL807_CPU_REBIND_20261203_RAW.txt | 2096117d77a7a4ba7399c29e879c84d4fe7f763bb7f2a4c017e46576059abf67
```
