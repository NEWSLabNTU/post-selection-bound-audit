# CL770 B 与正对照覆盖交付

Tier 2
Action: read-only
Written 2026-11-30 01:46

A0–A4 的独立终态与原始证据在 `REPORT_CL770_A_RESUME.md`，其中 #3187 证实两臂 A2/A3 通过并退出。B7 使用该次作业生成的台账。台北 23:36:10 的 #3215 回执证实 B7 主流程退出码为 0，九个阶段各有独立进程和通过回执。[C01][C02]

## B 实现与已验证范围

| 项目 | 交付 / 当前证据 |
|---|---|
| B1 | `b_eval/UNLOCK_AND_ACCESS_PLAN.md` 绑定每臂两个版本：F3 和 full scoring。准备授权对象字段、格式及访问日志的写法。真实解锁文件和访问日志条目均未产生。 |
| B2 | `b_eval/sealed_eval.py` 以父目录独占、受限权限、子进程隔离、关闭并校验输出后公布状态和计数。合成证据验证外泄字段拒绝、原 F3 阈值相等失败、封存路径写失败。[C07][C11] |
| B3 | `b_eval/metrics.py` 实现 J、H、Hdel 和 T6 校验。策略删除支持依据冻结设计第 50 行和 CL173 `convert.py` 第 174–223 行。历史两颗官方种子对账摘要保存在 CL173 原报告。按不读取 dev 标签的约束，本轮未用官方保护切片运行三颗种子的逐值复核。[C07][C15][C16] |
| B4 | `b_eval/b7_stages.py` 按臂连接 checkpoint、`cache`、台账、打分与独立 J/H/Hdel 切片，校验键、支持和来源摘要。`release_provenance.py` 对 CL169 store、特征表和新身份切片提供元数据链核验并通过 synthetic 反例。真实产物及其放行仍待另审，见 `b_eval/REAL_RELEASE_BINDINGS.md`。[C02][C10] |
| B5 | `b_eval/d5.py` 用冻结点值、学生化带、随机流及 T3 分支，`b_eval/d5_reports.py` 另实现分层、逐一剔除、安慰剂和四模型支持。合成独立对照、退化和未舍入阈值反例已通过。[C06][C08] |
| B6 | B7 数值子进程关闭后，内部 P6 核对八个正式基线输入及新臂的原始台账。随后 #3216 用 A0 同字节脚本逐项复核 241 原件，两次结果在摘要、大小、位置和权限上一致。本机用同一脚本重算 CL237 历史三地凭证与本机现物清单，前后输出文件逐字节相同。[C02][C03][C04] |
| B7 | #3200 落位，#3215 证实每臂 2,915 个预测分片和 1,688,922 个动作。主夹具 27 个窗口未来掩码不全，边界夹具一整日无共同可评窗。原 F3 在两个隔离子进程中各读 795 个 synthetic 窗口并通过，边界进程触发原版 `ScoringStopped`。两臂分别完成原 CLI 全量打分、同臂对账与封存触发。B7 调用未传入原开发标签 H5、真实场景文件或真实场景清单路径。[C02][C04][C05] |

合成场景与投影 cache 留在 241 的演练根。投影的场景摘要指向生成的权威场景，真实 `h5_group` 和预测分片未改。F3 的同一原实现消费合成场景、掩码和真实预测的带血缘副本。主 F3 夹具的 synthetic 未来轨迹取两个 S0 Top-1 预测的中点，仅用于通过分支的功能演练。真实场景读取与校验路径本次未演练，真实 F3 CLI 的第 259–270 行也未演练。[C05][C08][C17]

## C 正对照

按登记的 X/Y 车辆编号与两臂真实删表取一臂见过、另一臂未见过的录制。X 和 Y 分别排除 2 和 1 个也被另一臂删去的候选车日。合格窗口要求 H5 预测目标等于场景 ego，锚点与 21 帧历史有效，30 帧未来评分掩码有效，场景与 H5 掩码吻合，51 个时间戳完整、递增。按录制和锚点去重。[C09][C19][C21]

| 块 | 合格车日 | 合格录制 | 合格 ego 窗 | 缺 ego 预测目标的候选窗 | 估算每臂动作 | 估算两臂 GPU 分钟 | 估算两臂台账 GB |
|---|---:|---:|---:|---:|---:|---:|---:|
| X | 19 | 57 | 6,270 | 3,230 | 3,632,776 | 153.94 | 53.57 |
| Y | 20 | 69 | 6,670 | 3,330 | 3,864,532 | 163.76 | 56.99 |

台北 2026-11-30 01:45:20 收到 243 #3242 `rc=0`。18 个候选训练根均有通过回执，11 个根复用已保存的合格窗计数并重查每个合格录制的现场见证，7 个根全量读取。独立复核逐根汇总窗口、录制与车日，并重算表中的三项工作量。[C18][C19][C20][C21]

#3196 保留了首次路径约束过窄的失败。训练原场景除 `data/scenarionet` 外也有清单逐件绑定的训练 `runtime` 路径，后续仍按同一批次与内容摘要验证。#3198 到达 29 分钟时限，#3219 到达 90 分钟时限。r4 按 #3219 的逐根合格回执续计。全程只计数，资格判据未调整。台账估算线性套用每臂 2,915 窗、1,688,922 动作、35:47 和 12,452,154,388 B 的登记历史规模。[C12][C13][C18][C19][C21]

覆盖数据支持建立训练专用的 ego 窗清单。后续评分仍需单独绑定训练窗清单和场景来源适配，不得沿用 dev 的清单或身份。当前计数没有生成训练 cache、台账或评分，也未验证训练专用 cache 的原生输入重放。

共享前提及命令扫描采用本次 Codex 工具事件的投影，边界及独立代理的活动在 `SCOPE_CL770_RESUME.md`。主要代码和冻结请求的字节数与摘要列在 `CODE_SHA256.json`。[C14][C22]

```claims
C01 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3187_10.4.42.241/stdout.txt | dc06e2ed4803c756652f6246cac356f23c5053c871110db2b5d1e18a26aabdba
C02 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3215_10.4.42.241/stdout.txt | 7070553de520561786a2410be53a96660d1dcd8ce58012931720f32b2c6f2725
C03 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3216_10.4.42.241/stdout.txt | 0b47a5aae719ad27b5ac5110a9476ed164c6d85f43336a5acaed912b20e5c3b5
C04 | output | cl770_cl417_eval_implementation/cl770_resume_01/verify_b7_closeout.txt | regex PASS B7 stage order | exactly 1
C05 | sha | cl770_cl417_eval_implementation/cl770_resume_01/launch_241_b7_synthetic_once.sh | f1d15f41d537af796d3cdb0dd63d450e22091b4fed7c6e8c35fa5198b5588ddc
C06 | sha | cl770_cl417_eval_implementation/cl770_resume_01/b_eval/records/d5_oracle_first.txt | 963efed41acf7a2f06176c2236ebb9ca7fb629e81d7460aaee470a8081174dd9
C07 | sha | cl770_cl417_eval_implementation/cl770_resume_01/b_eval/records/local_b_contracts.txt | d5d1ca403172db802317097a6a048f804ee4bda4c8b9b4870d7479e95f8c9c7f
C08 | sha | cl770_cl417_eval_implementation/cl770_resume_01/b_eval/ACCEPTANCE_CL770_B7.md | f0d3224a4db08da20ebcf20e52424a7e75904a440fce7a83cf19902ba1ba4f9b
C09 | sha | cl770_cl417_eval_implementation/cl770_resume_01/C_ARM_SCOPE_COUNTS.jsonl | da6f367f016e819f92ca4c3e5f6cfee8760a5b6d8b14861f15e2a533ac9306de
C10 | sha | cl770_cl417_eval_implementation/cl770_resume_01/b_eval/records/release_provenance_synthetic.txt | e4d48555f04ef5be5694d33e2f4fccbc084bc6b74e7cf008df5d81756b967896
C11 | sha | cl770_cl417_eval_implementation/cl770_resume_01/b_eval/records/f3_and_seal_negative.txt | 0c4790ea428d94a808cbf6245246577c485d44273f7f27c8451ec7b58ada437d
C12 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3198_10.4.42.243/stdout.txt | d124d4361fecc4b9b2321d3958afc6d8cd749e51b52a8d879ea4d3724bb4382a
C13 | sha | cl770_cl417_eval_implementation/cl770_resume_01/read_243_training_count_r3.sh | 6a29ffeec6a47215b8f349011561763a0167584acd94f2acfe921a7bc91bdf1a
C14 | sha | cl770_cl417_eval_implementation/cl770_resume_01/scope_shared_CL770_RESUME.txt | abab86a032f9c3b38cad3db5d7da9afc0fd731f55a23f0d8fa9965091d63cfb1
C15 | sha | cl410_rulings_1539_freeze_exposure/EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C16 | sha | cl173_label_converter/code/cl173/convert.py | 42e191d5d361abc8daef513d86e70f150009be4e76df1305f6ef87c58e643233
C17 | sha | cl149_seed2_usability_gate/cl149_gate.py | 3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8
C18 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3219_10.4.42.243/stdout.txt | e298698518a8d910a19a790fde3ba2fa10c739019143b63cd91e7877ff2fa3d5
C19 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3242_10.4.42.243/stdout.txt | 3a93b5c0d7a9ab26a292fced09df77de0b9d08f417d02f673ef74a21b3d6f466
C20 | sha | cl770_cl417_eval_implementation/cl770_resume_01/read_243_training_count_r4.sh | 497be0df5a29cb9c803705342715f4c33819706a600168bd4ec6d979ff5ad006
C21 | sha | cl770_cl417_eval_implementation/cl770_resume_01/verify_cl770_closeout_with_c.txt | b7b615ee5a22c6dcaa4eac90ddbcfba69ea8fe9a58cbd4229f9685e55afe718d
C22 | sha | cl770_cl417_eval_implementation/cl770_resume_01/CODE_SHA256.json | 9df3ff3386afa3fda54fbf221c214fe8752515f9929bb2f8244bc72362391c42
```
