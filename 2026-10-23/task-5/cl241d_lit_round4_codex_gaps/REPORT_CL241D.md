# CL241D 第四轮文献补缺核实报告

检索截止：2026-11-17（Asia/Taipei）。任务 brief 的 SHA256 已核对，与给定值一致。以下只将已打开的作者原文或存档原始页面作为事实依据；搜索摘要与聚合站仅用于定位。G2 收录 4 张、G3 收录 4 张，不补满上限。

## 1. 方法卡片

### G1：指定存档、同署名相关记录与公开正文

#### G1-01 — Zenodo 23266553（指定目标）

- **标识**：检索用标题为 *Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation*；作者 Yang Peisen、年份及发布日期均来自任务 brief，本轮未能独立复核。[指定记录](https://zenodo.org/records/23266553)；会议、期刊、DOI 未核实。
- **核实状态**：`未能访问`。记录页及匿名公共元数据接口均返回工具访问错误；普通匿名 HEAD 请求另遇 DNS 解析失败，未取得 HTTP 状态。
- **设定**：未核实，不填写。
- **关键做法**：未核实，不填写。
- **关键数字**：无本轮核实的实验数字。
- **原文自己报告的失败或局限**：未能读取；不能把 brief 中的禁运信息写成本轮独立核实结果。
- **与第 2 节问题的关系**：这是指定的近邻选择同题线索，但本轮没有取得正文证据。

#### G1-02 — Zenodo 23137015（指定目标）

- **标识**：检索用标题为 *Model-Aware Agent Selection via Counterfactual Sensitivity Distillation for Motion Forecasting*，来自任务 brief；作者、年份、会议或期刊、DOI 均未独立核实。[指定记录](https://zenodo.org/records/23137015)。
- **核实状态**：`未能访问`。记录页及匿名公共元数据接口未能打开；本轮工具未返回 HTTP 410，因此只将“410”保留为 brief 提供的既有观察。
- **设定**：未核实，不填写。
- **关键做法**：未核实，不填写。
- **关键数字**：无。
- **原文自己报告的失败或局限**：未取得撤回说明、版本历史或墓碑页内容。
- **与第 2 节问题的关系**：这是另一个指定同题线索，不能仅据标题相似认定它与 G1-01 是同稿或前后版本。

两条指定记录的 DOI **均未核实**：尝试按 Zenodo 常见格式查询 DataCite 公开端点也未能访问，不能把构造的查询地址当成已注册 DOI；没有取得 `IsVersionOf`、`IsNewVersionOf` 等关系证据。

#### G1-03 — CauseGuard

- **标识**：*CauseGuard: Online mechanism-consistency attribution for vehicle motion forecasting under operator shift*；页面署名 **Peisen, Yang**，机构 Tongji University；2026-10-09，v1；资源类型 Software，Zenodo；DOI **10.5281/zenodo.23261309**。[原始记录](https://zenodo.org/records/23261309)。署名与机构相符，但未获得可将作者身份与两条指定记录进一步绑定的标识。
- **核实状态**：`只读过摘要`（公开 Description 与元数据；没有正文）。文件页面列明禁运至 2027-10-09。
- **设定**：摘要明确冻结轨迹预测器；输入签名含 16 项特征，另有可选 7 次探测；训练预算未公开。
- **关键做法**：区分观测退化、异常动作、邻居上下文扰动或选择；推理输入不含真实未来；监督生成器及目标函数的正文细节不可见。
- **关键数字**：Description 报告输入核心的三类 macro-F1：受控生成器 **0.816**，未见生成器 **0.711**；无可见表图编号，不能提升为正文核实。
- **原文自己报告的失败或局限**：响应增量的配对区间跨零；交互特征迁移较差；自然场景归因没有选出有效修正。
- **与第 2 节问题的关系**：公开摘要直接涉及冻结预测器、邻居扰动及“敏感性是否带来有效修正”。

#### G1-04 — LastExit

- **标识**：*LastExit: Recovery Feasibility Mass for Critical-Scenario Mining in Automated Driving*；页面署名 **Yang, Peisen**，同济大学汽车与能源学院；2026-10-01，v1；Software，Zenodo；DOI **10.5281/zenodo.23084568**。[原始记录](https://zenodo.org/records/23084568)。
- **核实状态**：`只读过摘要`（实际仅公开存档说明与元数据，没有论文摘要或正文）。
- **设定**：未公开模型冻结状态、候选数或预算。
- **关键做法**：不填写方法细节；公开说明仅称存档包含源代码及补充实验文件，并称论文已投 *Transportation Research Part C*，这不是接收或发表证明。
- **关键数字**：无公开实验数字；页面列明文件于 2027-10-01 公开。
- **原文自己报告的失败或局限**：无可见论文局限；页面注明投稿审查期间禁运。
- **与第 2 节问题的关系**：属于署名和机构相符的自动驾驶相关存档线索，不能据标题认定采用近邻选择方法。

页面确实显示“有较新版本”，但其 latest 链接返回 Cache miss，未取得新记录号或新版本内容；这一版本提示属于 LastExit，不能移植为 G1-01/G1-02 的版本关联。作者名两种顺序、完整标题、arXiv/OpenReview 定向检索、会议及主页检索均未找到可核实的目标正文；检索到的其他同名或近名作者没有合并身份。

### G2：校准 oracle 空间、候选数、零参照与兑现

两篇已知种子的当前 arXiv 历史均只显示 v1，本轮未发现新版本，故不重做方法卡片：[Gao 等](https://arxiv.org/abs/2610.37196)、[Shi 与 Assunção](https://arxiv.org/abs/2611.08285)。引用追踪中，前者的参考文献 [53] 导向 Yuan 等 2609.24745，后者的 [14] 导向 G2-02；标题/编号反向搜索没有核实到新增的独立引用论文，出现的聚合转载未计为被引证据。G2-01、03、04 来自扩展检索。

#### G2-01 — Test-Time Scaling in the Wild

- **标识**：*Test-Time Scaling in the Wild: Why Exploitation, Not Exploration, Is the Bottleneck*；Davide Romano、Kanak Raj、Jerrod Parker、Daniele Giofrè；2026-08-19；arXiv 预印本 **2608.18931v1**。[正文](https://arxiv.org/html/2608.18931v1)。
- **核实状态**：`读过正文`（§3–6、附录 F、G、J、K）。
- **设定**：固定生成器；BoN 候选数 2/4/8/16，其他方法匹配生成 token 预算；判别式 RM 成本不计入生成预算。
- **关键做法**：决策看 prompt、候选文本及 RM 分数；另用 judge 评分审计。§3.1 式(2)：\(h=(Q-\mu)/(Q^*-\mu)\)。同一回答重复评分四次估计 judge 方差；附录 F 校正 \(\hat O=\max_iJ_i-a_N(\sqrt{\hat\tau^2+\sigma_J^2}-\hat\tau)\)，其中 \(\hat\tau^2=\max(0,s_J^2-\sigma_J^2)\)。
- **关键数字**：附录 J 表26，**Qwen3.5-35B、XHigh、Overall** 的校正 oracle 口径：BoN+Skywork **h=0.152**，Fusion **h=0.396**；是空间兑现率，不是准确率增幅。
- **原文自己报告的失败或局限**：附录 F 指出 iid Gaussian 假设及跨模型共享 judge 方差的简化；融合、细化、粒子候选违反 iid，校正可留偏差。
- **与第 2 节问题的关系**：直接同时提供噪声校正后的可选空间和部署方法兑现该空间的比例。

#### G2-02 — Disentangling Task Difficulty from Run-Level Failure

- **标识**：*Disentangling Task Difficulty from Run-Level Failure in Agent Failure Prediction*；Mohsen EsfandyariDoulabi、Lawrence Arkoh、Biruk Tadesse、Vaishvi Patel、Mehul Sharma、Marcelo d’Amorim、Wesley Assunção；2026-10-04；arXiv 预印本 **2610.05572v1**。[正文](https://arxiv.org/html/2610.05572v1)。
- **核实状态**：`读过正文`（§4–8）。
- **设定**：分析固定智能体的重复运行，不重训生成器；C4 每模型每任务 10 次运行；比较固定 token 预算下的分配、终止策略。
- **关键做法**：以同一“模型–任务”为单元；监督为运行成功/失败，轨迹前缀训练逻辑回归等监测器，并对照不看运行的难度分数；式(2)：\(A_{pool}=wA_{within}+(1-w)A_{cross}\)。部署阈值在独立任务集调节，配对回放评估。
- **关键数字**：表2，C1 难度 oracle pooled AUROC **0.9454**、within-task **0.5000**；§6.1 正文报告 2M token 下分配解决 **162.0** 项、oracle **172.9** 项，即 **93.7% oracle 吞吐量**（该数字不是图4的 C4-L 设置，也不是去噪增益兑现率）。
- **原文自己报告的失败或局限**：§7 指明干预结果来自记录回放；早期信号弱不代表完全没有运行级信息。
- **与第 2 节问题的关系**：区分能识别任务难度的信号与能在具体一次运行中兑现干预收益的信号。

#### G2-03 — Whether or Where?

- **标识**：*Whether or Where? Tail Calibration Signals Finite-Budget Reward Hacking in Best-of-N Selection*；Cheng Gui、Yihua Shao、Lei Li、Jingcai Guo、Maolin Wang；2026-10-25；arXiv 预印本 **2610.34375v1**。[正文](https://arxiv.org/html/2610.34375v1)。
- **核实状态**：`读过正文`（§3–4、附录实验说明）。
- **设定**：冻结策略与 RM；受控题库每题 256 候选，PPE 每题 32 候选；在同一池内改变 N。
- **关键做法**：真实正确性监督候选分位数的条件效用 \(Q(u)\)，随机选择均值为 \(\mu\)；式(5)：\(V_N-\mu=\int_0^1[Q(u)-\mu]Nu^{N-1}du\)。两折交叉拟合预算上限，在留出折检验收益；部署只需代理分数与已定预算。
- **关键数字**：表3：尾部风险预测“预算上限在留出折有效”的 ROC AUC **0.983 [0.954,0.998]**；§4.5 正文（非独立表项）报告相对 BoN-32 的平均真实效用增量 **0.0085 [0.0019,0.0168]**，覆盖 65 个 learned cells；未报告去噪 oracle 空间的兑现比例。
- **原文自己报告的失败或局限**：尾部诊断不显著优于 rank accuracy；不能外推到池大小之外；预算上限与 rank-Soft-BoN 的差异不显著。
- **与第 2 节问题的关系**：将候选数增加、代理评分噪声和超越随机参照的真实收益明确分开。

#### G2-04 — Best-of-N TTS Evaluation

- **标识**：*Best-of-N TTS Evaluation is Confounded by ASR Family Alignment*；Taehyung Yu、Seongjae Kang；2026-07-09，v2 为 2026-08-05；ICML 2026 Workshop on Machine Learning for Audio（arXiv 页面注明接收）；**2607.08256v2**。[正文](https://arxiv.org/html/2607.08256v2)。
- **核实状态**：`读过正文`（§3–6）。
- **设定**：已训练 F5-TTS 固定，32 ODE steps；同一候选池 N=3/5/10；无新训练。
- **关键做法**：验证器看音频及已知目标文本，以 WER+CER 排序；跨 ASR 家族取平均名次或最坏名次；表3定义 \(recovery=(Single-BoN)/(Single-Oracle)\)。多个独立家族的 evaluator 审计同一音频。
- **关键数字**：表3，N=3、Whisper evaluator：distil-v3 recovery **26.0%**，w2v2-base **7.9%**；表4，N=10 rank-avg 的跨三 evaluator 平均 WER **1.61%**，基线 **1.83%**。
- **原文自己报告的失败或局限**：仅一个 TTS 主干与一个语料；模型身份与家族效应尚未拆清；未做人类 MOS 验证。
- **与第 2 节问题的关系**：它量化评估器耦合对 oracle 兑现率的影响，但表3 oracle 没有进行随机误差去噪，不能与 G2-01 的校正空间混称。

### G3：输出细化、误差反馈与残差适应

#### G3-01 — FutureLift

- **标识**：*FutureLift: Lifting Trajectory Proposals into Bidirectional Future Graphs for Motion Forecasting*；Daniel Grimm、J. Marius Zöllner；2026，**2610.22215v2**（2026-11-04）；arXiv 页面注明 WACV 2027 接收。[正文](https://arxiv.org/html/2610.22215v2)。
- **核实状态**：`读过正文`（§3–4、附录 A）；以 v2 为准。
- **设定**：proposal 主干明确冻结，按主干单独训练 refiner；AV2 K=6；40 epochs；一次固定图细化。
- **关键做法**：看候选坐标、logits、原始历史与地图，不看主干隐特征；式(2)为坐标与 logit 的加性残差。未来片段建双向图；§3.4 以 GT 做 WTA、Laplace NLL 回归与端点混合似然评分，proposal 接口停止梯度。
- **关键数字**：表1，AV2 marginal validation、QCNet 相同原始候选：minADE₆/minFDE₆ **0.729/1.304 → 0.593/1.124 m**；原文报告降幅 **18.7%/13.8%**。v2 §4.6/图3另报：原最高分模式的端点修正≥1 m 的轨迹中，**62.1%** 的 FDE 改善。
- **原文自己报告的失败或局限**：§4.7/图4：缺失机动模式不能可靠恢复，大修正可出现过大曲率；评估为开环。
- **与第 2 节问题的关系**：是已核实的冻结主干、独立监督训练、直接改坐标的强参照，并检查了同一模式的修正效果。

#### G3-02 — SRefiner

- **标识**：*SRefiner: Soft-Braid Attention for Multi-Agent Trajectory Refinement*；Liwen Xiao、Zhiyu Pan、Zhicheng Wang、Zhiguo Cao、Wei Li；ICCV 2025；**2507.04263v1**。[正文](https://arxiv.org/html/2507.04263v1)、[作者公开仓库](https://github.com/Liwen-Xiao/SRefiner)。
- **核实状态**：`读过正文`（§3–4 及补充指标）；CVF PDF 403 后改读作者 arXiv 公开版本。
- **设定**：输出后接 refiner、迭代 3 次；正文未明确声明所有实验的主干冻结策略；仓库训练入口使用预计算场景文件。不能将“后接模块”直接等同“全文证明冻结”。
- **关键做法**：看预测轨迹、当前位置/朝向和 HD 车道；以最近接近点的距离、速度、加速度构造注意力；式(19) \(Y_l=Y_{l-1}+\varphi(F_l)\)，式(20)–(22)以 joint WTA 选模式、各轮 Huber 监督。
- **关键数字**：表1，INTERACTION test，**AutoBots** 的 minJointADE/minJointFDE **0.312/1.015 → 0.271/0.906 m**；原表降幅 **13.2%/10.7%**。
- **原文自己报告的失败或局限**：§4.3/图5：超过 3 轮没有显著额外收益，却增加计算；主文未给独立失败案例章节。
- **与第 2 节问题的关系**：直接报告 AutoBots 输出细化收益，但指标是多对象联合预测，不能写成单目标 ADE/FDE。

#### G3-03 — Learning Through Retrospection

- **标识**：*Learning Through Retrospection: Improving Trajectory Prediction for Automated Driving with Error Feedback*；Steffen Hagedorn、Aron Distelzweig、Marcel Hallgarten、Alexandru P. Condurache；2025-04-18；arXiv 预印本 **2504.13785v1**，所读页面未列正式会议。[正文](https://arxiv.org/html/2504.13785)。
- **核实状态**：`读过正文`（§III–V）。
- **设定**：扩展 LAformer 并做连续 rollout 训练；未声明冻结主干。nuScenes K=5/10，Argoverse K=6；保留过去预测误差。
- **关键做法**：buffer 包含旧预测、截至当前已观测真值及误差；训练时遮掉尚未发生的真值。Ret-S 用误差自注意力，Ret-C 加当前预测交叉注意力；线性层生成坐标 offset 加回输出（§III-B，无编号公式）；监督来自真实轨迹，未独立列出损失公式。
- **关键数字**：表II，Argoverse 同为 1.6 s 历史、R=5，minADE/minFDE：LAformer **0.58/1.19 → Ret-S 0.56/1.09 m**；表I，nuScenes 同 rollout 数据 K=5：minADE **0.94 → Ret-C 0.64 m**，在最后 rollout 步评分。
- **原文自己报告的失败或局限**：§IV：大数据下增益较小；Ret-S 对异常、不稳定误差信号较难外推。
- **与第 2 节问题的关系**：提供利用已兑现历史误差估计当前修正方向的输出校正，但不是单次静态输入实验。

#### G3-04 — Event-Domain USV Residual Adaptation

- **标识**：*Event-Domain Trajectory Prediction, Adaptation, and Replanning for USV Formations Under Intermittent Communication*；Yuchen Yang、Zhenyu Yuan、Yiding Huang、Jun Wang、Zhenxia Ye、Guoyuan Tang；2026-10-26；*Journal of Marine Science and Engineering* 14(21), 2009；DOI **10.3390/jmse14212009**。[正文](https://www.mdpi.com/2077-1312/14/21/2009)。
- **核实状态**：`读过正文`（§3.2–3.3、§5.2、§5.6）。
- **设定**：离线联合训练 PINN-X/D，部署时两者冻结；只更新六维在线修正状态，单轨迹、2 s 预测。
- **关键做法**：看新收到的 leader 状态包、过去预测端点误差、名义动力学及冻结网络输出；式(33) \(a_k=[b_k^T,\dot b_k^T]^T\)，式(34)把在线力/力矩残差加到 PINN-D 输出后重新 rollout；不以当前真实未来监督在线更新。
- **关键数字**：表4，同一事件历史、100 条测试轨迹的平均 ADE/FDE **0.04227/0.07587 → 0.03475/0.05170 m**；§5.2.1 报告相对降幅 **17.78%/31.86%**。
- **原文自己报告的失败或局限**：§5.6：仅 Circle/S-bend 仿真，外扰未用实测海况标定，没有物理艇验证。
- **与第 2 节问题的关系**：证明冻结学习预测器上可用低维残差降低轨迹误差，但修正在动力学 rollout 内，不是任意坐标输出的纯后处理器。

本轮没有核实到以**沿行驶方向有符号平均误差**证明普遍“超前/滞后”偏差的新增道路轨迹论文；G3-03 的系统误差论述与 G3-01 的几何残差改善均不替代该项实证。SmartRefine、R-Pred 按 brief 不单独重复收录。

## 2. G2、G3 排序表

### G2 排序

| 排名 | 卡片 | 对第 2 节问题最有参照价值的理由 |
|---:|---|---|
| 1 | G2-01 | 唯一在本轮新增材料中同时明确做 oracle 噪声校正并报告校正空间兑现率。 |
| 2 | G2-02 | 用重复运行和不看运行的参照分离任务难度与可干预信号，并在相同预算下检查行为收益。 |
| 3 | G2-03 | 固定候选池、改变候选数，以真实效用减随机参照检验评分尾部及实际预算选择收益。 |
| 4 | G2-04 | 给出明确 recovery 分母并量化评估器耦合，但没有随机性去噪后的 oracle 分母。 |

### G3 排序

| 排名 | 卡片 | 对第 2 节问题最有参照价值的理由 |
|---:|---|---|
| 1 | G3-01 | 主干冻结与输入接口写得明确，直接预测坐标残差，并给同一候选模式的修正效果。 |
| 2 | G3-02 | 有 AutoBots 的直接数值比较，且联合细化同时利用其他对象与地图。 |
| 3 | G3-03 | 修正信号直接来自历史预测误差，但需要连续观测和 rollout 训练，冻结状态未明确。 |
| 4 | G3-04 | 冻结网络和在线残差收益均明确，领域与修正位置则是水面艇动力学预测。 |

## 3. 三句话的事实结论

1. **G1：没找到**该作者或指定同题工作的公开正文；G1-01、G1-02 无法访问，G1-03、G1-04 只核实到署名/机构相符的公开存档描述，未核实两条指定记录的 DOI 或版本关系。
2. **G2：找到**已知两篇种子之外、报告去噪后空间实际兑现比例的工作 **G2-01**，其表26 明确以校正 oracle 为分母报告 headroom capture。
3. **G3：找到**在冻结轨迹预测器上做输出残差修正并报告数字的 **G3-01**，另有冻结网络、动力学 rollout 内残差适应的 **G3-04**。

## 4. 检索日志

见同目录 `SEARCH_LOG_CL241D.json`：保留实际检索式、渠道、批次返回命中数、原文访问请求、被拒/访问失败站点、引用追踪与未收录原因；命中数不是全网总数，多检索式合并返回的结果按批次计数。
