# P12 正交投影的本机等值实现

Tier 0 - 可重建的本机工程比较，风险限合成检查时间。[C09][C10]
Action: none

## 第零步

直接接续统筹本机工程分工，按 07 两技能和核对纪律 v4。前次内积 R2 及相邻回执核同，原清单与五份源码摘要相符，未见相反证据。新候选整件为 C19，基于 C07，差异为 C08。原版、内积版均保留。[C01][C02][C03][C04][C05][C06][C07][C08][C17][C18][C19][C20][C21]

## 1. 算法与边界

设 G 是原加权平均 Gram 矩阵，h 是原始方向与各列的内积。沿用原顺序、同一可逆性检验与同一基系数 c。对全部保留列检查 h 减 G 对应基列乘 c，无论相关性。因无质量帧的修正取 0，修正总平方为总质量乘以 c 在基子矩阵上的二次型。按原平方根的上包络 L 缩放。每一原列和目标都独立计算原始方向内积减去该向量与基列内积乘 c，再除以 1+L，原列包括曾去重和全空者。[C02][C03][C07][C08][C19]

原始方向逐帧范数不超过 1。按表达中的实列独立复建修正总平方，并核不超过 L 的平方。每帧非空权重为正整数，故各帧修正的范数均不超过 L，三角不等式给出最终单位界。若上述充分条件不齐则沿原式逐帧展开核。正交证书的 z 改为不可变表达，支持迭代、索引及切片，逐项值按旧公式生成。要求元组类型、串行化或迁移至其他模块时，应先在同域取 tuple 还原向量。旧版直接按原字段读取的两种接受路径已在本机比对。正式接入仍须另核清单及下游使用方式。[C02][C04][C08][C10][C12][C19]

## 2. 验收与反例

预先写出计划、脚本和摘要。原版、通分版和本件使用相同自造样本，逐字段检查证书，正交方向逐项还原。混合例覆盖从属列、零质量帧、第二轮增列和翻转重复列，另有空解、无活跃列与精确零残差等情形。错误系数、越界原方向、篡改方向及原列内积数目均被相应检查拒绝。计划、程序前后摘要相符。[C09][C10][C11][C12][C13]

## 3. 本机计时与前提

三次轮换的整证中位用时按纳秒列出，最后一列只计另行逐项展开。两窗三次波动明显，不承诺站端整轮速度。分母位数、精确系数的运算代价及表达引用的原列仍保留。[C10][C12][C19]

| 合成窗数 | 原件 | 通分版 | 本件 | 另行展开 | 来源 |
|---|---|---|---|---|---|
| 1 | 144589800 | 103853900 | 8979300 | 13633600 | [C12] |
| 2 | 2072708700 | 1446769500 | 49469300 | 167634700 | [C12] |

命令及变动名底单截至首跑和随后摘要，覆盖 10 项。底单中第 1 至 4 项为前提 1，第 5 项为工具，第 6 至 10 项为前提 2 与 3。审计工具和此后文证另列，环境与纪律为背景。点名输入无缺。只读五件普通源及上版本机件，轴导入为禁止调用的替身，配对上端程序只静核。未接站或实读，未动原版本和在途作业。[C01][C06][C10][C14][C15][C16][C17][C18]

```claims
C01 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/AB_29J_STAGE.tsv | 3b2d530a3a4b5de812673d130f4851c4314c541a7681bf33423e7c2ccc84d776
C02 | sha | cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py | 2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71
C03 | sha | cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py | 377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc
C04 | sha | cl1329_keyan11/primary_29a/block_29g/reduce_29g.py | 596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa
C05 | sha | cl1329_keyan11/primary_29a/block_29g/blocks_29g.py | f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4
C06 | sha | cl1329_keyan11/primary_29a/p12_29h/paired_h.py | 27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b
C07 | sha | cl_mainline_coord_resume_20261226/takeover/p12_exact_inner_k/plane_29d.py | 9a614677395284455cf1055c61ae5ee19bb7f4311483b481740fbb0e2353bacb
C08 | sha | cl_mainline_coord_resume_20261226/takeover/p12_projection_k/records/projection.diff | ae3ec23399e82de6c714f076eaaf1896e100b079932539e7a9d1879a292d9bc2
C09 | sha | cl_mainline_coord_resume_20261226/takeover/p12_projection_k/PLAN.txt | 0dd756d7c40055f0eda03c50905bc9f43011882069f32551edea17f02ed98547
C10 | sha | cl_mainline_coord_resume_20261226/takeover/p12_projection_k/test_projection.py | 4c2caf10f2825b93adf84fa367b75731c3918da6b8018d057bf290c3d99820e0
C11 | sha | cl_mainline_coord_resume_20261226/takeover/p12_projection_k/records/pre.txt | 314a31d8fd06d39bf1f22c3d046b3d3d4c9a4f9cf92e047cd422ac902d9c7a3d
C12 | sha | cl_mainline_coord_resume_20261226/takeover/p12_projection_k/records/test.txt | 3607c381536566278362989385a24abd6d949e791e738747a3ae08010d0a8517
C13 | sha | cl_mainline_coord_resume_20261226/takeover/p12_projection_k/records/post.txt | 1f68bb29bfa1badccf0017074df7feeb3b4b616eccd11b94c60db92efb884354
C14 | sha | cl_mainline_coord_resume_20261226/takeover/p12_projection_k/records/commands.jsonl | 433ccda70b5d0937eea483ec72017e699bddaaffb807ab9297892e7207eb2a4e
C15 | sha | cl_mainline_coord_resume_20261226/takeover/p12_projection_k/audit.py | c7fbccd3d9048c4298803ec47bb41672ce8313af5fbf7b03cad55b94b71f180b
C16 | sha | cl_mainline_coord_resume_20261226/takeover/p12_projection_k/records/audit.txt | f93b97a6f9300dfa36d38ba12b932fd2c88ae6e067c2691ac78164e3f5c9368b
C17 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C18 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C19 | sha | cl_mainline_coord_resume_20261226/takeover/p12_projection_k/plane_29d.py | a8791fe865c4a3e27586d922af867e190723dbda6f94809a855957a72baf4c24
C20 | sha | cl_mainline_coord_resume_20261226/takeover/p12_exact_inner_k/doc_r2/HANDOFF_P12_INNER_PC_R2.md | 37fe3b946da1dc273295b46afb510de1fe4e01bd2e61e19b5d6654c69cba15aa
C21 | sha | cl_mainline_coord_resume_20261226/takeover/p12_exact_inner_k/doc_r2/CLAIMS_HANDOFF_P12_INNER_PC_R2.txt | 28c08fed7e17c2bfb742addebd1f619c06acc71311eaa377346e59e0f53178b1
```
