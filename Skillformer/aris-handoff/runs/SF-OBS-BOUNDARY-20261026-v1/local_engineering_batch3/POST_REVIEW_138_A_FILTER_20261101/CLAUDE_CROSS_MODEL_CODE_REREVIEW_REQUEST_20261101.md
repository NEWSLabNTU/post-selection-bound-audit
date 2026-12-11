# Claude 跨模型代码重审请求：A input-only lidar filter v3

## 0. 路由和止损

- 这是用户允许的 **一次** 修复后重审；若仍为 BLOCK，执行者停止，不开下一轮，交用户决定。
- 代码作者：Codex。复审者：Claude。请在回复中写具体模型、模型家族、会话是否 fresh；若不是 fresh，请明确写出。
- 只读静态审查。不要改文件，不连接服务器，不读真实/mini 数据或数值数组，不打开 208 字节排除文件，不运行 loader/K，不改 policy，不发送 API 包。
- 本重审不授权或禁止 A 提取、服务器动作、K 冻结或 Y_A。

## 1. 必读文件和固定 SHA-256

1. 上轮 BLOCK：`.aris/traces/experiment-bridge/2026-10-27_run02/142-a-lidar-filter-v2-claude-cross-model.response.md`  
   `b85a78a176abfe59a8b3f2614cb6ef4e5435aabfdae70effe8bc541ff6db16b6`
2. 保留的 v2：`aris-handoff/tools/formal_a_lidar_filter_v2.py`  
   `3883a95872d4e5305e77e701c663afecdbed520b8a21b856d2f29e68f75d0344`
3. 修复后的 v3：`aris-handoff/tools/formal_a_lidar_filter_v3.py`  
   `60176898a25ed18424e415ba15296df3656aa17237bb0038618b67fb8d5799c1`
4. v3 测试：`aris-handoff/tools/test_formal_a_lidar_filter_v3.py`  
   `2f2f92f42896d6c0eb5d877074068d07358ec4cd55e3f1d667e37731d2ac7e51`
5. 身份 canonical：`aris-handoff/tools/formal_data_boundary_v3.py`  
   `4eface625cdbb3c60c8f13b547d284a949466b44cb7203d4d54af14e2849a79b`
6. 真实 anchors：`aris-handoff/tools/formal_data_extract_v3.py`  
   `7a41a1c446f818127c7c20b9a6fe83c6f4900c75348259ea2f826ca55dee9161`
7. 真实 loader 校验：`aris-handoff/tools/formal_data_load_v3.py`  
   `a6707e4d0f6523b18b621093c84cbd8827152521907a03fab778585108d7c9b6`
8. 真实 sample_grid/validate_times：`aris-handoff/tools/formal_time_grid_v3.py`  
   `78de0e5268c3d56edaefaddbb163531ef350104d6c20fc8442b3c77afafa2538`
9. 完整本地报告：`A_LIDAR_FILTER_V3_FIX_REPORT_20261101.md`  
   `f96e716ccf400b0bdf3093bcbda66b22ebeaf4ecbd3dca813e8744eec03a298c`
10. `LOCAL_SYNTHETIC_TEST_ATTEMPT4/` 全部文本，确认封套失败被保留；其中 `ORCHESTRATION_FAILURE.md` SHA  
    `a4322d4859923a5f28db6479cb84256a7a7fed408ef629bcdae630fbadd87c54`
11. `LOCAL_SYNTHETIC_TEST_ATTEMPT5/` 全部文本；summary SHA  
    `b71c181031cb375417cb68c6ae362df0cdc5511a75db227b70725f03b5c85570`
12. calib02 第二份更正：`../SCALEOUT_BATCHES_20261031/calib02/BATCH_EXTRACT_ACCEPTANCE_REPORT_ADDENDUM_2_20261101.md`  
    `43ef28aea867394ee700ab046a75ba00a13bf4d1de5b28441db3b70f51924973`

## 2. 必查问题

1. **B1 是否关闭**：v3 是否确实用提取器和 loader 的换行 canonical 生成 record_id；报告 JSON 的无换行 canonical 与身份 canonical 分离是否安全。
2. 测试是否真正独立：固定字节向量及完整 SHA 是否没有由被测函数生成；真实 `validate_input_record()` 接受的身份是否能走过过滤器。
3. **N1 测试是否真实**：三项新增测试是否实际调用 `anchors()` 和 `sample_grid()`，是否覆盖规则帧、开头历史失败与第一段短；测试断言是否符合源码，而不是替身行为。
4. 相对 v2 的实现 diff 是否只包含版本/schema、身份 canonical 修复和必要说明；review 140 已关闭的三项是否没有回退。
5. attempt4 是否诚实保留为封套失败，attempt5 的 Windows/WSL 18/18、exit 0 是否有保存证据支持。
6. calib02 第二份 addendum 是否正确撤回“尾点解释合理”，并保持“未读排除原因、原因未知”。不要读取该排除文件。
7. 是否存在新的 blocking。N3/N4（A 角色/manifest 绑定与正式 K 集成）尚未实现，请自行判断它们在当前“独立过滤模块、尚未接入正式 K”的范围内是否仍为非阻塞；不要自动扩展实现范围。

## 3. 输出格式

只给一个总判定：`PASS` 或 `BLOCK`，并分别列：

1. BLOCKING（带文件/行号和最小反例；没有则写无）；
2. NON-BLOCKING；
3. 上轮 B1 与 N1 的逐项处理结论；
4. 审查范围和未验证内容；
5. reviewer 身份、模型家族、会话是否 fresh。

若仍为 BLOCK，不要修改代码；执行者将按用户要求停止并请用户决定。
