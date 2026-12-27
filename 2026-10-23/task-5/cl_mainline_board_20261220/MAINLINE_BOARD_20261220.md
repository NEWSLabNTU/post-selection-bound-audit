# 固定输入预算下，挑对象究竟多带来多少收益？
论文主线总表 · 2026-12-20 台北 · 六机采样 14:04:31–36，241 行政状态截至 14:09:14。Tier 1，只读研究判断。下文 C、O、U 等原件路径及 SHA-256 见附录 B，冒号后为行号。除注明复算、推断外，数字均为原汇总报告值。

**今天可以写进摘要。** 在已完成的两项 WOMD 比较和一项 nuPlan 留出比较中，固定输入槽位时，同信息的一次前向修正都降低了三秒首选轨迹误差。换对象策略在此基线之上的平均优势，在 Wayformer WOMD 和 AutoBot nuPlan 留出上可与零分开。两项 WOMD 比较的增量带上端均低于各自预设幅度，留出比较仍容许达到该幅度。用异场景残差替换本窗残差后，AutoBot 仍能事后选出约四分之三的原有空间。这个对照不能估计决策时可取回的比例。〔C2:110–118,670–684,701,885–908，C6:26–33,58–65，C8:3，C24:10–15,62–64〕

|拟写论断与直接反证|现有范围与相容解释|会改变判断的观测（推断）|
|---|---|---|
|同一未来既选又评，较大事后收益也可能来自搜索。原生六路同样保留高供体比|AutoBot 两域，Wayformer 仅 nuPlan 开发有此处核到的相近现象。动作几何与真实配对信息可共存|DenseTNT 同次 H、E9 与投影。若 H 大而供体比低，删去跨实现的“主要保留”，不能反推历史能识别赢家|
|一次修正值得作为强基线。旧稿“大半”取决于分母|扣除校准后 W4/W1 复算为 92.7%、28.9%、40.0%（下表顺序）。连同校准相对原生则为 94.8%、64.9%、81.6%。后者把校准也算入了|第三模型 W4 若反向，限定为已读三格。W2 若下界超过 Δ，推翻“额外收益一贯小”的外推。若只点值达到，保留区间不确定性|
|两项 WOMD 净增量接近，构成不同|AutoBot 平均以净少损失为主，Wayformer 三颗均承担更多损失。并无架构差异检验|DenseTNT 先看 W2 与 W4，再看出手净值与正负部。若出手贡献非正而总值为正，应转向解释回退。三颗符号混合时逐颗报|
|挑哪一个对象有信息，择时仍可能贡献收益|仅 AutoBot 留出有同窗等概率参照及同窗 N6。输给均匀动作或只胜均匀而输给 N6 都会削弱此句|另一域同支持参照才能扩展。缺失时只报策略差。多换的边际价值另看 Q6 相对单次|

**不能写**“约 79% 是虚假收益”“其余 21% 可提前兑现”“WOMD 上方向都不清楚”“平均靠避错”“换对象等同于修正”“换得越多越好”或“五模型已复现”。也不能用一格跨零、另一格不跨零宣布两格有差异。原假设、修订和旧说法见 C2:725–739,892–908，C23:6–22。以下保留相反证据。

## 一　同一信息下的两条策略

三秒 Top-1 ADE 降低为正，单位 mm。S0 为原生，B 是 C 相对 S0 的收益，C 在 WOMD 为评估外折校准，在留出为开发拟合后冻结的 C-med。W3 是训练域校准相对 S0。N6 在一次原生前向上沿预测误差方向定步修正，S 用方向先验选合法替换，可弃权。固定输入槽位不保证推理次数相等，S 需要候选前向，不能按一次计。S 与 N6 从 C 分别出发，出手窗可不同。W4=N6 对 C，W1=S 对 C，W2=S 对 N6。W1=W4+W2 是同支持记账。〔C9:3–19，C2:699–701，C5:55–63〕

|正式三系统平均|B|W3|B−W3|W4 主|B+W4|W2 关键次要|W1|B+W1|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|AutoBot WOMD|6.536|6.821 甲|−0.285|15.406 甲|21.942|1.209 丁|16.615 甲|23.151|
|Wayformer WOMD|2.088|2.564 乙|−0.476|0.588 丙|2.675|1.445 丙|2.033 乙|4.121|
|AutoBot nuPlan 留出|14.264|未设|未设|2.530|16.794|3.794|6.324|20.588|

原值 C6:26–33,58–65，C8:3，C29:541–589。复算先用原精度做差再显示，点就近、带向外到 0.001。WOMD 同窗同折同支持，三颗 06/07/08 各 5,858 窗，同场景先平均再等权配对重抽。三颗不把样本数乘三，带不计重新训练变异。Δ_W 是过门颗原生平均误差的 1%。甲要求下端正且点达到 Δ，乙为正而点未达、带容许，丙为正且上端低于 Δ，丁在这里跨零且上端低于 Δ。跨零并跨 Δ 时连幅度也未定。负向若整带低于零，按该格规则报反向，缺带不能当零。〔C5:60–62，C2:673–679，C7:8–25,44，C3:11365–11371〕

|比较与 Δ|W4|W2|W1|
|---|---|---|---|
|AutoBot WOMD 3.789281，95% / AF|[13.006,17.788] / [12.512,18.209]|[−0.574,3.071] / [−0.986,3.467]|[14.385,18.889] / [13.876,19.376]|
|Wayformer WOMD 2.701848，95%|[0.203,0.962]|[0.828,2.086]|[1.245,2.831]|
|AutoBot 留出 3.185，日 / 聚类，名义 98.75%|[0.396,4.664] / [0.738,4.322]|[1.981,5.608] / [1.755,5.834]|[3.972,8.676] / [3.286,9.361]|

- AutoBot WOMD 两种带均丁，不能宣称等效或 N6 胜。B−W3 的 95% 带 [−1.036,0.470]。Wayformer 同项 [−0.825,−0.135]，训练校准点值更高。其 W2 原下端 0.8288016987，就近 0.829。W4 和 W1 不用甲专属复现句。原 WF-O C2 退出未知，首读另有成功回执。〔C6:28–32，C8:3，C7:25,56〕
- 留出 243 车日各一录制，4,817 窗含 4,081 可替换，沿用日权与系统均值。两主比较均超过零，双带都含 Δ，只有 W2 点超过 Δ。W4 第一系统、W2 第三系统双带含零。日与聚类是名义带，不作校准后置信保证。开发 N6 六选一，W4 5.118、W1 7.620，差 2.502，不能据开发与留出差估泛化衰减。〔C24:10–15,25–29，C23:55〕
- 反例涉及指标。留出 minADE@6 的 W4 为 −2.071，概率加权 ADE 的 W2 为 −0.894。补充表 56 个合并端点用了逐系统端点平均，全部弃用，登记主表另算。Wayformer WOMD 原生到 S 的 minADE6 从 114.138 升至 114.488。〔C24:62–64，C7:52〕

## 二　事后上界的可解释范围

对既定菜单和评分 J，原生可保留，H=max(0,maxᵢ(J₀−Jᵢ))。空菜单记零，主分母含全部合格窗，可替换条件均值另列。删除全集与可替换窗删除、换位、原生六路择优分别计算。若动作后再连续修正，原菜单 H 未必约束它。供体对照换用匹配异场景误差后重新取最大，ρ 比较平均 H，不能当作本窗赢家迁移。即使历史能完美辨明哪一侧更好，对称的左右菜单换供体后最大值也可不变（推断反例）。〔C5:55,63,70–75，C2:110–118〕

|格|事后与供体|方向、噪声与迁移证据|
|---|---|---|
|AutoBot WOMD|换位 ρ 0.791053，原生六路 0.793298，逐颗比值平均。换位旋转/符号 0.138/0.693|L 0.893。等搜索量 0.1 m 平移至多取平均空间 1/5，同颗最优动作扰动后保留至少 80% 超额，依名义界和场景独立假设。不能推成跨颗迁移〔C29:3–161，C2:680–681,701–704,904〕|
|AutoBot nuPlan|开发 H 63.9，换位/删除 0.776/0.789，真实配对差 14.3。留出换位/原生 0.771/0.840|开发 L 0.922/0.919/0.913，留出 0.916 仅描述，S2 所需登记修订未做。留出 V′ 1.258 两带对零不一致，V″ 0.374 双带含零〔C2:17–25,904–908，C24:55–64〕|
|Wayformer nuPlan 开发|日等权 H 换位 53.754、删除 36.097。ρ 逐颗比均值 0.712/0.713，均值之比 0.709/0.710|探索，不能填留出。开发与留出其余控制未在 C2:755–764、W:5–21 查到正式合并值|
|Wayformer WOMD|首读 C8:3 未列 H、ρ|零幅见下，不代替等量搜索或迁移。D_A 也未交|
|DenseTNT、NDPNet WOMD|S6、S5 各自 E9、K4 待读|同颗扰动 R、跨颗 T 与扰动 T′ 需固定来源动作、各自目标分母。无噪声 T1 与后续读数分开〔C5:71–76,101–106，C22:56–60〕|
|MTR 两域|WOMD H、12a 待科学采信，nuPlan 未查到正式汇总|F/C 不是噪声迁移，训练也不提供控制量〔C23:108–110,135，C16:16–28,39〕|

投影检查按整条最佳模态，e 为原误差、δ 为动作位移，g 为负单位误差方向与 δ 内积的时间平均（转 mm）。由范数凸性及余项界得 g−B曲率 ≤ 收益 ≤ g，余项逐帧取 ‖δ‖²/(2‖e‖) 与 2‖δ‖ 较小者，零误差取后者且单位方向置零。g<0 可排除改善，g>0 未必改善。全删除总体与首选变体分开。此处 g 用未来，不能直接当选择器。未在上述汇总找到的 H 绝对值、原生 H、同量噪声与跨颗比均留缺。〔C5:74，C2:726,732〕

## 三　策略胜在哪里

记 X=L(C)−L(S)，Y=L(C)−L(N6)，D=X−Y。先逐窗拆，正负部均取非负幅度。a=E[X⁺−Y⁺]，b=E[Y⁻−X⁻]，W2=a+b。下列毛收益与代价为两项差各自的正部和负部均值。R=E[X−max(Y,0)] 让对手事后在 C 与 N6 间选择，不能把 R<0 解释为可部署的回退已胜。〔C9:3–19，G:2–5，C8:3，C7:29–40〕

|WOMD|多改善 毛得−代价|少损失 毛得−代价|R|逐颗反证|
|---|---|---|---:|---|
|AutoBot|16.057−15.859≈0.198|11.762−10.751≈1.011|−18.182|07 总差 −0.070，08 少损失 −0.247，均值不代表每颗|
|Wayformer|4.529−1.605≈2.924|1.811−3.290≈−1.479|−2.146|06/07/08 少损失 −0.168/−1.607/−2.663，均多改善也多损失|

A 只记真实合法替换，非空弃权与空菜单均为 0。D_A=E[AD]，D_off=W2−D_A，T_off=E[(1−A)·abs(D)]，全体分母。弃权 X=0，错过改善 u=(T_off−D_off)/2，避免损失 v=(T_off+D_off)/2。由此复算：

- **AutoBot WOMD** 出手 +1.140733，描述带 [−0.608,2.953]，未出手 +0.067885，绝对量 0.877513，u=0.404814，v=0.472699。出手内 a+u=0.602526、b−v=0.538207，故全体“少损失居多”并不描述出手部分。首版 u/v 反标，采用 02。〔C10:3–10，A:47–50，C30:57–71〕
- **AutoBot 留出** 出手 +3.465，日 [1.700,5.230]、聚类 [1.374,5.556]，未出手 +0.329。T_off 未查到，不能拆毛量。相同出手窗内 S 比合法替换均匀平均 A-S 好 7.076，零在双带下方。复算以 C 为共同回退，S、同窗 N6、同窗均匀分别为 6.324、6.324−3.465=2.859、6.324−7.076=−0.752。因此均匀动作本身弱于同窗 N6 约 3.611（无新带）。支持动作排序有用，不能把 7.076 当作超越 N6 的幅度，也未单独识别换入者、换出者和响应方向。相同干预次数下 S 对难度挑窗系统级/录制内 +1.989/+1.608，分配差 +0.381 双带含零。开发供体位移重调参数后仍得 4.381，自己菜单另得 3.239，仅探索。〔C24:33–36,45,55，A:51–54，C3:11300,11416–11419，C2:910–918〕
- **Wayformer WOMD** 每颗空菜单 2,611，出手 1,015/1,446/965。复算 3,426/(3×5,858)=19.49%，对非空为 35.17%。D_A 仅代数界 [−0.366,3.051]，T_off 缺测，两格 WOMD 未在 C6–8、A:43–62 查到同窗 A-S 可比值。不能靠出手率补。〔C7:44–50，A:55–62〕

时间顺序影响证据等级。正负部对 AutoBot 为看数后追加，Wayformer 在已见 AutoBot 后、见本模型前写定。D_A/T_off 新分析已见两模型三格，第三模型前提出，均不追认为原登记，不拼边际带。〔C3:11296–11300,11416–11423，C11:44–59〕

## 四　五模型八格与六个专题

### ① AutoBot WOMD 单次与多对象
单次用第一节，不重读。至多 k 步贪心、实际前向，不能推全组合最优。下列为 O16:32–34,43–44,50–52，C12:5–9，C23:31–43。PC 已可列报，0 GPU，无待算工时。

|k|相对 N6 点及 A95 / AF|相对单次 S 点及 A95 / AF|H_k/H₁|
|---|---|---|---:|
|2|1.671 [−0.201,3.618] / [−0.659,4.054]|0.462 [−0.522,1.428] / [−0.735,1.643]|1.12|
|3|1.984 [0.018,4.022] / [−0.440,4.513]|0.775 [−0.480,2.020] / [−0.776,2.282]|1.18|
|5|1.560 [−0.575,3.708] / [−1.004,4.232]|0.351 [−1.231,1.917] / [−1.583,2.285]|1.25|

主判未定。k=3 的 A95 下端略正，AF 跨零。事后空间随 k 增，决策点值不单调，六条相对单次带均含零。原判不扩模型。

### ② AutoBot nuPlan 单次与多对象
开发与留出单次见一、三。**下一观测为原留出端 Q6**，对 k=2、3、5 各报 S_k 对 N6 与对 S，三档均缺正式值。前者同 k 双甲才阳性，六上端均严格低于 Δ 才阴性，其余未定。按主比较决定扩模型，后者只描述额外价值。复算若主点恰为 3.185，相对单次仍约 −0.609，因此阳性与多换有害的点估计可以共存。历史建议 C12:9 已由 C13:6–9、C25:9–15 处置。

HP07 a05 已关，H→U 同真值点差上界依次对 N6 为 0.00329/0.00385/0.01414，对 S 为 0.00333/0.00389/0.01418。H→O 对 N6 为零。没有重估带。一次追加条件已批，原端、CL253、外置计次收货，安装不等于预记或开件。14:09 仍未见 formal 目录，未查到更新计次或收货。241 GPU0 资源合格且身份/历史复现通过即可接，旧估起后 2–3 h，真实峰值与验收时间未知。〔C14:1–14，C15:2–11，C16:32–33,39，C23:61，L:86–95〕

### ③ DenseTNT WOMD
**最能改变摘要的是第三模型正式 W4、W2 与 Δ 的相对位置，同看 H/E9 和出手分解。** 若 W2 甲但带跨 Δ，只能说达到点值条件。若 W4 弱而 W2 强，必须把一次修正的经验优势限定在先前格子。若两项均弱，先看原生对 CV 资格与正控分辨力。该模型检验 UniTraj 之外的模型实现，数据适配独立性未证。〔C2:290,300,727,739，C5:55–76〕

统一 B 已取代旧 133 主源方案，06 原批外层失败、07 中断补窗、08 双盘分窗保留。三颗账与回读已核。当前位置是科研（11）收 241 CPU 的 107 组 K6，核植入、打乱、独算、故障及双向 CV。11 个完成标记不等于通过。E8、K6 采信及 T1 权限合并申请 r3 未签，118 与 241 原端交接后才可读。合成九布局一致不能替代 E9 和全预算策略。〔C3:11360–11364,11422,11426，C16:9–12，C28:1–10，L:94–95〕

### ④ NDPNet WOMD
下一观测为原端无噪声 T1 的 S5 独立结果。243 原三颗，241 入账各 5,858 窗、筛前可替换 3,247。先核本模型 K6 采信及 T1 授权，C5:76,101–106、C21:69、C16:37–39 未查到新放行或完成时刻。PC/241 CPU 准备可独立推进，0 GPU，缺本模型单组实测，不套 DenseTNT 时间。

N1 08 同窗 12 行换首选均原分并列，R 未过。N2 06 十行只有两行并列，八行严格领先，V 未过。60 帧峰 4.954807、评分前 30 帧 0.743734 mm。十窗四对 57,204 次严格复放全同，仍与两套旧首选差 3/7 行。九窗占距离和 99.46%，同菜单下 H 变化均值界约 0.201 mm，不能据此约束赢家切换后的迁移比或断言收益集中。N2 07/08 缺测。原判保留，噪声暂停，不能以复放覆盖原反例，也不能直接否决独立无噪声问题。〔C23:75–79，C3:11428，C16:37–38，C22:48–60〕

### ⑤ Wayformer nuPlan 留出 7b
下一观测是冻结两策略的留出日/聚类带。开发 40 天、146 段、2,915 窗，Δ=2.4881979157507845。若增量双带为正，可把留出正向结果扩至第二架构。双带冲突只报位置。未获正式留出值，专项见五。〔C2:407,755–762，W:5–21〕

### ⑥ MTR WOMD
下一步为 241 的 06 与 139 的 07 原端各三例定位，先验证两臂逐字节复现，再判断首处差异。F 保持主账，C 固定 F 的选择与拟合做敏感性。若改变方向或 Δ 判读，结论须注明批摆放依赖。07B 仅核收，原 C 退出 1、末态未知，335/336 映射相同不足以排除影响。08 已在 139 无标签生产，授权保留科学锁。训练校正另在 241，06 预测约 82 分钟、配对 13:50:30 已始，未见关闭，不能拿预测时长估配对。〔C17:3–7，C18:2，C16:16–28，C23:108，L:33–42,86–92〕

### 其余两格
- **Wayformer WOMD** 已正式首读，见一、三。以当前覆盖为界，下一项能改写机制判断的是有独立依据的同窗动作参照。旧汇总缺失，不重开、不占卡。跨域检验走⑤。〔C7:44–57，A:55–62，C21:73〕
- **MTR nuPlan** 06 开发账、证书与零幅已收，07 有第 40 轮末记录，08 a0002 在 142 GPU1 从头训练。原端下一步收 08 完整训练终态，再谈同口径开发与留出比较。未查到正式留出效应或足够连续的步速，训练不能支持跨域主句。〔C23:135,153,410，C22:64，C16:39，U10:1–3，L:2–14〕

## 五　7b 专项　哪些代码真的跑过

**有效路线**由 U7:3–7、U8:3–6、U9:3–6、U10:2–3 决定。W:5–21 与 U25:19–40 显示路线尚未落实到同一套可运行绑定。旧表 C23:178–328 对应 host142r2，不能用其“共同代码全同”或 GPU1 排程描述新候选。

1. **241 开发盲拟合。** 旧 blindfit_launch → launch241.py 校验并独占预约 → supervisor → worker 预记用途后读取。CL1273 实际 06 全量替身、07/08 载入，合计 1,516.490 秒，未覆盖真实解锁。旧 CPU 包已废止留档。现主管隐卡，子进程按绑定给 P_diff 使用 GPU0，与 AutoBot 对齐。12/20 两遍替身 901.413/900.526 秒、采样峰 768 MiB，交接字节同，第二段 56 字段相同，第四段权重差最大 0.000097275，1,915 窗分档未变。三颗 B 均 UNBOUND。唯一近期动作是原签发及复核端更新解锁、realbind 与关联凭据。每次启动保留 7,449 MiB 条件，替身用时不能推正式时长。〔O84:1–60，O86:249–273，C23:186–191，W:13–17〕
2. **241 构建与应用，142 前向。** 独立第 13 项须点名既有转换场景，构建历史缓存、与 AutoBot 核键及 30 位掩码，只送无标签缓存，回账后在 241 套用和唯一连接。U27:95–111,133–170 仍把流程绑定 arm-a100，U26:5,33–37,87 固定物理卡 1。新目标为 GPU0 MIG，现场 7g.40gb，逻辑 cuda:0 不能证明分区身份。未查到独立许可、真实跨机交接或 7b 成功前向。〔W:9–10,21，L:2–10〕
3. **真实覆盖。** 142 开发 GPU0 MIG 三颗各 2,915 窗、2,563,170 动作，正式 F 约 5,024/6,115/15,332 秒。开发固定置换失败记录保留，允许外层凭特定条件另开正式阶段。候选走 phase → forward142 → control04.run04 → write_packing → 回读。附录 A 本轮重比开发包和 TREE 的 20 个文件及 30 个绑定源。新 phase 1–181、forward142 1–154、control04 1–247 均非开发同名实跑。prechecks 82–84 新锁顺序，production_ledger_r6 17–24、31–34 在 full 读 04 并核协议。control04 183–202 同步位置与输入后核首选不变和 ≤1 mm，异常记录后抛出。开发旧 hold 路不能证明这条分支成功。没有逐行探针，零 diff 不等于异常路径执行过。〔C23:199–203,298–301，U26:12–29,32–88,92–154，U27:60–81,137–181，附录 A 的 T19,27,29〕
4. **失败边界。** O33:345 “批准、受保护构建与键／掩码核验、无标签前向与账本、各分数／动作／参照／切点／供体图及摘要、封存、唯一接标签。” O165:343 “标签连接前有故障则停下记录，只修不涉及标签的构建故障，并在同一台机器上整份重建，不局部修补；连接后不得通过重建改变总体，如实报告故障。” O33:349 同向。U27:95–105,137–181 先拒已有 access/stop/done，锁后复核前序，再独占写 access，随后置 STARTED、导入执行，成功才有 PASS。故写入后失败的当次不能原地补成成功。访问前拒绝、留下 access 却无终态、唯一连接后故障分列。未找到前向故障永久作废整颗或自动耗掉接标签次数的条款。
5. **一次隔离演练方案，未执行。** 仅在另获准、分机绑定具备且 MIG 可用后，把上述候选复制到两端无生产权限的草稿根。假许可和合成名单独立摘要，锁、access、缓存、控制、日志、回执全部隔离。CPU 用合成历史验证重复、缺键、多键、掩码位错、摘要错、越界路径、前序缺失与锁冲突，真实转换用桩并明确留缺。GPU 用 101 合成窗（L=1–4 各 25 加空菜单一窗），三颗串行，验满批尾批、设备错绑、重复失败、仅置换失败、同步失败、原权重不变、写账和重开校验。各用例独立目录，在 access 前后、首片、COMPLETE 和 done 同步时模拟中断。无终态或冲突即隔离留证，核下游拒收，不补片。对照调用顺序、命中行和未测分支。开发三颗总时按窗缩放 26,471×101/2,915≈15.3 分，加固定控制、载入回读，旧约 30 分仅为正常 GPU 路径代理。新增 04、负例与两端交接工时未查到。〔C23:308–314，W:9–17〕

## 六　数值条件与反例

历史来源按 C23:118–165 的逐数环境核查及其原路径索引，变化以 C3、C16、W 为准。T11/T8 分别指 Torch 2.11.0/2.8.0 +cu128，N 为 NumPy。F128 窗内最多 128，尾批实长，C1 逐动作。B、W4 的 C 与 N6 共用原生前向，W2/W1 的 S 同账仍可能异批异位。W3 来自另拟合，B−W3 是校准比较。供体及分解复用相应动作来源。未列的实载版本、确定性开关、训练拟合与评分进程、精确尾批位置在上述环境记录及各格报告未查到，不认定全链同构。底噪均为 mm，按 06/07/08，不从坐标峰值反推策略误差。

|数字来源|构建、同源及差异|底噪和反例|
|---|---|---|
|AutoBot WOMD 单次/多次|241 GPU 0/0/1，highest、确定性开 F128，正式 Torch 未查到。复放 1/0/0 T11 N2.2.6。组合 GPU0 ≤128，08 换卡且新批|V 每颗 2,427,836 动作全同。R 坐标峰 0.294/0.114/0.130，首选不变。组合抽查峰 0.122〔C23:124–125,145〕|
|AutoBot nuPlan|241 开发 T11 highest 128，07 换卡抽查。留出 GPU0 highest 128，CUBLAS :4096:8，CPU 套用，原 Torch 未查到。Q6 复用历史非新摆放|开发 07 二十行相同，单次留出全量底噪未查到，多次另见 HP07 界〔C23:126–128,146，C15:5〕|
|Wayformer WOMD|241 T11 float32/highest F128，reference N2.2.6，证书单行异摆放|R 前30帧峰 0.015259/0.011444/0.015259，06/07 V 逐位同，08 仅据回执〔C23:134,152〕|
|Wayformer nuPlan|142 开发 MIG T11 float32/highest F128 对 C1。241 旧拟合 T11 N2.2.6 转双精度，现 P_diff 改 GPU，留出实载未知|06 改批百窗峰 0.007641，07/08 全账六路峰 0.467815/0.144232，各四次首选翻转。跨机 31 窗不能外推〔C23:131–132,150–151，W:13–17〕|
|DenseTNT WOMD|133 T8 N1.26.4 与 118 T11 N2.2.6 异构，float32 单行。切统一 B 后不混 133 分母。241 合成供给转双精度不证明正式实载|118 V 不含 O 各 3,150,786 动作逐位同。跨机超 1 mm 为 5,071/5,794/11,416，首选变化零〔C23:129,147，C16:9–11〕|
|NDPNet WOMD|243 GPU0 一动作一图，原 PID 版本未知。复放 T8 N1.21.5 highest，确定性与 benchmark 关|八窗首选稳定未覆盖全量反例，见④〔C23:130,148–149，C3:11428〕|
|MTR WOMD|旧 T11 medium F128 对 C1，06 后段及 08 后段跨 133。新 06 为 241 T11 N2.2.6 float32 highest，TF32 关、确定性开。07/08 139，版本不由 06 推定|旧合计首选变 4,738。新 06/07 各 3,150,786 动作，超 1 mm 首选 12/16、六路按位 125/152、64 同号 1615/1442，其中没换序 1614/1442。首选换号 3/5。漂移无法仅由换序解释〔C23:133,159–165，C16:18–26〕|
|MTR nuPlan|06 在 118 GPU1，正式与单行异摆放，证书 highest，确定性关。142 训练非对比臂|06 同摆放跨卡 18,832 动作一致，V 2,563,170 行同，R 峰 0.048 首选不变〔C23:135,153〕|

## 七　六机时间线与关键依赖

[现场命令与返回](live.txt) L:1–68 为同轮快照，L:69,85–95 为 241 行政标记和时间复查（以末次 bash 为准，第一次默认壳未展开花括号，第二次尾行 CR 报错）。139、243 机钟比桌面约慢 223、209 秒，其余约一秒内。下表是依赖推断，不是资源预约。未查到期限的外部进程不预测释放。

|主机 GPU|台北采样时已用 MiB / 利用率|从采样到下一步|
|---|---|---|
|142 0|14:04:32，1 / MIG 不报|无计算 PID，7g.40gb。留给⑤符合新绑定与许可后的前向，当前卡空不能代替凭据。三颗开发墙钟合计 7.35 h，仅为开发规模参照|
|142 1|22,991 / 74%|MTR nuPlan 08 训练 → 原端收终态。无可靠完成时刻，⑤已改 MIG|
|241 0|14:04:33，3,522 / 0%，Carla、component_node|可见仅此卡，旧 GPU1 未枚举。余 28,628，低于 MTR 下一颗要求 32,000。可容纳 Q6 显存门但仍看主存。满足各自条件时接②、⑥校正或⑤拟合，不能由利用率推出可并行|
|133 0|14:04:33，36 / 0%|未见计算进程。③统一 B 后不回切，⑥原机定位不移卡，未查到可直接接的已批任务|
|139 0|14:04:34，6,688 / 96%|PID 4022135 已在 08 formal produce，取代 C16:27 等待状态。机钟 13:38:50 启动，按 07 至末检 82 h 17 m 类推约 23 日 00:00，120 h 预算到 25 日约 13:43。另待 07 同机定位，未查到可共卡实测或验收 ETA〔C19:27–33〕|
|243 0|14:04:35，17,034 / 86%|python、Carla，未证归属。④十窗已收，不据此安排重跑|
|118 0|14:04:35，5,137 / 100%|python 119676，任务归属未查到。③后续原端交接不依赖占满此卡|
|118 1|4,066 / 100%|python 109761，归属与结束未知。同上，不能把两卡算作 K6 进度|

**关键路径（推断）** 241 只有约 62.1 GiB 原始 MemAvailable，不能直接当可分配净额。C20:79–82 上次扣承诺后 22.81 或 14.81 GiB，非当前净值。Q6 需净 24 GiB 与 8,192 MiB，卡有余也不能推定已满足。原端按实际交班接续，无须等整卡。〔C15:8，C16:33，L:15–26,86–95〕

③ K6 首标 10:43:34，第 11 标 14:08:21，10 个间隔平均约 1,229 s。若余 96 组同速，约 21 日 22:54 算完，预算参照 22 日 09:51。验收、签发、118↔241 交接另计。若立即衔接，T1 训练代理 12–16 h，约 22 日 11 时至 23 日 02 时才走完该部分，扫描、评分、收货后方可引用。48 h 只是 T1 拟议上限。K6 失败先限制分辨力解释，不能给模型记零。〔C16:9–12，C28:7–10，L:94–95〕

**辅助状态**　场景复杂度分组已探索，留出未查到新结果。CL417 两对已结、方向解释保留。跨机 31 窗完成。开发供体位移 E7 已有，重复提案撤回。MTR 旧噪声末段未并入。〔C23:412–418，C2:910–918〕

**覆盖声明**　依 C1:1–41 与 H r2。离线台账 C3 查 11296–11301、11356–11372、11416–11430 及相关检索，C4:5–8 另记追加到 11,533 段，未核云端最新全文。采用后续原签与获准汇总，不把交接或申请当审批。未查到第六架构，按 C2:290,300,739 的五模型八格。未重估逐窗带，未接触受限研究材料，未运行演练或改变任务。

## 附录 A　7b 逐文件字节复核
T 为 TREE.tsv 行号。开发取 CL788 包内对应成员，候选取 T 指向的本机源码。SHA 相同仅列一次。difflib.SequenceMatcher 按保留行尾的字节行比较，列开发删除范围 → 候选新增范围，∅ 表示该侧空。新文件全段均无同名开发实跑覆盖。

|T·文件|开发 SHA-256|候选 SHA-256|差异行|
|---|---|---|---|
|5 build142.py|无|88a3635d54fb426105d36ed4e039c74411d6ec3e73f0d013c32f1fc9f2217c13|∅→1–177|
|6 census.py|无|234fa360f038d179edc3db52f9e777ad5d40bfa3bb1b17ebd4fcbd508ed58635|∅→1–117|
|19 control04.py|无|a0634055767746c77481681c0c78d0423182408c922e30b84eeb92f49b32de00|∅→1–247|
|20 controls_r5.py|28b88390b3124c6d7364645d694321f2768764fadba247da333160481e120f82|同左|0|
|21 convert142.py|无|3acd0b6b3c2bc6da725ff67bcdcfa6c32eafbbc79b3605f1a74821fe64337897|∅→1–126|
|23 forward142.py|无|d7cef10ff90a03ba3bd946443bac80d4abbf0e7a471ef73d4287e2718e7ed588|∅→1–154|
|25 model.py|1cb19a6ab1dd9751afba41fe1bb0b462a1ffe84c9dfca4458b0a1e2967dc2ab7|同左|0|
|26 phase.py|无|328448bc0e5207b8d452eb0741169d2a391376a1fb2d58241e9dfa55aef7fef2|∅→1–181|
|27 prechecks_r2.py|13b88bf6c610f2247997552a8a518219338ae4e9d10534d3415889388e05f5fc|0bc38cc31031cedbf022877aef6c75b86c547c30e037488f3d2e353391b4262e|∅→82–84|
|28 production_ledger_r3.py|cb85c04489580020ed126d394621ccf44ec790d2840f1192822aab9d6e8ed7a6|同左|0|
|29 production_ledger_r6.py|dcfb0157d67b7987fcac7b2269bc6ea279c29220bff9163b76a737eb34e627d9|ce199539c6a878fa39735cd7f9a83eb405c010e10d061b72fa3b9d05d30bd11b|11→11，17→17–24，24→31–34|
|30 project_r2.py|a9acbaafcb6ff716f1a30e249df312608f829e6e964702b0a14affcb278a3b07|同左|0|
|31 r6_scope.py|f72a9229877913fbf15e6ec65cd66740110c74029c1c4df5d38ffce49071a5f7|同左|0|
|33 run_stage_b_r6.py|0f8bad32627c135db93ebe506845e7314b4e10238e5aace9673aa305cdf4ecd4|e28d62395e0fa0dde770c3ed5d44fa35e03138eb6b4d11ff9eada5dcac00de02|∅→97–103，116→∅，118→124–128，126→136|
|35 wfledger/__init__.py|1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782|同左|0|
|36 wfledger/adapter.py|21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a|同左|0|
|37 wfledger/history.py|14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f|同左|0|
|38 wfledger/ledger.py|8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a|同左|0|
|39 wfledger/preflight.py|bf9ff5ca60316a7da9fd128f114f93cc04af7e3c44f76e0223078ab32c49a3a2|同左|0|
|40 wfledger/storage.py|3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65|同左|0|
|职责对照 run_full_ledger02.py → phase.py|af9c4aa2d19e32ee067dc50833e553f60f18f8bcfed8510a089c15e898da9b6a|328448bc0e5207b8d452eb0741169d2a391376a1fb2d58241e9dfa55aef7fef2|1→1–9，3–12→11–78，15–36→81–84，39–40→87–89，43–233→92–165，235–367→167–181|
|职责对照 run_stage_b_r6.py → forward142.py|0f8bad32627c135db93ebe506845e7314b4e10238e5aace9673aa305cdf4ecd4|d7cef10ff90a03ba3bd946443bac80d4abbf0e7a471ef73d4287e2718e7ed588|1–2→1–2，4–6→4–10，8–18→12–30，20–21→32–124，24–151→127–154|

下列模型、配置及启动文件按开发实机历史核对 C23 L245–278 与候选引用的三颗启动记录 O121–123 L78–96、148–162 复核。仅比本地源与三份记录内摘要，未复读远端源码。

|文件|本机 SHA-256|与三绑定差异|
|---|---|---|
|O124 \unitraj\configs\config.yaml|d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b|0|
|O125 \unitraj\configs\method\wayformer.yaml|eecbb0074d3f350124cc1a65ef099a9e240811d51b2cde0ca6538dd49d214392|0|
|O126 \unitraj\datasets\__init__.py|0e80f3215659857ea89608bbacfd5a1917e890d8a0bd28997efea3eaac065485|0|
|O127 \unitraj\datasets\base_dataset.py|c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3|0|
|O128 \unitraj\datasets\common_utils.py|f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a|0|
|O129 \unitraj\datasets\types.py|ba69838632f0068e486619a5f692c7cf04c2ae57b5d4d17261163fed2a36d850|0|
|O130 \unitraj\datasets\wayformer_dataset.py|d2bb739f1d9f9a3cb99b9590639816bc785ce0f294eb5e41ab52c192a7a34490|0|
|O131 \unitraj\models\__init__.py|b9f44e55ab7cf669c2e82d8c6d28092249593f34503b45c56cb9b4eeacb7e120|0|
|O132 \unitraj\models\base_model\__init__.py|e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855|0|
|O133 \unitraj\models\base_model\base_model.py|86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65|0|
|O134 \unitraj\models\wayformer\__init__.py|e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855|0|
|O135 \unitraj\train.py|0deb418f88847c1cddd04e630124f66c94b258787a1009842f6a2ff8d2fa03e3|0|
|O136 \unitraj\utils\__init__.py|e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855|0|
|O137 \unitraj\utils\utils.py|a1e36373ad8509ecbf40999323375c9ecc7017962d60b7f7fd197a3d0ad0523a|0|
|O138 \unitraj\utils\visualization.py|55b79348239c39584f79ebde3be220ab4757c659ffe7ec919da517e94c97fe80|0|
|O139 entry\entry_budget.py|98c38758bfe7d89b1011e315d9ae58feb5eb9b10c823a6e8048a72b4bac19219|0|
|O140 entry\entry_checkpoint.py|c9ab6d4a26f023afb3ddd7f59bc6f078eb9613efb12c69ed9aea8e1036bfe400|0|
|O141 entry\entry_config.py|2a4229aaecd4ea45e589da8f7dfd71723144dd6d1a1c659b8aa6b68c54d61835|0|
|O142 entry\entry_determinism.py|54e99293bec350ea6803cebbb2dce0008cc7d7240e23239bfea3c4c5a93eae4f|0|
|O143 entry\entry_env.py|9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9|0|
|O144 entry\entry_launcher.py|efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884|0|
|O145 entry\entry_ledger.py|829c778746aaa1b54842d6d4d29cb3165316c2b8a4ba81778ccd553c57c52988|0|
|O146 entry\entry_lr_adapter.py|eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0|0|
|O147 entry\entry_samples.py|3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd|0|
|O148 entry\entry_stop.py|6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9|0|
|O149 entry\entry_verification.py|69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be|0|
|O150 entry\lineage_check.py|0143da89810f0b29b5606c746b82535e88f6ce921056fe651281869ba1f9c7b0|0|
|O118 entry\train_entry.py|84f288925bb5565264219f56bbede594c452479e16afd097768961cbc20a8955|0|
|O119 \unitraj\models\wayformer\wayformer.py|98c0ea8b7ce3e047e4cc6bfe225947e2e435fa9a3dbc4886e03eb0cdaf46f873|0|
|O120 \unitraj\models\wayformer\wayformer_utils.py|c77e50ce7bda331ba3182fad81bd94d1488426a10adea5110db844508d41f369|0|

## 附录 B　证据定位
编号后为原件行号。路径相对 T5，摘要为本次本机文件 SHA-256。O 为早期代码与冻结，U 为 CL1330 引用，C 为交接索引。

~~~text
H cl_mainline_restart_20261220\HANDOFF_MAINLINE_II_20261220_r2.md 923507d751c483e7d133109665de3c39046440a1716279e6744316455a4dd543
W wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\REPORT_CL1330_WF.md 6524905b1b3f1632fab3f44c9e3cdaca817c10beb0e400267ab58f8c6f97aee4
F cl788_wayformer_ledger_stage_b\records\full02_r6_package\CL788_FULL02_R6.tar 6934865bbc312877016188100590bf1b928591e6e5b2bfd2e211f690f6c2ee71
L cl_mainline_board_20261220\live.txt 104666a720ddf6457c9dc1a91db4621589c3817d9512b19d250ad71206a7295b
G cl1324_keyan10\AUTOBOT_SWINGS.tsv 9731577c2ba3efc9c657434a9c701f193036e2a018501a8a8e9306a807cf968f
A cl1329_keyan11\REPLY_SUPP_W2_KEYAN11_20261218_r3.md 5b16365a17da7450d7e3bd85cb9d95af502fa67fd62541bebe3d613abd908c4e
C1 cl_mainline_restart_20261220\SCOPE_USER.txt 2c06f92209fb98260cdfc9effbd7873cd5339ba5d48039fbc3d895203e183c83
C2 cl1303_keyan10_mainlines\work\MEMO.md 606c504a07ba05349765eea248754a378bedf10941e30e835cea3ba094e05631
C3 cl_mainline_claude_takeover_20261219\backfill\LEDGER_SNAPSHOT_AFTER_20261219.txt 3d59cc4cd449d9821566af32f3b065f4b3bf18722a1490efcb89fdbdc647e685
C4 cl_mainline_claude_takeover_20261219\backfill\LEDGER_RECORD_F_20261219.md 910e48a089c8c87248c8394fd252033e727291d41a0d44cd8043c99cccad776f
C5 cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C6 cl1324_keyan10\AUTOBOT_MAIN.tsv 748e54c6f6055651ea37b327bb23aab696728bb72f7d14184796404aabe4e090
C7 cl_mainline_next_after1328_20261218\WAYFORMER_WOMD_FIRST_READ.md 5f42b7040c21f25bc80d2d760c801eabd0b330f185c0b79b3f25084a6d3d8761
C8 cl_mainline_next_after1328_20261218\WF_SUMMARY_ONLY.txt 75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964
C9 cl1320_keyan10\OWNER_SECTION2.txt bc4287382f3e7898c9f6e4d49e2da2e252a6a69cfc48f4c4db175ee67704b191
C10 cl1329_keyan11\arm_toff\TOFF_READ_02.txt f56c9f8e1f70df34fae34f3483e76f9d9c91302c95933c9142d16efe20ad13c6
C11 cl_mainline_next_keyan11_active_20261218\NEXT_KEYAN11_DA_TOFF_r2.md d6520e8cd7fa22d976a62c8cb487c05d0938c106f10afe140f6beeb476be923d
C12 cl1220_multiobj_readiness_and_deployment\CL1183_LEDGER_READBACK.txt 6982c85666e568f57c1c735a6bc13cfac8343da3ef6de68a5b99cf53ee567504
C13 cl1225_owner_q6_and_boundary\OWNER_CL1225_Q6_DESIGN.txt b5c56d16be87a1c5fbfb9d507a7acf02615dbeead66c4c5cb5f0205c6bdb40e5
C14 cl1329_keyan11\hp07\a05\BOUNDS_HP07_A05_20261220.md 9310531b133a128c210310bdaad50faa32a896d65c3417ebb7bbe44b40741b07
C15 cl1330_keyan10\q6\OWNER.txt 8079d68a47705d4365c414698f3e7bccb759d29dc5a5a894ecebbeb8b3132069
C16 cl1330_keyan10\REPORT_CL1330_r3.md 8bfefe697465b70ceb03d7c4b09f0c86affa2771a1b3bd726529097250ac10fb
C17 cl1330_keyan10\mt\DECISION_07B.md bcf60b8d5267fbecc1e827bd77a0efb3be20aa56b34899babf87ca6ff882bcfb
C18 cl1330_keyan10\mt\OWNER08P_r2.txt aa92fa53a925f9004a6444774b55f39bfffd2c353cf2297bee7cb3cddd2782b2
C19 cl_mainline_check_1330_20261220_1225\FOLLOW_t_139.txt df989fc1e2b541ef8820bb082e7020f253798bcd2352fd2df954b4212774f9ca
C20 cl_mainline_check_1330_20261220_1225\FOLLOW_t_241.txt 027ef50508de88b34dbad52e8f2e27ed21a4780e004d638c98c93b7ca25bf572
C21 cl_mainline_next_keyan10_return_20261220\NEXT_KEYAN10_RETURN_20261220.md a2e5ba87b1d64e06d318c71819bf4aad2cc6199f7e196aa75bff052723be9aba
C22 cl_mainline_review_handback_20261220\REVIEW_MAINLINE_20261220.md 6ef53e7155458f7a83d5388dc36459b58cf6288b5c9b8448cdd340aeade068b1
C23 cl_mainline_board_20261215\MAINLINE_BOARD_20261215_r2.md c3e166f65a6f26a6ad73b55e95e1f0c5dfce6b8f64927e8f6177abe5d14defed
C24 cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md f21c2c8a0cba7a06b8de57dfd7c4e2027c9ad9c98bf40f7e1b8334f06f31c048
C25 cl1302_keyan10_preparation\OWNER_CL1302.txt cfeb307b6447c2a39d04cbacc21898a1f5f1bac69bf9de6510eba3c14348153e
C26 cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C27 cl635_skills_release_active\ENVIRONMENT.md e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C28 cl1330_keyan10\t1\REQUEST_r3.txt 0327c377a1d1458d013e014af8554c38807966a3015c59158561a1443e0d8587
C29 cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C30 cl_mainline_next_keyan11_k6_20261219\NEXT_KEYAN11_K6_MTR_HP07_20261219_r2.md a37a19c0a767d20ebefab6e5ebf34862bab4ac6448df31c419393342886562ea
O16 cl1183_gate_multiobj_womd_reading_and_heldout_prep\GATE_CL1183_MULTIOBJ_WOMD_RESULT.md e6ddc557824272f98ebb88274ff140d60c9abb87e3a4f19a46cbbfc022ce1409
O33 cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
O66 wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\forward142.py 88386abe3ecb5e14056118c5deb6a1fcd444e88dda23440ba01f6e2193980c7b
O78 cl788_wayformer_ledger_stage_b\code\run_stage_b_r6.py 0f8bad32627c135db93ebe506845e7314b4e10238e5aace9673aa305cdf4ecd4
O79 cl788_wayformer_ledger_stage_b\records\run_full_ledger02.py af9c4aa2d19e32ee067dc50833e553f60f18f8bcfed8510a089c15e898da9b6a
O84 wayformer_posttraining_ports\policy31\cl1206_7b\fit241\launch241.py 4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7
O86 wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
O89 wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\REPORT_CL1273_STANDIN.md b81acca94257216f3c00b2e48ec34a1778d44263be31a68944cfbcf1cb099fd1
O101 wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\phase.py 43a2ee41efa82fc7412bb6078a106d0e5505ee0a45cf74ee84bda898bb5a3b78
O161 wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\contract.json 630fea0c37c0ad2ad9628e7625e4ebc23f9efd5b3a95a7f99772e02e1650b524
O165 cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
O118 cl471_wayformer_training\entry\train_entry.py 84f288925bb5565264219f56bbede594c452479e16afd097768961cbc20a8955
O119 cl471_wayformer_training\records\s11_fixtures\home\thsxw\cl464\src\UniTraj_dea7c744_worker_patch\unitraj\models\wayformer\wayformer.py 98c0ea8b7ce3e047e4cc6bfe225947e2e435fa9a3dbc4886e03eb0cdaf46f873
O120 cl471_wayformer_training\records\s11_fixtures\home\thsxw\cl464\src\UniTraj_dea7c744_worker_patch\unitraj\models\wayformer\wayformer_utils.py c77e50ce7bda331ba3182fad81bd94d1488426a10adea5110db844508d41f369
O121 wayformer_posttraining_ports\policy31\cl1134_xhost\inputs41\20261006.json 6bd4536d89f50b72e5f5052b103ac8956b2059294d95581dfd2f1f231217d2fe
O122 wayformer_posttraining_ports\policy31\cl1134_xhost\inputs41\20261007.json 0d9290bed72cbec7d29416a3c045fb565056639d83f94c0089e8bb5b1813830c
O123 wayformer_posttraining_ports\policy31\cl1134_xhost\inputs41\20261008.json c6c8e65aea0c1a7d8da15a3efafbd1f9e506f7ab26602f77cf71d2310249889b
O124 cl471_wayformer_training\records\s11_fixtures\home\thsxw\cl464\src\UniTraj_dea7c744_worker_patch\unitraj\configs\config.yaml d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b
O125 cl471_wayformer_training\records\s11_fixtures\home\thsxw\cl464\src\UniTraj_dea7c744_worker_patch\unitraj\configs\method\wayformer.yaml eecbb0074d3f350124cc1a65ef099a9e240811d51b2cde0ca6538dd49d214392
O126 cl471_wayformer_training\records\s11_fixtures\home\thsxw\cl464\src\UniTraj_dea7c744_worker_patch\unitraj\datasets\__init__.py 0e80f3215659857ea89608bbacfd5a1917e890d8a0bd28997efea3eaac065485
O127 cl471_wayformer_training\records\s11_fixtures\home\thsxw\cl464\src\UniTraj_dea7c744_worker_patch\unitraj\datasets\base_dataset.py c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3
O128 cl471_wayformer_training\records\s11_fixtures\home\thsxw\cl464\src\UniTraj_dea7c744_worker_patch\unitraj\datasets\common_utils.py f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a
O129 cl471_wayformer_training\records\s11_fixtures\home\thsxw\cl464\src\UniTraj_dea7c744_worker_patch\unitraj\datasets\types.py ba69838632f0068e486619a5f692c7cf04c2ae57b5d4d17261163fed2a36d850
O130 cl471_wayformer_training\records\s11_fixtures\home\thsxw\cl464\src\UniTraj_dea7c744_worker_patch\unitraj\datasets\wayformer_dataset.py d2bb739f1d9f9a3cb99b9590639816bc785ce0f294eb5e41ab52c192a7a34490
O131 cl471_wayformer_training\records\s11_fixtures\home\thsxw\cl464\src\UniTraj_dea7c744_worker_patch\unitraj\models\__init__.py b9f44e55ab7cf669c2e82d8c6d28092249593f34503b45c56cb9b4eeacb7e120
O132 cl471_wayformer_training\records\s11_fixtures\home\thsxw\cl464\src\UniTraj_dea7c744_worker_patch\unitraj\models\base_model\__init__.py e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
O133 cl471_wayformer_training\records\s11_fixtures\home\thsxw\cl464\src\UniTraj_dea7c744_worker_patch\unitraj\models\base_model\base_model.py 86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65
O134 cl471_wayformer_training\records\s11_fixtures\home\thsxw\cl464\src\UniTraj_dea7c744_worker_patch\unitraj\models\wayformer\__init__.py e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
O135 cl471_wayformer_training\records\s11_fixtures\home\thsxw\cl464\src\UniTraj_dea7c744_worker_patch\unitraj\train.py 0deb418f88847c1cddd04e630124f66c94b258787a1009842f6a2ff8d2fa03e3
O136 cl471_wayformer_training\records\s11_fixtures\home\thsxw\cl464\src\UniTraj_dea7c744_worker_patch\unitraj\utils\__init__.py e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
O137 cl471_wayformer_training\records\s11_fixtures\home\thsxw\cl464\src\UniTraj_dea7c744_worker_patch\unitraj\utils\utils.py a1e36373ad8509ecbf40999323375c9ecc7017962d60b7f7fd197a3d0ad0523a
O138 cl471_wayformer_training\records\s11_fixtures\home\thsxw\cl464\src\UniTraj_dea7c744_worker_patch\unitraj\utils\visualization.py 55b79348239c39584f79ebde3be220ab4757c659ffe7ec919da517e94c97fe80
O139 cl471_wayformer_training\entry\entry_budget.py 98c38758bfe7d89b1011e315d9ae58feb5eb9b10c823a6e8048a72b4bac19219
O140 cl471_wayformer_training\entry\entry_checkpoint.py c9ab6d4a26f023afb3ddd7f59bc6f078eb9613efb12c69ed9aea8e1036bfe400
O141 cl471_wayformer_training\entry\entry_config.py 2a4229aaecd4ea45e589da8f7dfd71723144dd6d1a1c659b8aa6b68c54d61835
O142 cl471_wayformer_training\entry\entry_determinism.py 54e99293bec350ea6803cebbb2dce0008cc7d7240e23239bfea3c4c5a93eae4f
O143 cl471_wayformer_training\entry\entry_env.py 9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9
O144 cl471_wayformer_training\entry\entry_launcher.py efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884
O145 cl471_wayformer_training\entry\entry_ledger.py 829c778746aaa1b54842d6d4d29cb3165316c2b8a4ba81778ccd553c57c52988
O146 cl471_wayformer_training\entry\entry_lr_adapter.py eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0
O147 cl471_wayformer_training\entry\entry_samples.py 3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd
O148 cl471_wayformer_training\entry\entry_stop.py 6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9
O149 cl471_wayformer_training\entry\entry_verification.py 69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be
O150 cl471_wayformer_training\entry\lineage_check.py 0143da89810f0b29b5606c746b82535e88f6ce921056fe651281869ba1f9c7b0
U7 cl_mainline_wf_nuplan_pdiff_rehearsal_20261219\OWNER_WF_OLD_CPU_PACKAGE_AND_APPLY_HOST_20261219.txt f9d58e89bea1493aaa3e8d01ff05fcfc278a32556f41d15fd7daa1261d8d5f14
U8 cl_mainline_wf_nuplan_pdiff_rehearsal_20261219\OWNER_WF_HELDOUT_BUILD_HOST_20261219.txt 5eecc9f7043c7e2afc8711fd8278b8ad04453f68a93dc89c6cec05c891eb7d97
U9 cl_mainline_wf_nuplan_pdiff_device_20261219\OWNER_WF_BLINDFIT_HOST_AND_PDIFF_DEVICE_20261219.txt 0ea7fac3d22731ca3dfdbd03e5ba39bce5095a68199f30c4202327dfe1c6b504
U10 cl_mainline_mtr_nuplan08_gpu1_20261219\OWNER_MTR08_GPU1_AND_WF_MIG_20261219.txt 059b068f0c46e80494d7c0b30d79ffa45f160f0f09154bb99e06fa10bc174b0c
U25 cl1306_keyan10\nuplan\TREE.tsv 0b50e750647e09514b75fc96e7b72148fa2321239f4a8d7790bb797fbd350c83
U26 cl1302_keyan10_preparation\wf142\r3\host142\forward142.py d7cef10ff90a03ba3bd946443bac80d4abbf0e7a471ef73d4287e2718e7ed588
U27 cl1303_keyan10_mainlines\wf142\phase.py 328448bc0e5207b8d452eb0741169d2a391376a1fb2d58241e9dfa55aef7fef2
~~~
