# CL1166 r2 第 5 节｜CL1165 子集完成、PC 收尾停报与 CL1168 单机估时

Tier 2
Action: read-only

**交科研（8）｜243 不分担，留出集账本全部留在 142。** 原登记在 243 完成三颗各两遍 31 窗，六次对生产参照均有字节差异。243 自身每颗两遍逐位相同。按 CL1165 第 4 节第 2 路处理，未执行全量或中转。PC 等待程序在远端完成后解析结论时报错，按第 3 节停下，没有重挂。[C01][C03][C05][C20][C22][C23][C28][C35][C37]

## 第 0 步与预读

CL1166 r2、所指 CL1165 和后续 CL1168 均先核转发摘要及相邻回执，末行通过。批准的四脚本、身份结果和固定输入均核同。未发现与批准理由矛盾的直接证据。X-1 依据 CL1165 记为“无法确立，架构不同”。原脚本仍打印 private_required，按批准保留原字节及身份绑定，未建私有环境。[C01][C02][C03][C04][C05][C06][C08][C09][C10][C11][C12][C13][C14][C17][C26][C30][C33][C34]

预读原文为 records/pre66_raw.txt，SSH 7669。服务器时间 11:13:05，五个独占目标全部不存在，唯一 GPU 编号为 GPU-504f0769-b94e-4232-054b-4e32ae1ebbbb，空闲 21,878 MiB，NDPNet 08 匹配为空。满足前台登记条件，首次显存未过门。PC 登记一次，两个脚本、加载清单和实际身份决定文件传后均回读，始终保持 28,668 MiB 门、两读间隔 15 秒及批量 128。[C03][C05][C08][C09][C10][C11][C16][C17][C18][C19][C21][C22][C24][C26]

## 1．用时和硬件

PC 前台 2026-12-14 11:16:44 至 18:17:45，含等卡共 25,261.05 秒，约 7 小时 1 分。先收到 40 次 WAIT，最后一次调用 7796 在 PC 12:42:39 至 18:17:44，含装载、各遍之间的资源等待与计算。A 遍 06、07 结束后发生长时间等待，后来同一次启动器继续跑完。没有据此估纯计算时长。PC 和 243 均用 UTC+8，机器时钟有偏差，用时按 PC 同一时钟。[C20][C22][C24][C26][C28][C35][C37]

243 为 GeForce RTX 5090，驱动 580.105.08，显存总量 32,607 MiB。A 遍 07 运行时曾采到全卡空闲 276 MiB。批准程序未留本进程分配或保留峰值，不能将全卡瞬时用量当作进程峰值。142 生产记录为 NVIDIA A100-PCIE-40GB，GPU0 的 MIG 7g.40gb，三颗均指向同一 MIG，驱动版本在此次核查记录中未知。[C09][C10][C19][C28][C29][C30][C39][C40][C41][C42]

## 2．数值结果与 PC 异常

原始六块和结论行见 records/blocks66.txt，原始全量标准输出见 SSH 7796 的 stdout.txt。下表每行适用于该颗 A 与 B 两遍，各 31 窗、54,354 个动作。差异行指轨迹、概率、top1 三数组中至少一处字节不同。XY 为前两坐标最大绝对分量差。两遍对参照的统计完全相同。[C10][C13][C15][C23][C26][C28][C37]

|种子|每遍对参照差异行|最大 XY 差，米|最大概率差|Top-1 变化|243 两遍差异行|依据|
|---|---:|---:|---:|---:|---:|---|
|20261006|54,354|6.103515625e-05|1.0132789611816406e-06|0|0|[C23][C28]|
|20261007|54,354|6.103515625e-05|8.344650268554688e-07|0|0|[C23][C28]|
|20261008|54,354|3.814697265625e-05|9.238719940185547e-07|0|0|[C23][C28]|

远端原文为 `SUBSET60 0` 和 `CL1160 COMPLETE`，SSH 7796 退出码 0，标准错误为空。PC 的 wait60.py 第 149 行匹配结论得到零项，抛出 `ValueError: not enough values to unpack (expected 1, got 0)`，退出码 1，未产生 PC 的 SUBSET ONLY 行。原样前台记录见 records/foreground66.txt，末尾保留栈。远端六块齐全和 PC 异常分别报告。[C07][C08][C20][C22][C23][C26][C35][C36][C37][C38]

本地诊断观察到远端原始行以 LF 结束，PC 转存含 CRLF，原正则对单行 LF 能命中、CRLF 不命中。与 Windows 文本输出转换一致，未直接保存父进程解码前的管道字节。没有修订、重启或绕过批准入口。只用已经保存的 SSH 原件核对，未改判据。Top-1 相同不能改变逐位判定。没有发起容差申请。[C03][C07][C08][C22][C27][C28][C37][N01]

## 3．142 单卡估时和队列

**估计串行约 12.15 小时，约 12 小时 9 分，不含排队。** 移植目录按名称未找到可用的本线留出缓存表头或索引。暂用 CL1168 给的另一条线 4,817 窗，未核同源。三颗开发集各 2,915 窗、2,563,170 动作，按各自正式墙钟乘 4,817 / 2,915。没有取留出标签、数据或动作明细。假定每窗平均工作量及运行负载接近相应历史值，实际可能变化。[C05][C15][C29][C30][C39][C40][C41][N01]

|种子|开发集纯前向秒|开发集墙钟秒|估计留出墙钟小时|字段与依据|
|---|---:|---:|---:|---|
|06|3,669.32|5,023.82|2.31|formal_gpu 的 wall_seconds [C39][C30]|
|07|3,638.32|6,114.78|2.81|formal_step.gpu 的 wall_seconds [C40][C30]|
|08|12,616.35|15,332.42|7.04|正式进度中 formal.step.json 的 gpu.wall_seconds [C41][C30]|

按三次实测墙钟合计 26,471.01 秒折算，纯前向部分折后约 9.15 小时。若全部采用 06 的速率约 6.92 小时，若全部采用 08 的速率约 21.11 小时。两者是情景估计，未提供工期上界。与统筹粗算差距主要来自 08。[C05][C29][C30][C39][C40][C41][N01]

142 队列引用 CL1168 的 11:31 转述，本轮未连接 142。GPU1 前面是 Wayformer WOMD 种子 08，原估 12 月 14 日 22:13 左右结束。GPU0 已借给实验室，MTR nuPlan 08 等归还后续训。统筹当时未列其他排队任务。未核实时点、归还时间或本线开工时间。[C05][N01]

## 验收计划与前提文件

沿用批准的 PLAN_X60 与离线 50 项输出。实际只执行 subset，未给 241 中转参数。批准脚本读取既定缓存、参照、权重、依赖与进程状态。只读核验的观察与预期、路径、摘要和行范围分别见 local66.txt、close66.txt、ssh66.tsv、estimate68.txt。预读五个应不存在的名称及命令见 pre66.sh、pre66_raw.txt。新建本地编辑辅助函数第一次括号错误发生于生成文件前，改正后生成并预记摘要，未触发服务器调用。PC 收尾错误原样上报。[C03][C07][C08][C09][C10][C11][C16][C17][C18][C19][C22][C24][C25][C26][C29][C30][C31][C32][C43]

Codex 自扫本会话 2881–3495 行工具请求，原样见 records/scan66.txt。第 1 节监测命令由 progress66.sh、stage66.sh 和 owner68.sh 发出，记录逐件列时间、范围及哈希。其余主流程含预读共 44 次 SSH，逐次清单在 ssh66.tsv，均为 243。第 2 节依据原始输出及六块提取件。第 3 节的 PC 计时与硬件记录路径及哈希见 estimate68.txt。扫描不展开变量和工具返回，手补如上。命中包含待审源码或扫描表达式。用户取消进一步查询 NDPNet 进度后，未向服务器发送 timing68.sh。扫描后仅核摘要及本机撰写、审查交接。未删除或改名远端文件、未干预其他进程。[C22][C24][C26][C27][C28][C29][C30][C35][C37][C43][N01]

```claims
C01 | sha | T5\cl1166_status_all_hosts_after_net_drop_and_rearm\RULING_CL1166_r2_STATUS_1103_AND_REARM_241_133_243.md | bf367e14c5f1e20908ca400e472ed97cfa7ba80918e8d87674bd7dcff2e4ba45
C02 | sha | T5\cl1166_status_all_hosts_after_net_drop_and_rearm\CLAIMS_RULING_CL1166_r2_STATUS_1103_AND_REARM_241_133_243.txt | a6d5ecfae5bec00cef0c5bc9ff3d3d74927ae69beb67af4ea10dcad8a38c1546
C03 | sha | T5\cl1165_approval_wf_nuplan_subset60_243_and_xarch_ruling\APPROVAL_CL1165_WF_NUPLAN_SUBSET60_243_BY_SHA_AND_XARCH_RULING.md | 3b7d984094ee334ec8a113552349eb8fccfe305ba7b4665ee77f1465043368d2
C04 | sha | T5\cl1165_approval_wf_nuplan_subset60_243_and_xarch_ruling\CLAIMS_APPROVAL_CL1165_WF_NUPLAN_SUBSET60_243_BY_SHA_AND_XARCH_RULING.txt | 12ccdef029cd2742486dea04678ae255beae03408e2ba8079d6b5628c6e7fe9b
C05 | sha | T5\cl1168_ruling_wf_nuplan_243_gate_stays_and_142_estimate_inputs\RULING_CL1168_WF_NUPLAN_243_GATE_STAYS_AND_142_ESTIMATE_INPUTS.md | 2e3cbebdff21e88671e21eefc3bc7f8bb8f7a0b0ee49f5fc48056539b80f3e86
C06 | sha | T5\cl1168_ruling_wf_nuplan_243_gate_stays_and_142_estimate_inputs\CLAIMS_RULING_CL1168_WF_NUPLAN_243_GATE_STAYS_AND_142_ESTIMATE_INPUTS.txt | 12cbe670926e49c65dc014dccd76dff51cc7f252fca36fcb1393e3763121a96f
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\wait60.py | 0282b22ba2c60c184f46d3e81ff506406ca1a6c94b709faf68c44dad796b5997
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\start60.py | 558101e867e65f92e11eeb4e6673cb976d9242a8433a69460e4bcf90eb621053
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\compare60.py | ab312f8b4cce1edc860b9bf7eb3fb4b3c1a48c9e4f2776bc992cb5d25acea55d
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\put41.py | 62b941a5ef58d2009ca2fc8c83a8785ab15a9eb02a7be1ef61efd816a8eb491e
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\decision60.json | 65545b831c306ddb5647d0b94a8d78e2194ca31908f6920d32129b05c10b866d
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\subset41.json | d05d409a2a011e1f6e81ae22d40f0ffb8e6a72645afdc7553167fde5ec751026
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\loaded51.tsv | 47379b29071d709b82b7591b7c58b79dac1b62c2ed62d54978811017498e48bd
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\subset41.txt | a9f69601bc33294289cf4ceacab4ec375241c2074e0663d613cdfd98967f7658
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\local66.py | a574b019727e1175f37b930db805abb04af985075f312a87bae22a6156cd114f
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\local66.txt | a9ca5286af601ddca23b8a62458de0b0824ab9356d43953f0fe3138d4f928c94
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\pre66.sh | 0a60e7381b8ded3677cace04b69a96fe3c343bbb3e86cdbd139eccc866fadb1a
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\pre66_raw.txt | 5b473660cbe99615e1d8eaa44e0cb0e9f1d7621c1c6ac3bf290980dea1a0a052
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\time66.txt | 435c7ded36c834e5d4f576966fd4fefefe44c17877574c713b2b7feb854cf1da
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\reserved60_subset.json | 90f584ed5f726603edd9a96482def5208fc8a8d60bc1606aeb504af8c658b2b4
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\foreground66.txt | 0023dfabcbd38f6c96221ebaf2e820046af34b507da309ef984e7737a659963a
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\blocks66.txt | b91595acc33239ffb40873f8c1f79d91bbef243f9274564994644965727375f0
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\ssh66.tsv | 86200d8b2d1b3cdca2df0897b534596e74823c7ab0246b8c9da2d6088a592a12
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\close66.py | f8c1d2d070c70e475829f65671c680ca5eef9e7d2a27888ecdcb680b1445bca7
C26 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\close66.txt | a24c83d187c0bc229abee6d6c4dc9d42822cf7c00f758fe6abc5c2a202bb1762
C27 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\scan66.py | 09ff697b608e5f538a022291ac3b4441695ca2d8cebfbbe7fc65f3475d5b5757
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\scan66.txt | 0b37ab18dd661f8ab4ba39062ea089cc3fc798acb26111f0bfff7f7bceec9291
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\estimate68.py | bac849ffcb09073db578bc6c989576b620c4783acb19efa16ad17644347a226a
C30 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\estimate68.txt | 6eaecec2bd8eb3e39f8f7cdc8ba23391eef8edec720823070bebc9c06e42a3f2
C31 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\PLAN_X60.md | 6d63f7da8397a3b5bb228db022b26cc365c8ee5b0fae467a6d3f31f2bf5ecbbe
C32 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\records\testX60.txt | 902edea94e009e943367b9080c1e0ce14b593ae1404ad7485104e62bd13cab81
C33 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\refs41.json | 5f6f20f21511a36312864bd66fe227e49e9cced4b1781807867d6f9b1bc14296
C34 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\REPORT_CL1160_W2_ARCH_AND_SUBSET_REVIEW.md | d4099f88a22dbc530892b9408e370f159e5f405e49613512f5267b7e874e3a5f
C35 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7796_10.4.42.243\meta.json | 87f0b42a3c9166574a166eaf6a9d9b0267e63d97cd7bfaeafea320f1a04e67e7
C36 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7796_10.4.42.243\request.txt | abb17dd3371a964474741dc43f7078605b219918e60c87bdc4fa6f7a13e2e39a
C37 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7796_10.4.42.243\stdout.txt | 55bee1a16794fe86ef5a0f3541b3fb74bae906dad7a55469cdf295251c2bb150
C38 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7796_10.4.42.243\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C39 | sha | T5\cl788_wayformer_ledger_stage_b\records\s20261006_formal_first_readback\formal_gpu.json | 454abe58bee86252fa9da18dc5c5849aa22b258539d76b551051d8c9c76d866b
C40 | sha | T5\cl788_wayformer_ledger_stage_b\records\S07_FORMAL_AVAILABLE_BINDINGS_20261205.json | 37728d09cc86370983e06b2e290ffd05a2cf64e1bfae60f525df468472571722
C41 | sha | T5\cl788_wayformer_ledger_stage_b\records\S08_STATUS_20261205_03_RAW.txt | 1a8eb75d2782252776042048f6e5dc4bd01f2d5bfed9a6c5eceb0e10bbb10a1a
C42 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7807_10.4.42.243\stdout.txt | 8b3783fd33ba22518a1a5559e8aaa1297ef454e56937873219b568ebff173772
C43 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 估计口径、证据边界、硬件时钟差异、解析原因推断与未执行事项
```
