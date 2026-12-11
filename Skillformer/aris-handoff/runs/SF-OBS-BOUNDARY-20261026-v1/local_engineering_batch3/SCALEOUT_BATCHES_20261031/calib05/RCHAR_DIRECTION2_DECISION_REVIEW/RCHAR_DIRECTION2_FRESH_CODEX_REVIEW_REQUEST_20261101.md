# fresh Codex：rchar 方向 2 决定文本复审请求

这是只读、fresh-context 的决定文本复审。不要修改任何文件，不连接服务器，不读取真实数据或 mini，不打开数组，不运行实验、安装或 GPU。

## 作者、决定状态与审查身份

- 被审建议文本由 Claude 提出，用户已经明确采纳；本审查不得重新开放方向选择。
- reviewer 必须是 fresh Codex；相对于 Claude 作者，项目记录为 cross-model 决定文本审查。
- 这不是代码复审，不授权执行，也不确定新公式的系数。

## 主材料

1. `D:\Codex\Skillformer\aris-handoff\AMENDMENT_REQUEST.md`，SHA-256 `13ad515db7d0d205663d0dbce51249a4e394229d75eea3675f6a68241bd3b4b4`；重点是末节“用户决定（2026-11-01）：rchar 上限采用方向 2，系数等更多数据”，第 348–361 行。
2. `D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\SCALEOUT_BATCHES_20261031\calib05\RCHAR_FIVE_POINT_REESTIMATE_REPORT_V1.md`，SHA-256 `150597a4ace196fc270992c3dc0899c75f870115f6b31d2dd8674a1eff0c2def`。
3. `D:\Codex\Skillformer\aris-handoff\tools\formal_scaleout_driver_v11.py`，SHA-256 `49ea0bb4c962fb7adddb65622d07b545a3faa2fd8bcd91891900bbd6faf3d32d`。
4. `D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\SCALEOUT_BATCHES_20261031\BATCH_EXECUTION_REQUEST_V4.md`，SHA-256 `6afd0ce54bedf2817dc53f34df371c0b1ade6b84bd4224cd800024dbb075e56d`。
5. `D:\Codex\Skillformer\aris-handoff\idea-stage\docs\research_contract.md`，SHA-256 `7889bf9af8e8760266f991658c8479226a122c2e30ef2feb7cc7ad66bf674354`。
6. `D:\Codex\Skillformer\aris-handoff\config\preregistration.json`，SHA-256 `d54aee7dc86a8efb081fa8f60c57b7f171e7d54461545adc7b3c6070a967af04`。
7. `D:\Codex\Skillformer\aris-handoff\config\execution_policy.json`，SHA-256 `1be6b45ebc6125338f2e1a789a6c868c4ae621d16852cea71cfb454225209745`。

## 已采纳决定的固定含义

1. 最终方向是版本化地给 rchar 上限加入记录数项；不采用拆分执行粒度或跳过高风险父日志。
2. 当前校准期间公式保持不变、继续失败关闭；物理读盘上限与 I/O 门槛保持不变。
3. 现有五点不足以定系数。先逐批、逐动作另行批准两个较大父日志：D0 `2021.09.28.08.05.03_veh-53`，随后才是磁盘负担更重的 V0 `2021.06.12.11.48.53_veh-35`。
4. 收集新数据后，才写版本化公式、合成测试、cross-model 复审并逐批取得新授权；不得追溯改变既有运行。
5. calib04 继续锁定，直到新公式通过复审。若新数据不支持记录数项，必须回来问用户，不能自行换方向。
6. D0 粗估约为现行上限 0.72，但该估算只用 Pittsburgh 两点斜率，**没有覆盖新加坡地图，不是安全保证**。V0 的预计读盘量和耗时必须在其批次准备时单独列出。

## 请审查

仅判断这份已采纳决定文本能否作为后续本地准备和未来版本化实现的合规依据：

1. 是否与合同、预注册、现行失败关闭门禁、逐动作批准和负面结果保留相容。
2. “只在未来版本改 rchar、物理读盘与 I/O 不变”是否被正确限定为待更多证据和复审的方向，而没有偷改当前门槛或把 Claude 的共享磁盘判断写成已证明事实。
3. 两个新校准点的顺序、calib04 继续锁定、D0 估算的地图覆盖局限和 V0 重负载另行报告是否写得足以防止误执行。
4. 是否存在必须在准备下一个 D0 之前修正的 BLOCKING 矛盾。不要以“可以写得更漂亮”制造阻断，也不要重新选择方向。

## 输出格式

用中文输出：

- `唯一总判定：PASS` 或 `唯一总判定：BLOCK`；
- `BLOCKING`：逐项给出文件位置、具体矛盾、为什么会使执行不合规；没有则写“无”；
- `NON-BLOCKING`：只列真实存在的限制或后续应披露项；
- `审查范围与身份`：说明这是决定文本审查、是否完整读取主材料、没有执行操作；精确模型若宿主没有返回就写未知，不要推测。

若判 BLOCK，主执行者将停止，不准备下一个 D0，并向用户报告。
