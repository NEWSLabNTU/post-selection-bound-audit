# 08 分段共卡：负责人本轮授权与执行边界

Tier 2 - 新启动会占用 GPU 并可能影响 07 交接；以绑定的指定共卡关系、显存预算和独立回执控制，按原分窗记录恢复。[C01][C02][C03][C04]
Action: launch [cl788_wayformer_ledger_stage_b/records/run_s08_segmented_20261205.py]

负责人在本聊天明确回复：**“同意你的分段共卡建议，请执行”**。该授权承接已交付的 REVIEW_S08_REQUIRED_AND_GPU0_SHARING_20261205.md，其结论是 08 的 model_check/formal 与当前 07 证书共卡，08 证书等待 07 连同串行抽验收尾后再接。现将该批准绑定到本轮具体调用版本，不再次请求相同授权。[C01][N01]

本轮可执行范围扩至 seed 20261008，目标仅为 142 登记 GPU0 7g.40gb MIG。沿用原三颗全量放行的 checkpoint、冻结缓存、每颗 2915 窗/2,563,170 动作、原模型控制和正式/证书/比较/access_check 顺序；GPU1 的原训练不变。[C01][C05][N01]

实际入口由新 scope caller、初始 GPU 包装器和资源策略组成；它们分别另记摘要及执行谱系。原 r6/r7 科学文件保持原身份，运行记录须联合新执行件读取，不能只报旧清单代指这次资源变更。[C02][C03][C04][N01]

08 初始每步需要指定 MIG 至少 28 GiB 可用；依据为完整 07 正式的约 26 GiB PyTorch reserved 峰值，外加 2 GiB CUDA context/库开销工程余量。该预算不改变科学阈值。入场对实际空闲量重读，并只承认绑定的 07 八个 parallel 工作者为共卡对象。[C01][C03][N01]

08 初始的父流程和 GPU 子进程使用独立进程组。发现 07 任一证书工作者已完成或其并发阶段已结束时，08 只停止自身初始进程组并留下原目录、部分分窗和交接回执，避免挡住 07 的旧空闲门；此异常分支停步交回，后续沿原已批准的新目录分窗恢复路线处理。正常完成 08 正式后先留可用索引回执，随后 CPU 等待 07 的完整完成与 settled/include，再启动原 08 证书/抽验/比较/access_check。没有修改或重启 07，没有向它或 MTR 发信号。[C02][C03][C04][N01]

本件不是标签、真值、噪声生产或额外基准授权；不新建常驻服务。共卡交接检查属于本次 08 父流程的阶段协调。仍保留原模型控制、抽验、装批调查与裁定条件，实际失败交回原始依据。[C01][C02][C05][N01]

```access
READ | pc | T5\cl788_wayformer_ledger_stage_b
READ | pc | T5\cl858_handoff_wayformer_review_4\wayformer_posttraining
READ | 142 | /tmp3/thsxw_wf/cl788
READ | 142 | /tmp3/thsxw_wf/train
READ | 142 | /tmp3/thsxw_wf/formal_v3_2
WRITE | 142 | /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008
WRITE | pc | T5\cl788_wayformer_ledger_stage_b
RUN | 142 | T5\cl788_wayformer_ledger_stage_b\records\run_s08_segmented_20261205.py
RUN | 142 | T5\cl788_wayformer_ledger_stage_b\records\run_s08_stage_shared_v1.py
RUN | 142 | T5\cl788_wayformer_ledger_stage_b\code\run_stage_b_r6.py
RUN | 142 | T5\cl788_wayformer_ledger_stage_b\code\certificate_parallel_r7.py
```

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/REVIEW_S08_REQUIRED_AND_GPU0_SHARING_20261205.md | d2ac6278b4283950071c33aff9db71766bf7079c0061e512c7e11006e949b94c
C02 | exec | cl788_wayformer_ledger_stage_b/records/run_s08_segmented_20261205.py | 15f4d85590909a1cf6a4131f313e6ec72152c3ec8e09c884860987c754fd5e73
C03 | exec | cl788_wayformer_ledger_stage_b/records/cl788_s08_shared_admission_v1.py | 1b00416b7ffa2a2cbb0883c94d42f830965351c6b3e8ed36564241e34e619d07
C04 | exec | cl788_wayformer_ledger_stage_b/records/run_s08_stage_shared_v1.py | 8ad367c403a5776b93fd2ecebc9162cd56ca518411fe6dd1bdc59401d7085e22
C05 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md | a6d99fd06f59576369560f2874e664c88b6cfb98003d562f4a742898f4e14dea
N01 | nocode | 本聊天负责人明确批准本方案并要求执行；本件记录已有授权、资源预算与阶段边界，不扩大科学量或真值访问。
```
