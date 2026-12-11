# 把关记录 CL977：W0–W2 交付与补充 01，以及 W5 余量的推导

Tier 2 - 写错的代价是放行单填错绑定摘要，或 W5 门槛偏低使真实运行在显存不足时以 FAILED 结束（按 00:49 裁定重启并计数）；恢复途径：按本表所列原件重核，签署前改正。本件不放行任何运行或真值读取。
Action: none
写于 2026-12-06 10:02，会话「留出线7b」。对象：报告 [C01] 与补充 01 的修订报告 [C02]，两份回执均为 PASS [C03][C04]；派发 [C05] 与补充 01 [C06]。数值由 Claude Science 在云端从原始采样重算，结果存为 [C07]。[N01]

## 1 核对表

| 项 | 来源 | 结果 |
|---|---|---|
| 报告摘要与回执 | 本机重算 [C01][C02]；回执末行 [C03][C04] | 相符，PASS |
| W0 部署 | 48 项全 OK，可执行文件 38 个，清单摘要 8bc12a07… [C08] | 属实，与冻结记录相同 [C09] |
| P1 应失败 | 改过一字节的 `cl449/codefiles.py` 副本被拒 [C10] | 属实；首选的空文件改选，属工程处理 |
| W1 回执 | SUCCESS、退出码 0、H5 字段为空、`receipt_utc` 为 20:35:03Z [C11] | 属实；worker 启动基准 1796492103 加 10,800 秒正好是 20:35:03 UTC [C12]，即首槽 |
| W1 绑定摘要 | 回执里的绑定摘要等于替身绑定 [C13] | 属实 |
| P3 数值不变 | 70 个数组相同，元数据只差绑定摘要；对照的 R1 交接物摘要 1a0ce68f… [C14] | 属实；这个摘要与 CL449 v5r2 演练 20261006 的 R1 交接物相同 [C15]，三次替身运行同字节 |
| P4 显存 | 采样 7,166 笔、无记录 734 笔，都在首次有记录之前；间隔最大 1.575184 秒、中位数 1.507017 秒；峰值 768 MiB，首次在 17:54:01.631 UTC；末段 6,399 笔全为 768 MiB [C07] | 本线重算与报告一致；采样脚本按进程号只取 worker [C16] |
| P5 三份绑定 | 摘要重算一致 [C17][C18][C19]；三份都是 real 模式、无夹具、规范根、放行路径、时刻 10800/1800/28800、GPU 0（RTX 5090）[C17] | 属实 |
| P6 预检 | 登记摘要 9bc95cf8…；H5 只取 `os.stat`（23,043,800,111 字节）；缓存头的 H5 摘要字段等于固定值 [C20][C21] | 属实；预检脚本对 H5 只调 `os.stat` [C21] |
| 验收计划先于运行 | 计划摘要记在运行前的文件里 [C22] | 按文件内容相符 |
| P4b | 补充送达时采样已结束，未执行 [C02] | 照补充第 1 节第 3 项处理，接受 |
| 已填放行单 | 执行方的第 2 版三个绑定摘要与绑定文件一致 [C23] | 属实 |

## 2 与执行方判断不同的一处：余量可以从 W1 得出

执行方写“整卡已用量包含其他类别的占用，无法还原逐进程序列”，因此认为余量的第一项缺测 [C02]。逐进程序列确实没有。但 W5 要比的是 GPU 0 的剩余显存，即总量减整卡已用量；所以要的是“整卡已用量减去 worker”这一个总量的涨幅，不需要逐进程。采样每笔都记了整卡已用量 [C16]。[N02]

- 其他占用（整卡已用量减 worker）在 W1 期间最小 5,349 MiB、最大 12,030 MiB [C24]。[N02]
- 任意 3 小时窗口内的最大涨幅 6,681 MiB，发生在 18:48 至 19:13 UTC 之间 [C25]；只看从启动到 worker 峰值的约 19 分钟窗口，最大涨幅也有 6,327 MiB [C26]。同卡另一用户的进程在 W1 期间换过一次（01:35 与 04:36 的进程号不同）[C27][C28]，大涨幅来自这种进程更替。[N02]
- 按 WALK 增补 01 的方法 [C29]：余量取 6,681 MiB 与峰值的十分之一两者中较大的，为 6,681 MiB；门槛 = 768 + 6,681 = 7,449 MiB 剩余显存 [C30]。[N02]
- W1 期间 GPU 0 的剩余显存最低为 19,809 MiB（总量 32,607 MiB 减整卡已用量最大值 12,798 MiB）[C16]，门槛在这样的负载下满足。[N02]
- 局限：只有一次 3 小时的观察；同卡用户的负载更大时门槛可能挡住启动，挡住只是等，不花读取。启动后同卡涨幅超过余量的风险照裁定记录，结果是一次 FAILED、重启并计数 [C31]。[N02]

## 3 结论

接受交付。三个绑定摘要可用于签署。W5 门槛按第 2 节为 7,449 MiB，交统筹核定。我另出已填放行单（新文件名），把这个门槛写进条件 3。[N01]

SUPERSEDED-OK REPORT_CL977.md 第 2 版是补充 01 的修订报告，两份都是本次把关对象，第 1 版的 W0–W2 内容未被改动
```claims
C01 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\REPORT_CL977.md | ede9ffd12c0242c4bb976754a175220d979c02cc0755fef5dd004c91dbaf5573
C02 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\REPORT_CL977_2.md | b9a23e27d9cc50d4798f3cc89ccfa9d09c5fc21be1c764d7368a45da56d3e70f
C03 | output | T5\cl977_heldout7b_blindfit_w0_w2\exec\CLAIMS_REPORT_CL977.txt | regex ^RESULT: PASS$ | exactly 1
C04 | output | T5\cl977_heldout7b_blindfit_w0_w2\exec\CLAIMS_REPORT_CL977_2.txt | regex ^RESULT: PASS$ | exactly 1
C05 | sha | T5\cl977_heldout7b_blindfit_w0_w2\DISPATCH_CL977_BLINDFIT_W0_W2.md | 6e6f8f1584fc4caa7e880a58abf0f1e8d7b1ed31b6e71cb7bfc1cb620a54c85f
C06 | sha | T5\cl977_heldout7b_blindfit_w0_w2\SUPPLEMENT_01_CL977_W1_SAMECARD.md | 58f25d984dff941259755776a4c11b9059d648deb3e327a22d5ebe424830b838
C07 | sha | T5\cl977_heldout7b_blindfit_w0_w2\W5_MARGIN_FROM_W1.txt | 4c0f4f2e86d690f3a48987a0c4a8e8596454188d449553ce737244faf4689b5e
C08 | line | T5\cl977_heldout7b_blindfit_w0_w2\exec\w0_w1_launch.txt | 80 | contains "P1_PASS files=48 executable_files=38 manifest=8bc12a071cfb9083279758c8e36c1e683a6b35cdc5700e327380e37dc65ec1b2"
C09 | line | T5\cl468_cl449_v5_freeze\GATE_CL449_V5_CODE_FREEZE.md | 6 | contains "8bc12a071cfb9083279758c8e36c1e683a6b35cdc5700e327380e37dc65ec1b2"
C10 | line | T5\cl977_heldout7b_blindfit_w0_w2\exec\w0_w1_launch.txt | 81 | contains "P1_FAIL_CASE=REFUSED cl449/codefiles.py"
C11 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\w1_receipt.json | 8aa332e5005340d7680c9fc55685c5193ccab745d3e8b12b72aabb619cacbbee
C12 | output | T5\cl977_heldout7b_blindfit_w0_w2\exec\w1_collection_output.txt | regex "t0": 1796492103, "delay": 10800, "period": 1800 | exactly 1
C13 | line | T5\cl977_heldout7b_blindfit_w0_w2\exec\w0_w1_launch.txt | 92 | contains "binding afc23e149941898b712137de82c01c718c32afab44245062838cf7e96680d389"
C14 | output | T5\cl977_heldout7b_blindfit_w0_w2\exec\w1_collection_output.txt | regex .array_count.: 70, .identity_diff.: \[.binding_sha256.\], .r1_handoff_sha256.: .1a0ce68f8111168d6f81e186dca30cedec85f96781e47a19b99f015330f92cd3 | exactly 1
C15 | sha | T5\cl449_heldout_blind_fit_entry\evidence\evidence_v5r2\REHEARSAL_COMPARE.json | 6520700870a1fc8f5645d8f8340125d6293cef823b3534fa9d06504a92fe30c7
C16 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\w1_gpu_samples.csv | 578328c90e8918fb3711af8d7fb7dbc955f2ed70bcf6e26ad2109bf442f7458f
C17 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261006.json | 531d979e3bd1db1237e79e8848a20e32d92047a7c80892a423b2a2e5f0c0cf41
C18 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261007.json | 491c64b7bec57b2ee2738d686bdc6ece71544fa0b3d58ebfc06f43b1735c1bc0
C19 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261008.json | 1dba6297a08bbdf20d8c292bb363e640a3a8b6359c2a8e8c7f01dcd960a145ca
C20 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\w2_precheck_output.txt | be33cd389eabcbc2d0713149334e317ed9ef34198d8d6c3264e7883cf3a0b319
C21 | line | T5\cl977_heldout7b_blindfit_w0_w2\exec\precheck_w2.py | 20 | contains "info = os.stat(labels['h5_path'])"
C22 | line | T5\cl977_heldout7b_blindfit_w0_w2\exec\PLAN_SHA256.txt | 1 | contains "f19842172503959da7ddac3e00e67b0d175f0c88c6a6dc2981d55d1644af59c3"
C23 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\RELEASE_SHEET_CL977_BLINDFIT_REAL_UNSIGNED_2.md | 7366e084c9922561e2952fe6d75237fa6d2c10b5c9ece4ef04aa1d50cf424660
C24 | line | T5\cl977_heldout7b_blindfit_w0_w2\W5_MARGIN_FROM_W1.txt | 8 | contains "other_mib_min=5349 other_mib_max=12030"
C25 | line | T5\cl977_heldout7b_blindfit_w0_w2\W5_MARGIN_FROM_W1.txt | 9 | contains "other_max_rise_mib_window_10800s=6681"
C26 | line | T5\cl977_heldout7b_blindfit_w0_w2\W5_MARGIN_FROM_W1.txt | 10 | contains "other_max_rise_mib_window_fit_s=6327"
C27 | line | T5\cl977_heldout7b_blindfit_w0_w2\exec\w2_precheck_output.txt | 25 | contains "2929026"
C28 | output | T5\cl977_heldout7b_blindfit_w0_w2\exec\w1_collection_output.txt | regex 1741385 | exactly 1
C29 | sha | T5\cl972_heldout7b_blindfit_prelaunch\WALK_BLINDFIT_REAL_20261206_ADDENDUM_01_W5.md | 8a64384e666da334af25f1b6ec874fdddb39746d36881712fb5ff4ea68ac8774
C30 | line | T5\cl977_heldout7b_blindfit_w0_w2\W5_MARGIN_FROM_W1.txt | 13 | contains "threshold_free_mib=7449"
C31 | line | T5\cl974_keyan3_rulings_blindfit_w5_w12\RULINGS_2026-12-06_0117_blindfit_w5_w12.md | 24 | contains "剩下的风险"
N01 | nocode | 把关的范围与结论
N02 | nocode | 余量推导与判断；数值取自所绑重算结果与原始输出
```
