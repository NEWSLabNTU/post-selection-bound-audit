# A input-only lidar filter v3 本地修复报告

日期：2026-11-01。范围仅为 Claude 复审 142 的 B1 修复、N1 合成测试补充和 calib02 措辞更正；不授权也不执行服务器、真实数据、mini、数组、loader、K、GPU 或安装操作。

## 1. 复审 142 归档

- Claude 原回复 SHA-256：`b85a78a176abfe59a8b3f2614cb6ef4e5435aabfdae70effe8bc541ff6db16b6`。
- trace：`.aris/traces/experiment-bridge/2026-10-27_run02/142-a-lidar-filter-v2-claude-cross-model.{request.json,response.md,meta.json}`。
- reviewer 自报为 Anthropic `claude-opus-5-5`，cross-family；**会话不是 fresh**。该会话此前写过交接文档和 calib02 报告，并提出过过滤方案。
- 判定：`BLOCK`，1 项 blocking、6 项 non-blocking。该判定只评价 v2，不自动阻断 A 提取。

## 2. v3 修复

- v2 原样保留：
  - `formal_a_lidar_filter_v2.py`：`3883a95872d4e5305e77e701c663afecdbed520b8a21b856d2f29e68f75d0344`；
  - `test_formal_a_lidar_filter_v2.py`：`f2dcc72c9cf0b5b5d5a68301b23856c1f744e48f80287c95019884e63ffe253d`。
- 新建 `formal_a_lidar_filter_v3.py`：`60176898a25ed18424e415ba15296df3656aa17237bb0038618b67fb8d5799c1`。
- 新建 `test_formal_a_lidar_filter_v3.py`：`2f2f92f42896d6c0eb5d877074068d07358ec4cd55e3f1d667e37731d2ac7e51`。
- v3 的身份哈希直接复用 `formal_data_boundary_v3.canonical`，因此与提取器和 loader 一样，对 canonical JSON 末尾的换行一起取 SHA-256。报告/候选索引自身的 canonical JSON 仍保持 v2 的无尾换行格式，避免无关格式变化。
- 独立固定向量：
  - 不带换行：`3776719bda6c0946e607d520312e143dfeb798fe4095a7ea1aa4f80d721b0c47`；
  - 带换行：`54898d356d1314b721cce65115f4542d7475451ad3613d6b953bf8f5574b91d1`。
- 测试不再调用被测 `identity_record_id()` 生成候选期望值；另有真实 `formal_data_load_v3.validate_input_record()` 接受后再进入过滤器的往返测试。

## 3. N1 合成测试

新增测试直接调用真实 `formal_data_extract_v3.anchors()` 与 `formal_time_grid_v3.sample_grid()`：

1. 规则 20 Hz 时间线；
2. 开头历史因 pose 偏移失败，首个合法 anchor 延后 500 ms；过滤器对名义 probe 网格失败关闭；
3. 第一段不足 2 秒，第二段开始后真实提取 origin 比 probe 理想 origin 早 50 ms，仍在严格 150 ms 内。

这些测试固定并暴露 N1 的边界；它们不声称真实父日志一定属于其中一种情况，也不替代 K 冻结前的逐条比较。

## 4. 测试证据

- `run_local_synthetic_tests_v4.ps1` 的两个测试进程均为 18/18 PASS、exit 0，但 summary 阶段因 PowerShell `True` 字面量错误失败。`LOCAL_SYNTHETIC_TEST_ATTEMPT4` 原样保留并标为 `INCOMPLETE_ORCHESTRATION_FAILURE`，不能冒充完整 PASS。
- 修正脚本 `run_local_synthetic_tests_v5.ps1`：`13d92e53cbe527c078c05e5a5a93c73e576194f66ce97515870f07da3f6386b8`。
- `LOCAL_SYNTHETIC_TEST_ATTEMPT5/summary.json`：`b71c181031cb375417cb68c6ae362df0cdc5511a75db227b70725f03b5c85570`。
- Windows Python 3.9.13：18/18 PASS，exit 0。
- WSL `sf_server_cu128` Python 3.9.25：18/18 PASS，exit 0。
- 两次都只使用合成数据；没有连接服务器、读取真实/mini/数组或 208 字节排除文件，没有 GPU。

## 5. calib02 再次更正

新增而不覆盖历史文件：`calib02/BATCH_EXTRACT_ACCEPTANCE_REPORT_ADDENDUM_2_20261101.md`，SHA-256 `43ef28aea867394ee700ab046a75ba00a13bf4d1de5b28441db3b70f51924973`。更正为：记录数与排除数之和符合提取器网格；唯一排除原因未知；尾点解释没有得到代码支持。208 字节排除文件未读，仍须用户单独批准。

## 6. 当前门禁

- execution policy 未修改，SHA-256 仍为 `b3651a45be010b48ad6548f4eafd960a2af0e28b9193f963eddbb886e8d2a76c`，所有执行开关保持关闭。
- v3 只完成本地实现与合成测试，尚未得到 Claude 的一次性重审结论，尚未接入正式 K。
- 本轮 BLOCK 不挡 A 提取；A 批次和每次服务器动作仍须用户逐项批准。

## 7. Claude 跨模型重审 143

- 源回复 SHA-256：`1deddb6a064384ce057ad66b10cd0f011425e472d703943b2f6de53c069d6cce`。
- reviewer 自报 Anthropic `claude-opus-5-5`，与 Codex 作者构成 cross-family；会话不是 fresh。
- 判定：PASS，0 blocking、5 non-blocking。范围仅为独立模块和合成数据；过滤器尚不可用于真实运行或正式 K。
- K 集成时必须修复 `-I` 启动问题，补完整过滤链路测试并写清 record_id 末尾换行；集成另做跨模型复审。
- 真实运行如因匹配偏差中止，停止并询问用户，不得放宽容差。

