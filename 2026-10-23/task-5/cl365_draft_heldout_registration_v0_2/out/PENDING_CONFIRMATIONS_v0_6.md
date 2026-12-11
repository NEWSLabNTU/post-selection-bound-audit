# nuPlan 留出录制第二轮登记 v0.6 · 待确认事项

## CL408 把关记录 §3 提交用户裁定的三项

1. **新增对比的随机流目录（§4.2，101–107）。** θ1–θ4 保留原来的调用。全部新增双带对比的逐系统效应及共同支持三系统均值另作一次批调用，新建 PCG64(20261021)，按完整有效 (city, vehicle_day) 签名去重，再按 `repr` 次序取索引。相同签名共用一束，缺失效应不占索引。
2. **θ 情形④的冻结原句（§4.4，113）。** 并列印出两个实际标准误。聚类 SE 严格小于日级 SE 时用 Stage 2 第 223 行原句；相等或更大时只述位置，披露偏离冻结措辞。
3. **θ 零宽带的说明句（§11.15，308）。** 对每次有效的零宽回退都采用下列英文。请确认改用关于日贡献的一般说明，并在冻结时逐字确认。

> The frozen fallback gives a zero-width cluster band because the observed daily contributions have zero variation. Its width does not establish 98.75% coverage.

## 冻结时逐字确认的英文

| 文稿位置 | 逐字核对范围 |
|---|---|
| O9，§3.3–3.4（74–93） | 两条主句、两带附句的四个端点名、四种位置句、Δ 标签及负值与零值后缀。两终点共用第 74 行的 D／R 表头。 |
| O12，§11.12（246–268） | N6 − M1 的两条情形①句、未定句、选择历史表注，以及 M2 的整条固定表注。Q5 的 higher error 句用绝对值；M2 表注中的 “can differ” 及末句均列入逐字确认。 |
| O15，§11.15（302–310） | 单带标签、单带句的缺失方法与原因占位、两种现存方法限定、θ 零宽标签及上述说明。恒零示例按同一模板填槽。 |

本轮涉及的三个固定英文位置如下。Q5 的另一处固定英文（第 254 行）一并列出。

**O9 双带附句**

> Two nominal 98.75% bands, unvalidated for this contrast and neither confidence intervals nor significance tests, were [{l_day},{u_day}] mm (city-stratified day resampling) and [{l_cluster},{u_cluster}] mm (vehicle-ID/date clustering).

**Q5 的 N6 − M1 负收益情形①**

> With action windows and step magnitudes held at N6's, the principal-axis step had higher error than the full predicted-residual direction by {g} mm on these recordings under both dependence treatments.

**Q5 的 M2 固定表注**

> M2 − C-med is the gain of a whole policy in which the gate is reapplied to a donor window's predicted residual; its action set can differ from N6's and it does not isolate the source of N6's gain. Both registered band procedures condition on the sealed donor assignment.

**O15 单带句**

> Only the {day-resampling | cluster} band could be computed ({missing_band} band unavailable because {failure_reason}); no two-band reading is made.

## 7b 之前要定或要验的事

| 条款 | 待定事项或待验凭据 |
|---|---|
| §0.1、9.2、11.14 | 原复审会话复核本版，完成独立冻结、时间戳、修订日志及确切版本摘要。 |
| §4.2、11.14 | 绑定薄调用层的版本与 SHA-256、分析代码与合成数据端到端测试凭据。核五层、签名目录、束复用、完整性停点和统计退化的实现。 |
| §2.4、5.2–5.3、9.3–9.4、11.6、11.14 | 核盲终拟合和无标签套用入口、逐系统封存物、N6 与 S 分存的 α、P_diff 参数及其 dev 输出未读声明、限字段日志。每个有定义的臂核数值 τ 与原编号；m < 2 的 N6-1se 核未定义记录、空 SE／τ／编号及无所选动作率。 |
| §1.5、9.10、11.14、11.19、11.21 | 绑定枚举器、场景及时网配置、键序列化和独立比较器。预定换机所用 dev 子集、摘要及字节不一致的处置，核受保护构建、资格与无标签动作接口。规定批准后、前向前出具 H5 双向键及评分掩码对账；各系统 M2 映射、摘要、动作在批准后、唯一连接前封存。 |
| §8、9.5–9.6、11.14、11.18 | 暴露设计版本与 SHA-256 由 7b 绑定。核第一、二层及 T3 终局回执（7 编号、26 日，含 3 个未认证日及已知城市敏感性）、四指标与两档命中的定义；核第三模型与 Wayformer 次要复现方案的时限及锁定回执。 |
| §9、11.14 | 按原 13 项逐项核 D2 执行与审定、checkpoint、所依赖的 WOMD 第三种子状态、补登记、账本与预算及其余回执。7b 另载批准人、时间和确切摘要集合。 |
