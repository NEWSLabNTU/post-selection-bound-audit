# STAT-SPEC 合成验证 DGP（运行前由代码固定）

状态：实现检查规范，不是新的科学结论或真实数据模型。

## 固定规模

- 城市日数：Boston 21、Las Vegas 141、Pittsburgh 19、Singapore 40、未认证 22，总计 243。
- 4 个登记参数作为同一 family。
- 内层：10,000 次城市分层 vehicle-day bootstrap，PCG64 seed 20261021。
- 外层：每个情景/效应 2,000 次，PCG64 seed 20261022。
- 效应：0、0.005、0.01、0.02。
- 独立有限方差零效应 family false-positive 复核线：
  `0.05 + 3*sqrt(0.05*0.95/2000) = 0.0646201915`。

## 固定情景

1. `iid_normal`：正的异质 baseline；日级共同高斯扰动加参数特异高斯扰动。唯一自动放行情景。
2. `iid_heavy_tail`：共同项为 df=3 的 t 分布；有限方差但重尾。
3. `skew_shared_j0`：中心化 lognormal 偏态项，并让收益噪声与共享 baseline 有相关成分。
4. `sparse_swap`：仅 25% 日出现非零共同响应，其余为零；模拟合法/有作用 swap 稀疏。
5. `vehicle_date_dependence`：按 confirmation 登记的真实 vehicle-token/date 复用结构加入车辆与日期随机效应。该情景是失败压力，不要求日级方法保持名义覆盖。

四个 family 参数共享 baseline 和共同日扰动，但有参数特异噪声；用于检验联合错误，而不是把四项伪装成独立。

## 判定

- 只在 `outer=2000` 且 `bootstrap=10000` 的正式规模结果上判断。
- 独立有限方差、零效应情景若 family false-positive > 0.0646201915，统计实现/近似不放行。
- 任一参数存在退化重抽时，该次 family 计为未覆盖；不删除并补抽。
- 依赖情景超线是预期风险信号，不反向调 DGP 或把它写成“实现错误”。
- 合成通过只表示代码在模拟假设下未发现明显错误；不证明真实 confirmation 日独立。

完整数值在 `code/synthetic_validation.py` 中先于正式运行写定。以后若改变 DGP，必须另版并保留本版结果，不能根据通过率回调。
