# 终点误差验收计划补充一（第一次运行之前）

补的是 ACCEPTANCE_PLAN_FDE_20261223.md（551457b4…），不改原件。2026-12-23 10:47，科研（11）。

1. **模块改名 fde32 → fde33，跑之前。** 写核查脚本时发现：合并文件每颗的条目里留着 `columns`（五个字段名），会被模块自己“任何列表不超过 3 项”的规则拒掉，合并就写不出数。fde32.py（881fb61f…）已经记过摘要，照规矩不改，留着，从没跑过；fde33.py 只在合并的每颗条目里同时去掉 `columns` 和 2,000 个均值，别的一个字节不变。计划里写 fde32 的地方，都指 fde33。
2. **核查脚本改名 check_fde32.py → check_fde33.py**，跑之前，内容照计划。
3. **跑之前的摘要：**

|文件|SHA-256|
|---|---|
|ndp_t1/r4/entry32/fde33.py|cb9293281c3e3270f6d00cdaeaa3485ae65e76924a0f78d9f3d36fa54a18a1a4|
|ndp_t1/r4/entry32/entry32.py|e2bb3e33ab671281c00ba5be8f159483acf40ab950e7a862f56c6ccd018244da|
|ndp_t1/r4/entry32/accept30.py（r3 原字节）|dceb60852eff04090313f82cbc21ce4b03e1e8c0246a77d2e8f2f115f630f65d|
|ndp_t1/r4/entry32/flags31.py（r3 原字节）|4e81e2c8d75bafb70e73661377b347e3d754111d1e32b509156ec930abaea2bc|
|ndp_t1/r4/walk_t1_r7q.py|3e8982d83ac9a02916b69fb280ca2f50d293c87078d3a02dad99b2d4eb976a27|
|ndp_t1/r4/check_fde33.py|595703ffb7ead0c65c0e612f2121d67c4b9f32e695dcf11797171f0737501e91|

4. **运行顺序：** walk r7q good（输出 out_r7q_good01）→ walk r7q fault（out_r7q_fault01）→ check_fde33.py，对照 r6q good01。都在本机，自造数据，PYTHONIOENCODING=utf-8，`python -I -B`。
