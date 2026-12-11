# CL807 r4 补充 02 检索越界停步记录

Tier 2 - 错把演练窗的回执当作全量放行会启动数百万行前向。保留已安装的候选、同一 CPU 作业及原始记录，待裁定后按全量回执接续。
Action: none
2026-11-30，台北时间。适用 r4、补充 01、补充 02 与核对纪律 v4。[C01][C02][C03][C04]

## 0 第 0 步

补充 02 的本机摘要与收到的摘要一致。对应 CLAIMS 记录同一摘要，末行为 `RESULT: PASS`。另有更早的不同摘要回执，未用作本次授权。原部署拒绝及误报位置与补充 02 所引停步记录一致。[C03][C05][C06]

## 1 已核验的部署与 CPU 进度

1. 新目录 `/tmp3/thsxw_wf/cl807/r4_20261130_a01` 建立后，用 SFTP 原样传送 781,262 B 归档。原 SSH 包装器第 226 号调用先比较归档摘要，再解包。32 个成员的路径、字节数和摘要与本机逐项一致，解包后可用 3,304,603,471,872 B，高于 1 TB 停止线。候选入口、五窗清单和包清单绑定补充 02 的归档。[C07][C08][C09][C10][C11][C12][C13][C14][C15][C16]
2. 第 227 号调用启动同一候选入口的 `cpu` 阶段。后台 shell PID 为 1580063，Python PID 为 1580064。入口设置 CPU 专用环境，写入和缓存落在任务新目录。训练护栏基线为 60 批的中位数 0.399482 秒/批。21:37 的只读快照中第三颗训练在 GPU 1，CL788 证书作业因自身步时护栏停在 818 个已提交窗口。这个 CL788 快照早于本次停步。[C17][C18][C19][C20]
3. 第 234 号调用读回 20261006 的五窗演练范围九份 CPU 门回执。五窗共核对 50 组窗、方法与幅度，耗时 290.91 秒。P 核对 29,636 行，零幅两版逐位核对 22,358 行及 184 批，T 与 K 各核对 148,704 行，K 共 1,224 批，U 核对 1,898,164 项向量分配，伪真值核对 7,540 个动作。32/992 前缀、构造打分和选择函数子项收到回执，逐窗 S/R 计数 50 组对账一致。第七闸其余分析子项仍待后续派发。[C21][C22][C23][C24]
4. 21:49:23 的最后一次远端读数为第 238 号调用。全量 2,915 窗的 CPU 门当时已完成遍历 21 窗、210 组，后台 shell 存在，退出回执尚未生成，`/tmp3` 可用 3,304,598,552,576 B。已启动的 CPU 进程保留原处，本次停步没有向它发信号或重启。全量 CPU 回执、R/V、六份正幅 GPU 演练、演练预测清单、B10、全账本名次、实测 GPU 代价和正式启动材料均待交付。[C25][C26][C27][C28]

## 2 停步原因及完整范围

21:50:26 的一个本机工具调用并行提交了下面两个越界查询。核对纪律 v4 第 D 条要求越界时立即停下。以下结果只用于记录范围。原始命令和输出保存在同一份会话证据。[C04][C29]

```powershell
rg -n 'agents_positional_embedding|agents_in|def _forward' '.\cl788_wayformer_ledger_stage_b\code' -g '*.py' -m 5
rg --files -g '*AMEND*04*.md' '.\cl805_wayformer_amendment_04'
```

| 查询范围 | 输出中出现的内容 |
| --- | --- |
| CL788 的 `code` 目录，递归匹配 Python 源码 | r4 点名的 `diagnostic_i2_r5.py` 两行，另有未点名的 `test_rehearsal_r5.py` 四行。后者涉及位置参数、模型方法及智能体张量表达式。 |
| CL805 的目录，递归列符合过滤模式的 Markdown 文件名 | 共 21 个文件名，包含点名的修订 04 r5 和另外 20 个草案、设计、派发与签署文件名。这条命令只返回了文件名。 |

触发停步的是检索范围。五窗回执仍保留各自的证据和范围。补充 02 的原候选只接受本次演练清单，正式正幅启动入口与放行绑定仍待交付。请裁定是否在点名文件内从同一 CPU 作业的只读退出回执接续 r4。[C29][C23][C16][C27][C01]

## 3 本轮自修

第 229 号排期查询的读取辅助函数要求末尾换行，遇到训练守护状态 JSON 后报错。第 231 号只读诊断确认文件是可解析 JSON 且末尾无换行。读取脚本另存 r2，守护状态改为按完整 JSON 读取。第 232 号只读结果、首份报错和脚本差异均已保存。CPU 门候选与已登记判据仍按原摘要使用。[C30][C19][C20][C31][C16]

初稿的四条 output 引用缺少 regex 前缀，r2 用错了替换组的表示法。两个初稿和 REFUSE 回执均保留，本稿只修正这四条引用的格式。原始证据、比较条件和执行结果均沿用。

## 4 前提、会话范围与扫描

| 角色 | 支撑的事项与证据 |
| --- | --- |
| 前提 | 第 0 步由补充 02 与输入 CLAIMS 支撑。第 1.1 项由 SFTP 回执、包与成员核对支撑。[C03][C05][C08][C10][C12] |
| 前提 | 第 1.2 至 1.4 项由第 227、232、234、238 号调用支撑。CPU 回执的读取器按演练窗、种子及绑定值核对，输出含九份回执的摘要和计数。[C17][C20][C32][C23][C25][C27] |
| 前提 | 第 2 节范围由会话第 8064 行请求及第 8068 行输出支撑。[C29][C28] |
| 背景 | 旧部署拒绝、r4 的验收计划及其首次回执。[C06][C21][C22] |
| 工具 | 本机包读回核对器和会话扫描器。[C33][C34] |

扫描覆盖本会话补充 02 用户消息第 7727 行至停步通知第 8090 行之前的 42 次父层工具调用。进程信号和删除移动词法命中均为 0，另有 16 处重定向、12 处写入编辑、16 处远端工具提及及 10 处检索命中。父层词法扫描不展开脚本调用。远端行为由第 225–238 号包装器记录及 SFTP 回执补足，包括新目录和上传、原样安装、一次 CPU 门启动及其只读查询。K 门使用任务目录内的临时往返标记。报告和提交检查在扫描终点之后于本机生成。[C28][C34][C07][C08][C10][C17][C27][C16]

```claims
C01 | sha | cl807_wayformer_noise_production/DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md | 143778a5fafe028377aaa36e15b9494dffb70c3f5a6f35d28684c12e6513c2c0
C02 | sha | cl807_wayformer_noise_production/SUPPLEMENT_01_CL807_r4_DATA_VOLUME.md | 3deaf073ccec6ff6985a6e5f265815269c1157849b69982dfe7f7706ecbae3a3
C03 | sha | cl807_wayformer_noise_production/SUPPLEMENT_02_CL807_r4_SFTP_DEPLOY.md | 551102cb06acb66e56441b4c4be293368430b4001540e340e1b0131aa3555e76
C04 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C05 | sha | cl807_wayformer_noise_production/CLAIMS_SUPPLEMENT_02_CL807_r4_SFTP_DEPLOY.txt | af2fb1ef39a91483cacd97f46793c8b4996d8ae359b892807cce63d6f713c5ab
C06 | sha | cl807_wayformer_noise_production/REPORT_CL807_DEPLOY_REFUSAL_STOP_20261130.md | 9021720b89ed35d21101288f473216def1416b29282c1e8e368d55b922239bfa
C07 | sha | cl807_wayformer_noise_production/records/CL807_SFTP_PREPARE_142_RAW.txt | 7370e1f70910d5f6f04e80f3b963d507535c40dd566b64385b49213b2d33d7b7
C08 | sha | cl807_wayformer_noise_production/records/CL807_SFTP_UPLOAD_RAW.txt | 8b3317c5b299cd0344816ec9962fe0e9ca76ac11684b4c1fa6155fc152e66457
C09 | sha | cl807_wayformer_noise_production/records/package_r4_a01/cl807.tar.gz | f964659bc4cb2ce91fcec16e1060edd7de181557df0255a484b7aa5dde02d7a9
C10 | sha | cl807_wayformer_noise_production/records/CL807_SFTP_INSTALL_142_RAW.txt | a94eb8c9d7fa7b6cb722d4814f87455944b43af546cbcbd05ac07cc0ce151c1a
C11 | output | cl807_wayformer_noise_production/records/CL807_SFTP_INSTALL_142_RAW.txt | regex ^CL807_INSTALL .*3304603471872.*"files": 32 | exactly 1
C12 | sha | cl807_wayformer_noise_production/records/CL807_SFTP_READBACK_RAW.txt | 8bc2d2d8d00ebef48be9be736e8f57b6360ba5c0ad4d7d43e7a4c28740a28548
C13 | output | cl807_wayformer_noise_production/records/CL807_SFTP_READBACK_RAW.txt | regex ^CL807_SFTP_INSTALL_VERIFIED members=32 archive_bytes=781262$ | exactly 1
C14 | sha | cl807_wayformer_noise_production/records/package_r4_a01/BUNDLE_SHA256.txt | 76833ba60dfcea089346f73f8bd60f182b504f085f0f330d5e54d072f3b33f88
C15 | sha | cl807_wayformer_noise_production/records/package_r4_a01/WAVE.json | 7f386439d2a860f411686b9c66eca46e391aab066d387a40ed069bb4e146edb1
C16 | sha | cl807_wayformer_noise_production/code/run_cl807.py | 1d3daf719b049ca00a2ce4dfeab642dca78d9d352cfec52b8e2d24a4a360c057
C17 | sha | cl471_wayformer_training/remote/ssh142_log/0227_10.2.15.142/stdout.txt | 7fa8d83202a9daee92efab90f0821fc2008a01681f9b603121fc4561e67e09b6
C18 | sha | cl807_wayformer_noise_production/records/start_cl807_cpu_142.sh | d6bb0c7aeb0e6b7cbbc06351a468d48e188535384b4b17514f8a0e9669def40b
C19 | sha | cl807_wayformer_noise_production/records/CL807_STATUS_DIAGNOSIS_142_RAW.txt | ef88c998e10b3f78ba5a14815319cb32e95115c9cb7d3ece17c85db5e8122d79
C20 | sha | cl807_wayformer_noise_production/records/CL807_SCHEDULE_R2_142_RAW.txt | 8351032e2024e36694b2398600fb19fc40cd55b74f4793facc1feab22d78bff4
C21 | sha | cl807_wayformer_noise_production/ACCEPTANCE_PLAN_CL807_R4_20261130.md | dfa75e94702b5fd2dd1f7e218807bb13488633b0d07e30aa6bd4fcb9abe4f09d
C22 | sha | cl807_wayformer_noise_production/CLAIMS_ACCEPTANCE_PLAN_CL807_R4_20261130.txt | 07b323d718fe1e2c41d6b948a0d8da2c97b6123731236dca6923c2c33c424519
C23 | sha | cl807_wayformer_noise_production/records/CL807_CPU_RECEIPTS_142_RAW.txt | 16f679d093fbbf765fe91a9e9ab32b561c0716fe86a9a2cf14ba3116bf344388
C24 | output | cl807_wayformer_noise_production/records/CL807_CPU_RECEIPTS_142_RAW.txt | regex ^CL807_CPU_REHEARSAL_GATE  | exactly 9
C25 | sha | cl807_wayformer_noise_production/records/CL807_CPU_READBACK_07_RAW.txt | 2c094aad51cb6a4ccce445fca06a4e2c3dd99a1ff31e9eb35d91a2a5e98b1c1e
C26 | output | cl807_wayformer_noise_production/records/CL807_CPU_READBACK_07_RAW.txt | regex ^CL807_CPU_WINDOW .*"groups": 210, "position": 21 | exactly 1
C27 | sha | cl471_wayformer_training/remote/ssh142_log/0238_10.2.15.142/meta.json | 83d8371a4a01e17dd5ac1b12934bcae51d222e4b8f5cd7ce0f4516bd862ba7af
C28 | sha | cl807_wayformer_noise_production/records/CL807_S2_CODEX_SCAN_RAW.txt | ec73a578b00a208a0e81a39a1a4b401588aa68329e81e11ff898dac13345b6d6
C29 | sha | cl807_wayformer_noise_production/records/CL807_S2_SCOPE_CALL_RAW.json | 146a6501c687be24bdd005a630f11ae5d0445fe36157e121710c673ee2f68805
C30 | sha | cl807_wayformer_noise_production/records/CL807_SCHEDULE_142_RAW.txt | e35e31904e6f3201ae23ec4ffe7f65905773b9d31c5bb7c0b949c7fdddbc3af0
C31 | sha | cl807_wayformer_noise_production/records/CL807_SCHEDULE_R1_TO_R2.diff | e2b638751094b6d2a964162b8eff6a72c98f449155d5a325219f19d12061ec51
C32 | sha | cl807_wayformer_noise_production/records/read_cpu_gate_receipts_cl807_142.sh | 7fb969579a583c4612840bae4c38135f421c5bf05b75c79391b95313ceb1fc67
C33 | sha | cl807_wayformer_noise_production/records/check_sftp_install_cl807.py | cd9ff87afdc8cd433fa9c371107768fa47f21ec901ada814286da1fb5a63dc1f
C34 | sha | cl807_wayformer_noise_production/records/scan_cl807_s2.py | 6af7a7d59cba54bb14c68db4f1076df575de76dd39b9044796f4dddca9241d3b
```
