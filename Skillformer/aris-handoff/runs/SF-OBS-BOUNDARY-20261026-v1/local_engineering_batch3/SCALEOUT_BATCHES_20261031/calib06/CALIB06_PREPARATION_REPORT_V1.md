# calib06 本地准备报告 v1

日期：2026-11-01。状态：`LOCAL_PREPARATION_COMPLETE_SERVER_ACTIONS_UNAPPROVED`。

## 1. 前置决定与复审

- 已按 `AMENDMENT_REQUEST.md` 末节执行用户采纳的 rchar 方向 2，不重新开放问题：现行公式不改、失败关闭，物理读盘上限和 I/O 门槛不变，calib04 保持锁定。
- 决定文本由 Claude 提出；fresh native Codex reviewer 按请求使用 `gpt-6-astra` / `xhigh`，宿主未返回确切 served model，故精确模型记为未知。因作者为 Claude、reviewer 为 Codex，项目口径记 cross-model。结论 PASS，0 blocking、3 non-blocking；response SHA `e02524bd3fb4bec6916600271d8387c656f4a58376141c4b84b0fef071d5066f`。
- non-blocking 边界：约 0.72 只由 Pittsburgh 两点外推，不覆盖新加坡地图；后续重 V0 须单独列预计读盘量和耗时；本审查没有验证数值模型或授权公式实现。

## 2. 目标与身份

- 批次：`calib06`；角色：D0；父日志 `2021.09.28.08.05.03_veh-53`。
- 冻结身份：Singapore / `train_singapore` / 10 个 DB 分片；`grid_points=523`，`valid_anchors_provisional=431`，`metadata_verified=True`。
- D0 账本 revision 6 SHA `42d245b132c4ec4dfff1a95555b2e6b7d9c8dab762ce66a5549bc40076390bd8` 中为 `NOT_STARTED`，没有 active attempt。

## 3. 构建与固定产物

- Windows Python 3.9.13、`-I -B` 本地封套显式加入已锁定工具目录后调用未修改的 `prepare_scaleout_batch_v1.py`（SHA `206e37917abf0222e4c848d0e121c64d79567907a070a081e91a67df1c7a93f3`），exit 0；底层 builder v2 SHA `054f6a94ef69d7754bddef1e9757e226fb83f421705a4fa072603e331cbe6305`。
- 此前一次只读 `--help` 启动检查直接在 `-I` 下导入失败，原因是同目录模块不可见；没有生成/修改批次或 policy。正式构建沿用 calib03–05 已验证的本地封套，不修改工具。
- spec 输入与批次副本 SHA 均为 `b8bb5a9cc85c0153758e0a445ba975422d9fb222505dc1fcd8cf2bd2e88b83cf`；plan SHA `66a8cb3f23930955af42e04b0ad7b941bf73d73ca2559d238dbed693040a8a51`。
- upload script / manifest SHA：`6363606221749136d5495b5845c30c04a991b046cf20073b1d84843fcebd3bbc` / `0a39ef569f2924bb9f3f0b47179629d2a0adfae5c76c7358a6f179dae5e41907`。
- extraction / control policy / worker request SHA：`4bddebe933bc8b8f3d587eedadb53134e4f4b462ae0998a1bd88cf0f982ef323` / `51a5dfadebffdb99ce5026e7f98a061a88ea6074661d769ab7cb9584a5856a96` / `5a5b072d9b3b9e144a7e63e80654274437cbfa6f1a2b2bdf733425c548a98bbb`。

## 4. 上限与风险提示

- 10 个 DB 合计 `249,380,864 B`；Singapore map `317,575,168 B`。
- `max_records=550`；fsize `85,983,232 B`；output cap `120,586,240 B`；rchar `2,804,695,040 B`；物理读 `2,714,439,680 B`。
- 方向 2 决定中的粗估 rchar 比例约 `0.72`，对应约 `2.02×10^9 B`，但它只由两个 Pittsburgh 点的记录数斜率推得，**没有覆盖新加坡地图，不是安全保证**。现行上限不改，真实超限即失败关闭。

## 5. 时间、占用和请求文字

- 批准后 4 分钟内启动，否则重新确认和批准。
- 最晚开始 `20:30`，驱动截止 `20:25`；`21:30` 明写为 plan 占位，不是另一主线真实安排。
- 最坏 48 分钟窗口到 `21:18`，control policy `22:00` 到期，时钟记录于今晚 `23:06:26` 失效；三者的顺序满足当前 plan，但每次实际批准时仍须重新确认窗口、VPN 和本机唤醒。
- 占用担保来源按每次批准时事实记录；动作一成功后不释放，占用保持到提取结束。释放只按通用请求 v4 第 5 节，不使用“残留查询”捷径，不自动新增服务器动作。
- calib05 的工程释放条件已经满足；用户消息同时列出“已恢复”和“还没恢复”两个互斥选项，因此 `calib05/RELEASE_RECORD.md` 将实际恢复状态保留为待用户明确选择，没有猜测。

## 6. policy 与本地复核

- gate v8 新增全锁 `scaleout_batch_calib06`；before SHA `1be6b45ebc6125338f2e1a789a6c868c4ae621d16852cea71cfb454225209745`，after SHA `3e1e70029d3a717ca5285b3741c9ded78fc54afa1965aa3b8a5b650ecb343724`。
- init audit 证明其他 53 个条目相等；calib04、calib05 值未改，calib04 仍 `NOT_STARTED` 且全锁；calib06 没有 true authorization switch，`execution_forbidden=true`。
- 所有 9 个批次 JSON 可解析；driver v11 的真实 `load_plan()` 接受 plan，时钟在检查时仍有效，计算截止线为北京时间 `20:25:00`。
- `control_upload.sh` 的本机 WSL `bash -n` exit 0。受限沙箱首次只在 WSL 启动层返回 `WSL/E_ACCESSDENIED`；随后仅对同一条本地、无网络语法检查取得宿主权限并通过，未连接服务器。
- init / init audit SHA：`ae3361450f1794afa73735160470a3eedb1f2652a4b5fd132fa41208f5acda4c` / `2f971ddcb56f1fb7c95857d0a932554f7cce208f4b255782b1ab35a52f510dad`。
- 动作一请求 SHA：`fcd8c5fff3f0a7dacf9d491a59af46db2a4e7f265b9ef68bf09b3a841dd8963c`。
- 动作二请求 SHA：`9a4111afde4026b7e0b1f17f264dd169c54cc11f507dfbc1ad80dc47c183f95e`。

## 7. 后续重 V0 的边界

V0 `2021.06.12.11.48.53_veh-35` 按用户决定排在 calib06 之后。本轮没有为它生成批次或执行请求；其未来本地准备必须单独列预计物理读盘量、rchar 风险和预计耗时，再逐动作向用户申请。

本轮没有连接服务器、读取真实/mini 数据或数组、安装、使用 GPU 或批准任何服务器动作。
