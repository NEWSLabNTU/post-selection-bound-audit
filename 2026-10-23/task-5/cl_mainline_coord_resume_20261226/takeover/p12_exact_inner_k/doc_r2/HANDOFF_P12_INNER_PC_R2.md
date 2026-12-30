# P12 平面精确内积候选

Tier 0 - 本机可重建的工程比较，仅消耗合成样本时间。[C09][C10][C12]
Action: none

## 第零步

统筹对本岗直接派工，仅在本机编写和对照。07 两技能与核对纪律 v4 按本机原件核符。本次只接触原表指定五份程序，未发现与分工冲突的证据。paired_h 仅静读，未动配对抽号和固定上端，未接站或读取研究物料。[C01][C02][C03][C04][C05][C06][C17][C18]

## 实现与可用边界

1. 原内积把一帧两轴乘积相加后乘本帧计数，再按总帧计数求均值。新件在同一计数和同一组分数上把两轴展开，各乘积分子的整数乘本帧计数，同分母整数相加，不同分母两两精确归并，最后除以同一总帧计数。整数加乘与分数归并均精确，计数为 0 的项无贡献。原残差、根区间、投影、求逆、候选、证书字段和阈值均不动。该改动保留最终分母的大小。字典额外空间取决于不同乘积分母数，最坏每轴每帧一项，大型投影的分数操作仍可能很慢。[C02][C03][C07][C08]
2. 验收计划和脚本摘要先存，前后核同。本机自造样本按原版本逐项比较，四路径的证书 13 字段相同。原初值重启、W、执行与接受、缺证明、负质量和锥约束等正反例见原输出。轴规则只用拒绝调用的替身，未检全链拟合或分层，未运行两千抽。拟接入还需同名新件及受影响的清单另作版本绑定，原件与在途作业不动。[C04][C05][C07][C09][C10][C11][C12][C13]
3. 本机同一批次三次中位用时，单位为纳秒。24 窗普通内积 5165800 至 774500，方向内积 622983500 至 15063900，4 窗双列整证 44698100 至 14726900。不同规模与解释器不能用这些数承诺提速。只计合成段，未计站端全轮耗时与内存。[C10][C12]

## 前提与命令

前提 1 用原清单、五源、派生件和逐行差异。前提 2、3 用计划、测试及前后底单，原命令在底单第 12 项。除版本和纪律作背景外，核对工具及其输出单列。命令与文件变动名扫描截至首次验收后摘要，共 12 项。其后只记录本机审计、说明和文证。点名的本地输入无缺，未查现场。[C01][C08][C09][C10][C11][C12][C13][C14][C15][C16][C17][C18]

```claims
C01 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29j/AB_29J_STAGE.tsv | 3b2d530a3a4b5de812673d130f4851c4314c541a7681bf33423e7c2ccc84d776
C02 | sha | cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py | 2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71
C03 | sha | cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py | 377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc
C04 | sha | cl1329_keyan11/primary_29a/block_29g/reduce_29g.py | 596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa
C05 | sha | cl1329_keyan11/primary_29a/block_29g/blocks_29g.py | f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4
C06 | sha | cl1329_keyan11/primary_29a/p12_29h/paired_h.py | 27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b
C07 | sha | cl_mainline_coord_resume_20261226/takeover/p12_exact_inner_k/plane_29d.py | 9a614677395284455cf1055c61ae5ee19bb7f4311483b481740fbb0e2353bacb
C08 | sha | cl_mainline_coord_resume_20261226/takeover/p12_exact_inner_k/records/inner.diff | b8d6cc3e16ac049f8af3155306a9a212a3a151e9f29cbf62e47a96cc48dd567e
C09 | sha | cl_mainline_coord_resume_20261226/takeover/p12_exact_inner_k/PLAN.txt | 6f7aab630d41e620912cc309111012897a9c56e3f281cfdfc15987ced49fac4b
C10 | sha | cl_mainline_coord_resume_20261226/takeover/p12_exact_inner_k/test_inner.py | 9844868c9677694b81dfa72239bb51fdea56777c5c05c5b8288caeb1c7795a74
C11 | sha | cl_mainline_coord_resume_20261226/takeover/p12_exact_inner_k/records/pre.txt | 8f666573a38e6e5e145cc14348091af9e06b04256d486f98939266120e8c7ce6
C12 | sha | cl_mainline_coord_resume_20261226/takeover/p12_exact_inner_k/records/test.txt | 4a6f68275a3e3dd829a114f58d099e75e966fa9b51ae0c90e2bdc87b21625ee8
C13 | sha | cl_mainline_coord_resume_20261226/takeover/p12_exact_inner_k/records/post.txt | 3c7eb11d73111568e6638935f6ee528116e683b9ed5adfb2df07201c334c5a1d
C14 | sha | cl_mainline_coord_resume_20261226/takeover/p12_exact_inner_k/records/commands.jsonl | 97ef3060d30dd2bce56dcc3f2403c92ab08580be7f314f9d9f2da565b2ec874c
C15 | sha | cl_mainline_coord_resume_20261226/takeover/p12_exact_inner_k/audit.py | 50757a06cd4abe952fe28150921cf3a2150aa5a6b6db9bb5659ae82ca3a2f168
C16 | sha | cl_mainline_coord_resume_20261226/takeover/p12_exact_inner_k/records/audit.txt | 941ea1b89335b7c729649810ff3105a404b4e473df9506d39dbe10b81219a23a
C17 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C18 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
```
