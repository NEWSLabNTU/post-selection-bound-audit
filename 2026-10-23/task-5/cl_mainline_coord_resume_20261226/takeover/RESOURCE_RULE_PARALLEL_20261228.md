# 排期更正　无实际依赖的已批工作并行 [C13][C2590]

Tier 1 - 仅调整工程排期，不改变实验判据与权限 [C13][C2590]。
Action: none
台北 2026-12-28 00:12。本人本次直接指示适用于本线各执行岗及后续新增工作。按研究规范第 07 版及核对纪律 v4 执行。延续显存规则 [C13][C27][C1800][C2191][C2192][C2193][C2590]。

1. 先列每项实际需要的前序产物和资源。无依赖的已批工作就绪即并行，能提前做的准备、核验、计算及时做。若只在最后核收时需要别项，合并核收等齐，独立计算先做。不得以同一岗、同一机器、同一批次、交付次序或方便值守为由排队。任务间没有输入关系、但旧工程入口强制等候的，立即报告并改掉多余的工程等待，保留原证和身份核验，不用虚构完成件放行 [C13][C2590]。
2. 用卡按目标设备的实际可用显存判定，足量即起，共卡不等无人或零利用率。同刻拟发同卡数项时核共同增量，已反映在实余里的量不再扣。只够部分则先发可容纳项，释放或余量够用即接其余，不卡独立 CPU 工作。不加一刀切的保留比例。真实资源冲突、同名独占写、不可并用的授权或输入未齐才限制受影响的部分，指出所缺和下个可用条件 [C13][C2191][C2192][C2193][C2590]。
3. 同一工作只办一次，各笔独立记录、取退出、核收。原单有明确串行文字时，本线按本人新要求逐单校正排期条款，其他签字、纪律、账目、权限和停点不变。不要借此碰未批实物、增开实验、接标签、启停其他进程或重开已结任务。只凭本件不新给现场权。已开工作继续值守，独立错误不误作全部作业失败，关联的共有异常按原约束停报 [C13][C1800][C2590]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2191 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_vram27.json | 347c01cb5b278549abc4bcb532bde2b871c06510007b59b7269a71d7e97d10bd
C2192 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_VRAM_20261227.md | e87c9f384685e6c5726134c8d26045d51f2b19fb915a09e065db61658762c620
C2193 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_VRAM_20261227.txt | 7b14c36ca3dd3a808afb270eceb017f18a38d692d038d0c731b75096c66f512e
C2590 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_parallel_28.json | 2e208ffcf8f65196a45d7a7832e3b26381d80f1d3c177211d206af46c14817de
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
```
