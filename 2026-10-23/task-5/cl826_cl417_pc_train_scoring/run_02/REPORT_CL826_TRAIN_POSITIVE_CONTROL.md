# CL826 正对照训练评分交付

**结论 FAIL。** e(J) 3.446998998 [0.238251839, 6.450688139] mm。e_X(J) 14.372247306 mm，e_Y(J) -7.478249311 mm。共同有效车日 X 19，Y 20。[C04][C03]

级别 2。训练正对照读数使用签字设计 r5 的判据。
Action: run
Written 2026-12-01 11:46

## 1 判定、共同支撑和敏感性

Y 块 J 点值为 −7.478249311 mm，低于签字判据要求的严格正值。按 r2 在判定处停下。[C04][C01][C03]

| 指标 | e_X | e_Y | e | δ |
| --- | --- | --- | --- | --- |
| J [mm] | 14.372247306 [8.424364577, 19.596167673] | -7.478249311 [-10.809475374, -4.622555135] | 3.446998998 [0.238251839, 6.450688139] | 10.925248308 [7.709636673, 13.951593966] |
| H [mm] | 8.267242151 [5.092904641, 11.509907789] | -6.357397092 [-9.186961587, -3.001446508] | 0.954922530 [-1.206549307, 3.232036678] | 7.312319621 [5.122407123, 9.404262504] |
| Hdel [mm] | 2.945685357 [0.935296435, 5.599043108] | -1.321289533 [-3.425310140, 0.701973498] | 0.812197912 [-0.610398111, 2.388703754] | 2.133487445 [0.739799555, 3.747327698] |

各格为原始点值和带。H 与 Hdel 用于描述。三个指标的 c、c − δ 按签字 r5 记为 NA。[C04][C03]

| 指标 | 块 | 共同有效车日 | 录制 | 窗口 |
| --- | --- | ---: | ---: | ---: |
| J | X | 19 | 57 | 6270 |
| J | Y | 20 | 69 | 6670 |
| H | X | 19 | 57 | 6270 |
| H | Y | 20 | 69 | 6670 |
| Hdel | X | 19 | 57 | 6270 |
| Hdel | Y | 20 | 69 | 6670 |

w_train = 3.106218150 mm，Δ = 3.185225006 mm。逐个去掉车号和日期的点值在 [敏感性表](CL826_OMIT_ONE_POINTS.csv)，逐项来自原 D5 输出。[C30][C04]

## 2 验收与实际运行

- P6 原 D5 四例和故障版两例均对上。车日扰动按块内 UTF-8 排序位次计算，样本标准差为 1 mm。正例通过，混合例在有可用正带时因 Y 块点值失败，故障移除 Y 取负后两例翻转。[C17][C18][C19][C20][C38]
- P1 M_X 左、M_Y 右，已核两臂检查点、原台账头、索引、cache 与动作清单。每臂处理 12,940 窗、12,190,177 动作。调换台账头的反例被拒绝。[C06][C37][C12]
- P2 243 在原 H5Truth 打开的同一路由句柄上验证摘要并对 12,940 窗做 129,400 项 T1 逐位核对。全量通过后从同一原句柄读取两项训练目标字段。两类替身反例在读取标签前被拒绝。[C08][C36][C14][C28][C39][C34]
- 训练目标从 243 到 241 的认证传输为 16,113,080 字节。241 的逐窗组号、整体和逐窗摘要核对通过后，以原 CL131 的训练 DictTruth 适配这批窗口。两臂预测分片保留在 241 原位置。[C09][C15][C25][C12]
- P3–P5 每批 128 窗、8 个 CPU 进程调用原 CL131 全量评分函数。替身原始与分批的 CSV 字节和 SUMMARY 数值相同。实际同臂抽取覆盖两个 12,940 窗台账，原 D5 生成三个指标的日表、带和 r5 判定。[C07][C24][C12][C04]
- 241 原评分进程 PID 3805401，启动回执 #4945，终态回执 #4982，退出码为 0。本机台北终态采样 2026-12-01T11:44:55+08:00。[C13][C26][C27][C35]

## 3 原件、运行前绑定与范围

- 原件导出核对 241 的 18 件和 243 的 8 件。两臂动作原件在 241，逐窗表、日表、SUMMARY 和正式原始输出已随交付。本机 [原件索引](terminal_products/originals_receipt.json) 与 [评分摘要](terminal_products/241/score/OUTPUTS.json) 绑定完整地址、字节数及 SHA-256。[C16][C05][C29]
- 241 动作原件 /home/thsxw/cl417_exposure/cl826_pc_train_scoring_20261201_02_r2/score/M_X/actions.csv，3,407,665,515 字节。[C16]
- 241 动作原件 /home/thsxw/cl417_exposure/cl826_pc_train_scoring_20261201_02_r2/score/M_Y/actions.csv，3,407,668,607 字节。[C16]
- 运行前登记 [P6 验收计划](ACCEPTANCE_CL826_P6_SUPPLEMENT_01.md)、 [P1–P5 验收计划 r2](ACCEPTANCE_CL826_SCORING_R2.md) 及各自脚本摘要。[C19][C20][C21][C22][C23]
- 首轮本地编排的远端预检误读了 cache 锚点键名。保留 #4934 的原 traceback。新版比较原 cache 的 anchor_us 与登记的 actual_anchor_timestamp_us，并用新根完成身份核对和替身。[C31][C32][C33][C06]
- 243 写入任务私有的源与控制目录，241 写入本轮两份预检与正式评分目录。PC 写入 run_02 和原 SSH 包装器证据。训练目标的原样交接文件留在两台服务器的任务私有目录。P2 源记录绑定实际打开的训练路由与 18 个源分片。[C08][C14][C10][C11][C15]
- 范围扫描覆盖 65 条命令、29 项文件变更和 34 份原 SSH 回执，记录五次限于任务目录的远端写入请求和一次交接传输。删除命令匹配为零。快照之后的本地步骤为范围扫描、报告、门禁与清单。[C10][C11][C15]

| 分类 | 原件 | 支撑陈述 |
| --- | --- | --- |
| 前提 | r2、补充 01、签字 r5。[C01][C02][C03] | 第 1 节判据和第 2 节 P1–P6。 |
| 前提 | CL799 台账身份、241 P1 与首次启动证据。[C37][C06][C13][C26] | 第 2 节两臂顺序、覆盖与进程身份。 |
| 前提 | 同句柄 T1、源终态、目标交接与实际评分日志。[C08][C28][C09][C15][C12] | 第 2 节来源、配对和覆盖。 |
| 前提 | 第一次正式读数、产物摘要及出数与退出回执。[C04][C05][C27][C35] | 第 1 节所有数值和判定。 |
| 背景 | 首轮执行方预检失败和字段映射更正。[C31][C32] | 第 3 节的执行偏差。 |
| 工具 | Codex 扫描、底单、评分执行脚本和源脚本。[C10][C11][C24][C25] | 第 3 节范围和原始回执。 |

[正式读数](terminal_products/241/score/READOUT.json) · [正式原始 stdout](terminal_products/241/score_control/stdout.txt) · [P6 原始结果](records/p6/p6_results.json) · [SHA-256 清单](SHA256SUMS.txt)

```claims
C01 | sha | cl826_cl417_pc_train_scoring/DISPATCH_CL826_PC_TRAIN_SCORING_r2.md | ba10e59f72015ecb765a5c70b81ee67c94578e091c6daecba211971bd4f07469
C02 | sha | cl826_cl417_pc_train_scoring/SUPPLEMENT_01_CL826_P6_INPUT.md | 5af52e838845d10bc12ba75a2c16420533db274f4405a7c17c3e53599ee9c5c9
C03 | sha | cl799_cl417_positive_control/DESIGN_CL417_POSITIVE_CONTROL_20261130_r5.md | a542788e6e994b122f444d73733a0eb6dec548920655c75b3e3fb086ef3413d7
C04 | sha | cl826_cl417_pc_train_scoring/run_02/terminal_products/241/score/READOUT.json | c6de4fbc8c73c6690286fbbc13a36b0b92374ad57399e62cf8c52239b1b3b545
C05 | sha | cl826_cl417_pc_train_scoring/run_02/terminal_products/241/score/OUTPUTS.json | 9420f0dab6493ad1d4a63766ee7f7022ce2c0c878689805c00d6e723a016dda8
C06 | sha | cl826_cl417_pc_train_scoring/run_02/terminal_products/241/records/p1.stdout.txt | 227775aa4ebfd949351c87cd6eb1714074df73bddf724b8948ec66c61ee45afe
C07 | sha | cl826_cl417_pc_train_scoring/run_02/terminal_products/241/records/score_synthetic.stdout.txt | 2dc4ff601c4a95cc0fdf812a9a6ede838eb242eb1dc3ff836a0fe1d3fff14c12
C08 | sha | cl826_cl417_pc_train_scoring/run_02/terminal_products/243/capture/history.pass.json | 9dd3ff5ab164b290b894b9f15e26fd5fc118f155dd8d8a6f588598759cf5939f
C09 | sha | cl826_cl417_pc_train_scoring/run_02/terminal_products/243/capture/targets.pass.json | 586e023eb25fb6b1b375453ec8bf216ecd1a898b20bbf5659ae90ee9194c3fb0
C10 | sha | cl826_cl417_pc_train_scoring/run_02/records/scope_scan.stdout.txt | a0970a4857be14de2c3bf382f5a4c31c43b3dcf82dfa9320c2fe673c851a9d13
C11 | sha | cl826_cl417_pc_train_scoring/run_02/records/scope_operations.json | 365de1f3dc12816ca3864a53da0a4549db5f74bb0a86cb7f46d3643e775d1180
C12 | sha | cl826_cl417_pc_train_scoring/run_02/terminal_products/241/score_control/stdout.txt | 40ef6f8305afc837f9b9f74320ff3d195a6c45f706e10abf07927eb9908c4ccf
C13 | sha | cl826_cl417_pc_train_scoring/run_02/records/score_launch_identity.json | bdd829d21de24d46b3e12b77f3a94c6485c644448f73e106acf773eb70535a1c
C14 | sha | cl826_cl417_pc_train_scoring/run_02/terminal_products/243/capture_control/stdout.txt | 986ae7c363d923cb714e3651e630a5b65c71ced09ee9ad7d6621caeae88ab279
C15 | sha | cl826_cl417_pc_train_scoring/run_02/records/transfer_cl826_targets.meta.json | ff12fbfd79f924f3ca7bdde51651f5df6d4d029835031d7892193f0c091be636
C16 | sha | cl826_cl417_pc_train_scoring/run_02/terminal_products/originals_receipt.json | 3dbbbc7f21950930fcf49b78116c43ca4103d09074ab0b36bc920f82d53f1eb2
C17 | sha | cl826_cl417_pc_train_scoring/run_02/records/p6/p6_results.json | 17899b757736633bae5cfd881ea8fea8a6eaac89ca775e82f7321fde23e15560
C18 | sha | cl826_cl417_pc_train_scoring/run_02/records/p6/d5_fault_no_y_negation.diff | 42485f690bffb61b0451251e2d147c427500d55801eab6c6f5d2a02742e843f4
C19 | sha | cl826_cl417_pc_train_scoring/run_02/ACCEPTANCE_CL826_P6_SUPPLEMENT_01.md | 11b78f9e77a02741c5349d77f7c7055ad941c0f3ee0eb011c936352af567b3fc
C20 | sha | cl826_cl417_pc_train_scoring/run_02/records/p6_pre_run_pins.json | 67eca72ca06649a59c802d844fea3278b9d50fdd82a464d9de1f40e0c2a4e2b9
C21 | sha | cl826_cl417_pc_train_scoring/run_02/ACCEPTANCE_CL826_SCORING_R2.md | 46c1137324b4c51b552aa94fcc11f5fc2410f46ec3cac2a4cd584595751c8eda
C22 | sha | cl826_cl417_pc_train_scoring/run_02/records/score_pre_run_pins_r2.json | ffb56f368d23b26422add33bb47821cdc1daf0fd16145cde44dea693dba14cbd
C23 | sha | cl826_cl417_pc_train_scoring/run_02/records/score_launch_pins.json | c1a2babfcf957389fb22547c4f85442cfd5e55af37ff0f13a372607734a8a1e2
C24 | exec | cl826_cl417_pc_train_scoring/run_02/cl826_score_train_r2.py | f49c0f9882a88958cc208716b02de469215782c972e87fe4a4183f5da7b1ace5
C25 | exec | cl826_cl417_pc_train_scoring/run_02/cl826_capture_targets_r2.py | 1f96093eb077104213ef4239fa96103febc2ba12ab35d6224abd8d724e3de5d4
C26 | sha | cl131_post_seed2_tools/phase_b/ssh_log/4945_10.4.42.241/stdout.txt | 7f031e76e88761743461f12ec3fa54fab863b8ab4674bd840d8869dab0e8c2df
C27 | sha | cl131_post_seed2_tools/phase_b/ssh_log/4982_10.4.42.241/stdout.txt | 47a601556509a47911c31aba776969b3e2abaab5aca3915b11c2632576e09627
C28 | sha | cl131_post_seed2_tools/phase_b/ssh_log/4944_10.4.42.243/stdout.txt | ff2b4817e4c83b738243ab64846558e5c6117df3ea16dc2e1524b212772066f9
C29 | sha | cl131_post_seed2_tools/phase_b/ssh_log/4983_10.4.42.241/meta.json | 1f47c22631b234c48e251ee7d902f876158f159a20abed9670ad3514fc3f16b8
C30 | sha | cl826_cl417_pc_train_scoring/run_02/CL826_OMIT_ONE_POINTS.csv | 8fa142d0d77f6401564d951e45701cab8c0d3f10633814ed8e6cec4ff013af23
C31 | sha | cl131_post_seed2_tools/phase_b/ssh_log/4934_10.4.42.241/stdout.txt | 77cba5093904a95176dce93003538cfc232b78dceed4990117fad0490fc29476
C32 | sha | cl826_cl417_pc_train_scoring/run_02/records/cl826_score_train_anchor_fix.diff | e31311e9517233cbdfe69de48e3420ba4d73131f66128a9cd96e482e81d13b49
C33 | sha | cl826_cl417_pc_train_scoring/run_02/records/cl826_capture_targets_anchor_fix.diff | 36a310ab9147ad9188030ad312ea98824ec0d572e9245c9f4db40c5e1b722c85
C34 | sha | cl826_cl417_pc_train_scoring/run_02/terminal_products/243/capture_control/exit_code | 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa
C35 | sha | cl826_cl417_pc_train_scoring/run_02/terminal_products/241/score_control/exit_code | 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa
C36 | sha | cl826_cl417_pc_train_scoring/run_02/terminal_products/243/capture/label_read_started.json | 2dc9b573b41b56978aa127d9ceda2e1dc2efeda00ee4a19a0e51450901f21525
C37 | sha | cl799_cl417_positive_control/cl799_build_01/resume_supp01/terminal_products/ledger/ledgers.pass.json | dd42044667ae3b9d86a7b5c8e99844aff201dc5e4b619726f9c01edc87542668
C38 | exec | cl770_cl417_eval_implementation/cl770_resume_01/b_eval/d5.py | acaa60645b0fdd740daf49e351d5a66aacf7c1a4cc370f110eecc2d569e78268
C39 | sha | cl826_cl417_pc_train_scoring/run_02/terminal_products/243/records/p2_synthetic.stdout.txt | 1dc87fdfbf15b6c84743c6336456286e7d1739ed228b5f9d96011e1886d733c6
N01 | nocode | this delivery's arithmetic values, observed process states and scoped transport disposition use the attached readouts
```
