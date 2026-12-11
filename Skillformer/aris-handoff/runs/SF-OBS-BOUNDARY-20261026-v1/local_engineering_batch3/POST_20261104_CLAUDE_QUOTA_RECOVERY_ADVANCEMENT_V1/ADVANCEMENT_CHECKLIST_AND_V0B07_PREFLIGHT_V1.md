# Claude 额度恢复前推进清单与 v0b07 本地预检

状态：`RECORDED / V0B07_LOCAL_PACKAGE_READY / FRESH_ASTRA_PROVISIONAL_PASS / NO_SERVER_ACTION`

## 复审路由结论

- 当前 Codex 会话可以派发 fresh Codex 子智能体；这只能登记为 `same-family provisional`。
- 项目没有 `.aris/reviewer.json`，当前 host 默认路由为 Codex native。
- 当前工具面没有 Claude、Antigravity/Gemini 或 Grok reviewer transport，因此本会话不能把子智能体伪称为跨模型 reviewer。
- 结论：A 类 v0b07 可按用户决定使用 fresh Codex 有限核对继续推进；B 类仍必须等待 Claude 跨模型复审，fresh Codex PASS 不替代 Claude。

## v0b07 固定范围

最新 V0 账本为 revision 240，SHA-256 `91ff19d236346e9bd68af34df22c74fa9010f93acdf9df568467296b2df2dc3e`。其中 13 个 `NOT_STARTED` 父日志为：

1. `2021.10.04.18.25.22_veh-28`
2. `2021.10.04.19.10.20_veh-28`
3. `2021.10.05.13.12.43_veh-28`
4. `2021.10.05.13.49.59_veh-28`
5. `2021.10.05.17.48.44_veh-28`
6. `2021.10.05.18.36.26_veh-28`
7. `2021.10.05.19.11.47_veh-28`
8. `2021.10.13.14.40.14_veh-28`
9. `2021.10.13.17.10.30_veh-28`
10. `2021.10.13.17.44.34_veh-28`
11. `2021.10.13.18.27.19_veh-28`
12. `2021.10.13.19.04.40_veh-28`
13. `2021.10.13.19.37.51_veh-28`

## 固定工具链

- preparer v6：`12c36442884616a87515e43065f4de195d7fb0eb78f8dfe9bfc7c7779489d1be`
- batch sources v5：`716fcbc719fb59d980e0eb08b0f6caaaa17b45fd7aec17f1c31b35825f30b6ca`
- static checker v3：`c9cd2819c3652100ce94ecdbe795a835396f62a1822b1fd5107c43ebcd119057`
- gate v10：`be29cc96b62d5a88488494fcf0d9a43be150071be8d2dce979b9c9e14155630b`
- runner v5：`a5ea0feb08d777d238444cae920f343eee6741ddaa652d9d797b957fe72e1576`
- driver v14：`9808aaceaf44e31c3807414dff903430b58085081133a7346287e75fb44f8ce8`
- acceptance validator v5：`78076c4ec391a27338eb5e53821c723f2bc5031a02f8161d93946438328eda07`

## 时钟与待补输入

- wk1103b `clock_measurement.json` SHA-256：`31cc7acfb57da235e036c584b07f240d21ef85a130f9807a6d231782aeee9056`
- 测量时刻：`2026-11-03T19:14:41.229169+08:00`
- 24 小时有效期约至：`2026-11-04T19:14:41.229169+08:00`
- 过期后必须先用已复审时钟链 v7/v8 重测，仍须用户单独批准服务器动作。
- 用户补充：WK 已于 `2026-11-04 05:00` 结束；今天另一主线暂时不会有服务器动作。因此 v0b07 当前按 `other_mainline_server_action_running_user_confirmed=false`、五项共存字段全为 `null` 准备，不沿用 WK V2 共存分支。
- 正式生成 v0b07 bundle 尚缺两个确切时间值：`true_start_deadline` 与 `true_next_mainline_action`。用户“今天另一主线暂时不会有服务器动作”的确认不擅自换算成某个时间戳。
- 固定公式：`cutoff = min(start_deadline, next_mainline_action - 48 min) - 5 min`；`policy_expires_at = cutoff + 50 min`。

## v0b07 后续本地结果

- 用户随后明确“另一主线今天没有动作了，你现在就可以推进了”。本地包采用 start deadline `2026-11-04T17:00:00+08:00`，把次日00:00作为用户确认无动作日后的保守最早边界；cutoff `16:55`，policy expiry `17:45`。17:00是准备值而非用户批准原话，未来服务器批准必须显式绑定或替换。
- 13/13普通 `NOT_STARTED` V0 已生成bundle；verifier v3与static v3均PASS；上传脚本259,167B，最长证据路径232。
- fresh GPT-6-Astra / ultra（fork_turns=none）有限复审PASS、0 blocking；OpenAI/Codex同家族 provisional，不是cross-family、不能替代Claude。回复SHA `9a27576af3199722fcaf5cbd369735c5c1c0a0d30afb44ed051c5f9dd962f739`。
- 未init真实条目，未连接服务器、修改真实policy、读取真实数据或使用GPU。

## B 类与禁止项

- V0 两个 `FAILED_PRESERVED` 重跑规划工具：待 Claude，不可用。
- K B1/B2 修复版：待 Claude，不冻结 K。
- 首个历史 D0 回执导入 V2：待 Claude，不执行。
- A4：只可本地整理；`K 已冻结` 继续为未满足。
- 读取二真实 catalog：须等普通 V0、首个历史 D0及两个重跑父日志完成后补齐；当前不可执行。
- 不使用 GPU，不修改合同或预注册，不以 fresh Codex 代替 B 类 Claude 复审。

本记录没有连接服务器、读取真实数据、修改真实 policy、init/open 条目或创建服务器执行授权。
