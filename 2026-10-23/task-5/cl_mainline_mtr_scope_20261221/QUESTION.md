# 轨迹预测审计论文的收尾咨询
请作为一次独立的科学、数学与统计审稿，使用中文。这里没有需要你执行的实验。请根据给定的注册设计、实际代码约束和汇总值自行决定证据支持什么。我们希望你主动发现遗漏和反例，核算比例、分母和数量级。给出可直接检验的推导、数值或反例，不要求 Lean。资料充足时请独立推出有用的新结果。材料中的前期意见、问题、预测和“当前”都属于历史讨论，可能相互矛盾。以此开头和文末的研究问题为准。不要虚构数据、代码运行或查阅记录。
研究问题是固定输入槽预算的多模态预测器上，历史信息允许的对象重选相对同信息输出修正的实际增量，与事后最优菜单的关系。我们写审计型论文，已有 AutoBot 两域、Wayformer WOMD 和 AutoBot 多对象 Q6。三种新模型都尚未取得正式结果，是同一 WOMD 情景上的新架构检验。没有新增独立测试集。WOMD 按情景等权，三颗在相同情景上合并，主读有嵌套校准和局部拟合。nuPlan 留出日等权，开发集拟合后冻结，自动判读保持原规则。所有建议都不能改变已见数据的证据等级。本文不含逐窗记录、真值、私表、权重和环境凭据。
## 本轮争论，以下均请检验
1. 留出 6.9 主分层是 P_diff（以开发集原生误差拟合的难度分）五档 × L（槽外对象数）三档。原表只规定点值，禁止把原生 H 当成校准后收益的分母。有人从格均值另算 H/J，认为 3×5 条均随 L 严增，H 仅 10/15。按难度边际 H/J 相对稳定，按 L 则近翻倍，而两种动作在 C 上的增益归一化后没有稳定的梯度。研究者想把它作为第一问的核心证据，过去也有人主张重点展示 Q5 反例。前者预言 Wayformer nuPlan 至少 13/15 个高 L 比低 L 大，主观概率 0.80，且每颗五难度边际全在该颗均数的 ±25% 内，概率 0.65。两模型 L 切点、动作数、合格池可不同。哪些预言可评分，如何定义才不会移动球门？如何用已有格表分辨分母或分组、尺度效应、事后机会和实际收益？请给出你认为最有区分力的反证，不作独立 15 次二项检验。
2. S 是以预期收益选动作再过门，N6 用速度层轴和固定层内幅度，按预测投影符号走，绝对投影决定是否出手。两者残差预测用同一组可见特征，数值未必相同。难度门沿用各自的去门动作，重新分配同样数目的出手。有人认为 N6 相对难度门多受益是凸性必然，有人认为信息更强。请检验两种读法与证据。W-S 与原 N6 的差只有点值，未登记直接带。三颗整批约 +2.913/+1.216/+1.286，录制内 +3.394/+2.071/+1.094。有人将两个边际 SE 之和用作任意相关保守 SE，再以 2.50 判断。请区分日带、双向聚类和实际估计方法，检查能否用现有方差分量推出更有用的界。08 整批的 W 两臂共前缀 3015 窗，额外 85 窗若独自解释 2.334 则需约 132.43 mm/窗。各格原策略条件均值最高约 31.4。哪些论证允许关于共同窗下结论？
3. Wayformer nuPlan 第二次复制尚未开读。是仅保留点值比较，还是事前补一小组同次直接配对带，或有更值得的一项？候选包括 W-S(系统或录制)−N6、A-S−N6（全策略差与仅 S 原门上之差要区分），以及不增加前向的其它合理比较。可以得出哪些论文句子，是否要处理多重比较，增量证据值得什么代价？留出 AutoBot 不重开。
4. 新模型的时间优先级高于旧结果润色。MTR 逐动作 e(a) 能否给出真值无关界，是否足以分开 Top1 主读与其他读数？尤其要检查哪些选择固定、哪些未知、是否有不需事前确定实际动作也可用的包络，能否直接推出对区间、判句、Delta 或门的保证，何时应继续科学锁。请区分数学可行、已有字段和登记权限。DenseTNT 在正控成功前把 T1 一次权限预批、之后按已定条件核实再启动有什么实质科学风险？NDPNet 缺旧环境证据时如何精确界定可推断的命题？哪些问题不能被小样本或上界解决？
5. 请结合三个新模型的具体技术结构，提出能区分、能失败、可在现有读数范围打分的预测或判读表，明确机械恒等、无从判定、过门/缺格/多重性。哪一种观测会使论文改主句？如跨架构与跨域不同，请分开。列出三条主线下一步最值得做和不值得做的事。请选最有价值的几条数学和实证意见深入证明，不限于上述设问。避免夸大已有结果或按事后表现改终点。


# 新模型对照档案（仅科学描述与去标识化汇总）
以下来自项目指定实现、冻结条款和已释放的无标签记录。标注为源码默认的配置不能倒填为生产进程实加载。论文包既有“容量”也有“决策信息”两种假设，作者不要求接受某种解释。
共同问题：WOMD 取自车为目标，历史含锚帧 21 帧，未来模型 60 帧，三秒评分前 30 帧。K31 是对象输入预算，目标始终在场，历史和地图特征不等于未来标签。主版本 S 是单次替换输入后各自的首选轨迹，N6 是由原始预测和历史作一次前向后的输出修正。两臂使用规定同一列特征，各自有预测器/选参。校准与门从每个模型自己的嵌套折中拟合。即使是同一组场景也不是配方或权重从 AutoBot 搬到另一个模型。nuPlan AutoBot 留出使用 14L 完整替换动作，新模型不能照搬这个数字。S、N6、W2 的定义请和下列原文并读；文中 C 有时指校准，MTR 技术段中的 C 是单行证书账。
## DenseTNT
本项目的 WOMD VectorNet 路线。源配置 hidden_size 128，增强全局图、point_sub_graph、laneGCN、goals_2D、densetnt、L1 项，原生 M2I 风格 Cython 实现历史 agent 折线和道路、二维密格目标。PyTorch/CUDA，agent 21 帧在模型输入组织为 20 行向量，场景坐标转换时有 float32。目标评分为对整网格 log_softmax，候选按分排序，经与速度缩放有关的目标 NMS（传入基准阈值 7.2），输出六个带轨迹的候选与全网格对数分。源码若候选不足六时有随机补位分支，不能凭源码断言发生过，也不能把重复输出当六个不同的独立抽样。分析用六路首最大。原生产实现按动作逐一调用，B 线路有 highest 浮点矩阵乘法及禁 TF32 核对。原模型输出保存的双精度封装不恢复低精度源数据。主体 F0-29 不用分数作权重特征，F0-36 的权重只作敏感性；哪个相关结论真的可从允许交付中检验，请检查表头。
当前三份主账已转运、重绑、来源核查并统一；正控 K6 使用合成目标，预定 107 组 CPU，自主执行，未到验收。第一组完成不等于完整通过。历史一次内存停止，另一次旧实现超时，现保留原异常。T1 要待本模型 E8、K6 真实全套顺序/植入/打乱/交叉四格同抽/故障/逐组过门名单及共同分析资格、实退和资源均核符；K6 未覆盖的真值安慰剂和规定的全预算拟合留在 T1 同次，不允许悄悄免去。T1 方案须明确三份私表新用途、三颗各一次真值、进程上限 32 GiB 和作业 70 GiB/48 小时，不是续用 K6 权限。原方案为 K6 结束后再送审。拟议改动仅为条件授权时点。当前唯一拟导出八列与附表见后；计算链中出现过的其它量可能不获交付。
## NDPNet
这里是项目的 PyTorch / PyTorch Geometric 图输入与中心车训练适配，原生接口含 Lightning、Fourier 编码、地图与智能体的异构时空相互作用、按模式提出轨迹再 refine。开发用的配置源码显示 hidden 128、6 modes、64 frequency bands、地图/agent/decoder 层数默认 1/2/2，8 heads × 16；调用传入 21 历史、60 预测、先近端 30 后远端 30，各 2 个递归步骤，pl2pl/pl2a/a2a/pl2m/a2m 半径 200/25/25/200/200。适配训练对中心的 best refined trajectory 进行掩码距离匹配、propose 与 refine 回归、运动与航向约束、带忽略匹配的 focal 分类（索引 29/49）。以 refined 轨迹和各自 sigmoid 分数交付，分数不是六项归一后验。使用六路本地原序，精确并列按第一最大。F0-29 与 F0-36 同 R3，后者对六分数除和，不能说是校准概率。
历史三个生产进程的 CUDA 解释器路径有证据，未留完整精确加载构建与浮点设定。现有两个候选中只有项目环境支持 CUDA。后测 PyTorch 2.8.0+cu128、CUDA 12.8、cuDNN 91002、NumPy 1.21.5 有据，仅能作后测。每颗头 8 个原生输入在当前环境对旧账三颗坐标逐位相同数均 0/8，首选编号变动均 0/8，六路峰值 0.01113/0.010972/0.007369 mm。历次零幅反例里一组 12 行正式账精确并列，另一组 10 行中 2 行并列，8 行有 1 或 2 个固定 2^-24 单位优势，非统一 ULP。个案或零噪声链不等同完整主账。V 约束噪声，不挡无噪声 T1。要解决历史来源证据、模型自身正控、读取权限；收表模拟不是正控。无全量重算许可。
## MTR
项目用 PyTorch CUDA 的 UniTraj MTR 适配。实现需 32 agent（含自车）、21/60。参考配置有折线 MLP、256 维局部注意力上下文编码、7 邻居、6 层 8 头；意图点作为动态查询，6 层 512 维解码，地图 256 维，固定基础地图与逐层依据 waypoint 的动态候选，配置基数 256/128。源码默认不保证每个部署取值。适配器截取模型 NMS 实际调用，完整 64 查询的 softmax、各 30×2 输出，和真实保留的六路原 ID 与顺序。正式首选是完整 64 路分数最大，等分取最小原 ID。加权用 64，minADE 用实际六路。40 轮指定权重，主读 F0-36。F 每窗 128 连续动作及实尾批，C 单行证书；固定 F 的选择、拟合、支持、校正，不在 C 重拟合。订单之前无标签，不可默认已有实际 S/N6 选择。旧 medium 不与新 highest 混接，等精度对象顺序 O / O_CERT 另配。
06/07 各 5858 窗 3150786 动作，超 1 mm 的首选/按序六路/同号64路分别 12/125/1615 和 16/152/1442，切换 3/5，超线且触达同号首选 9/11。07 首选单坐标峰值 917.7704 mm，>0.1 mm 的 141 个动作。峰值不等于平均轨迹差。06/07 合计 3057 同号64路超线，3056 无换序，2717 峰值在末两帧。两颗每颗取全体、触达首选、仅触达六路三类极值；6 例复现。最早连续差异见折线编码；动态地图候选有效集分岔，固定相应层候选后同号峰值 538.647/25.188/353.660 和 237.511/24.401/216.434 mm 各降至 0.065 mm 内。选择性诊断不是全量因果证明。07 证书进程末检遇删除的库映射，退出 1，末态未知，独立补验落盘数据，未把退出改为成功。08 F 已核，C 仍在算，三颗训练校正已验。未准取真值。请核对下面导入的第 5 条覆盖范围与 5A 和第 10.3 条的区别。


R3 shared DenseTNT and NDPNet scientific charter excerpts

## Population, geometry and scores
| ID / status | Rule, source and producer → consumer | Decision inputs and cost | Fit / outcome, population and permissible statement |
|---|---|---|---|
| P1 A | Bind model, seed, window, SDC, raw20 pose and ordered physical action; raw0–20 inputs, six native raw21–80 paths, score only raw21–50 ; use the accepted K31 roster and ruled outside ties, never a fresh ID sort; A/B review → prediction ledger → all endpoints  | Histories, map and physical action; each requested ledger action costs one forward  | Retain 5,858 IDs, including 3,247 replacement-eligible and 2,611 without outsiders before final truth filtering; later apply the registered 30-valid-frame rule, reporting retained/final/eligible/abstaining counts per model and seed; the raw80-valid training restriction on 387,903 centers is not an evaluation filter  |
| P2 R/A | Native Top-1 is the first maximum of each action's stored scores; J_a = 1000 mean over 30 frames of Euclidean distance between its path and logged SDC future in world metres; ledger → CL436 scoring  | Own scores determine the winner, not cross-action score magnitudes; strictly increasing transforms preserving precision and ties preserve this choice; no additional forward beyond the chosen action  | Outcome units mm, common final support; truth enters J only at authorized scoring ; minADE@6 minimizes whole-path ADE, never per-frame minima; cross-action native slot numbers do not establish mode correspondence  |
| P3 R/A | Position features: translate by raw20 SDC and rotate to x forward/y left; displacement/error/axis vectors rotate without translation; forecast indices 9,19,29 represent 1,2,3 s; feature producer → ridge/residual/correction consumer  | Pose, history and S0 geometry; zero extra forwards  | Corrections are constructed in that heading frame and transformed consistently for world-frame ADE; a frame/sign mismatch changes the tested intervention  |
| P4 A | Keep all six emitted native slots, including legitimate repetitions; unweighted endpoint x/y population SD at raw50 uses ddof=0; CL244 s0_summary → F0 assembly  | Six S0 paths, native winner; zero extra forwards  | Geometric spread is not uncertainty calibration; H_nat = J0 − min_k J(T0k) also uses the native S0 winner; truth-only six-path oracle is not a decision rule  |
| P5 A main | **F0-29** on eligible windows: 18 K31 context + N/100,L/100,v0 + six Top-1 xy coordinates at 1/2/3 s + two unweighted endpoint SDs; CL279 assembly and CL244 s0_summary → CL436 arms  | History/context, S0 geometry and within-S0 winner; zero extra predictor forwards to form the prior  | Original eligible F0 has 36 columns, not 18; omit six numeric scores and the top-two gap, keeping the winner; separate all-window metadata is not the eligible design matrix; fit all dependent arms on this fixed main view  |
| P6 A sensitivity | **F0-36-weight6** restores six q values and largest-minus-second-largest q in original F0 positions; NDP q=s/sum(s) for focal-head sigmoid scores, DenseTNT q=exp(s−logsumexp(s)) over six emitted full-grid log scores after NMS; native producers → F0 consumer  | Normalize each S0 independently, preserve native order/winner and repeated slots; zero extra predictor forwards, additional separate nested fits  | Refit N6 and S separately on the same support/folds and compare W4/W2 with F0-29; never select the main view from outcomes; these are weight conventions, not calibrated probabilities; a unique-candidate conditional reading requires distinct candidate IDs; agreement supports robustness to this one numeric representation; divergence identifies dependence on that representation at the observed resolution. Both priors still see S0/history only. The magnitude comparison addresses neither calibration quality nor ledger H1  |
| P7 R unavailable | Literal pwADE = sum_k p_k ADE(T_k,y), not ADE(sum_k p_k T_k,y); F1 weighted mixture offsets, dispersion, top weight and entropy depend on a numerical weight law; CL436 scoring and CL248 f1_extra consume it, with the latter dividing by sum  | Legacy six-way law is not supplied by either native score producer  | Mark exact legacy pwADE and probability-derived F1 replication unavailable; q analogues require a separately justified question; no calibration, entropy, reliability, probability-mass or normalization-sweep outputs are assigned  |
## Decision rules and calibration
| ID / status | Rule and source / consumer | Decision inputs and forward budget | Fit, support, baseline and interpretation |
|---|---|---|---|
| D1 R/A | S0 and R_swap: preserve native S0; uniform replacement uses the exact mean over the full eligible R menu, not Monte Carlo; CL156 policy template → physical-action ledger and CL436 items18  | S0: zero extra; a sampled executed R: one extra; its exact expected outcome requires all nL replacement forwards in the ledger  | All-final reporting with empty-menu gain zero; R_swap measures uniform intervention, not an oracle; CL156 is a nuPlan template rather than an original WOMD registration  |
| D2 R/A | H_cv uses historical relative position/velocity and closed-form minimum separation over 0–3 s; choose the least close incumbent and closest outsider in their registered first-tie order, score their separation difference in metres, act strictly above tau; CL156 P5–P6  | Raw19/20 valid ego/actor history for scoreable motion, registered roster/outside order; zero candidate-query forwards to choose, at most one extra to execute  | No eligible/scoreable pair means abstain; retain zeros in all-window utility/action rate; tune the gate only on inner-held-out training scenarios ; tau=0 is the named descriptive rule, not a substitute selected after results  |
| D3 R/A | G_direct fits replacement Top-1 gains from histories/context/ranks; P_del fits deletion gains and chooses the maximum-scored deletion only on replacement-eligible windows ; G_rank remains exploratory; CL156 P2–P6 and CL162 features  | Histories and physical ranks, no held-out future or target-action output to select; at most one extra forward to execute; training labels require appropriate action ledgers  | Recompute N=n+L excluding SDC, L, context summaries and slot/31; outside ranks follow actual registered order rather than a new distance/ID sort; do not copy K14 arrays; all-window abstentions contribute zero gain relative to S0  |
| D4 R/A | First-policy fitting: source MLP LayerNorm→64 SiLU→32 SiLU→1, weighted MSE labels divided by 100 and predictions restored to mm; AdamW lr=0.001, betas=(0.9,0.999), eps=1e-8, weight decay=1e-4, batch 8192, snapshots 1000/3000/10000 from the same path; CL156  | Histories/context and training-fold gains only; fitting cost separate from execution budget  | Transfer day hierarchy to scenario-equal weights, equal action weights within scenario; weighted fit-side float64 standardization, near-zero SD below 1e-6 mapped to zero, clip ±10 then float32; source dimensions h16/c6/context18/rank5 remain distinct from F0; this is a labelled WOMD/K31 adaptation  |
| D5 R/A | Gate grid: +infinity; target rates {0.01,0.02,0.05,0.10,0.15,0.25,0.35,0.50,0.75,1.00} via type-7 quantiles with rate 1 mapped to −infinity; finally zero; strict score>tau; CL156 P6 and A04 section 6  | Use finite inner-held-out eligible scores, never outer-test score quantiles; no random splitting of ties  | Empty score set means all-abstain; retain duplicate grid entries; maximize zero-extended scene-equal utility, tolerance 1e-6 mm then lower action rate, smaller training budget, smaller grid index for first policies; preserve each A04 arm's own tuning/ties rather than imposing this first-policy tie rule on all arms  |
| D6 R/A | C-train: per-model/per-seed training-SDC error e=t0−y, speed v>=0.5, nine linear-quantile cuts defining P10 with search-right; median 30×2 error in each stratum, each at least five finite rows; A04 section 5 → CL436 calibration consumer  | S0 and speed, zero extra predictor forwards after fitting  | Needs the seed's actual training-SDC error table and speed cuts, not the center manifest; v<0.5 is uncorrected, otherwise subtract fitted bias; missing/invalid table leaves C-train, W3 and dependent contrasts pending, never substitute C-eval or a zero table  |
| D7 R/A | C-eval: eligible fit-side native errors, speed P10 median with P3 fallback when the fine stratum is empty; both empty or nonfinite is a stop; apply to all final windows, including ineligible ones; A04 sections 5–6 → CL436 arms  | S0/history/speed, zero extra predictor forwards; future only on permitted calibration-fit scenarios  | e=t0−y, residual r=e−bias; nested training residuals require their own exclusion fits, not one global calibration; C-eval defines the baseline for N6/S and related residual arms  |
| D8 R/A | Fold = integer SHA-256 of UTF-8 concatenation of `womd-fold-v1\|` and scenario ID, modulo 5; fit separately for every model/seed; A04 sections 5–6  | Decision sees only its fitted objects and permitted inputs; held-out future is used only for outcome scoring  | For outer fold a and inner b exclude both from standardization, calibration residual construction and ridge fitting; choose hyperparameters/gates on the union of inner-held-out predictions, refit excluding a, retain numerical tau; ridge uses fit-side mean/SD, zero constant columns and unpenalized target mean, not the clipped policy-MLP standardizer  |
| D9 R/A | N6: fit the F0 residual ridge, alpha in {0.1,10,1000,100000,10000000}; per speed stratum obtain first right singular axis of uncentered residuals, orient sum of x components nonnegative and scale mean per-frame norm to 1; step uses median residual norm m_k in mm; A04 section 6 → CL259 controls  | F0-29, speed and fitted r_hat/axis/m_k; zero extra predictor forwards  | Correction = (kappa m_k/1000) sign(inner(r_hat,axis)) axis, subtracted from C-eval path; kappa={0.05,0.1,0.2,0.3,0.5,0.75,1}; gate abs(inner)>tau; missing stratum or zero inner product receives NaN decision score and abstains before gate construction; inner tuning uses registered utility/ties, not an outcome-selected new grid  |
| D10 R/A | S scores real replacements using pseudo-target t0−lambda r_hat, lambda={0.1,0.2,0.3,0.5,0.7,1,1.5,2}; first maximum among replacements in numeric (slot,outside-index) order, then strict score>tau; CL243 dhat/best_first → CL436 arms  | Same prior columns/source as N6 but own tuning; reads real candidate Top-1 paths, up to nL extra forwards to execute selection even though prior formation uses only S0  | Never add S0 to the maximization or depend on SQLite lexical collation; score the fired increment against calibrated residual target t0−r, then add C-eval gain for total gain vs S0; abstain/ineligible returns C-eval with increment zero, not necessarily total zero  |
| D11 R/A | C(F0), CG(F0), N1–N5 retain their A04 transformations and own gates/tuning; C includes lambda=0; CL244 ridge, CL248 CG and CL259 controls → CL436 arms  | Main F0-29 propagates into all parent residual fits; N1 fixed norm, N2 clipping, N3 temporal projection, N4 S0 native-offset span, N5 longitudinal cap; zero real-menu forwards for these corrections  | Report as descriptive controls on all-final support relative to C-eval, with ineligible baseline; their final Top-1 outcome does not make them independent of the prior definition; no weight-sensitivity expansion for these arms  |
| D12 R/A | S_donor selects first different-scenario same-P3 donor by registered speed-rank rule without donor future, applies donor action offset to recipient residual; M1 rescales r_hat direction on N6-active windows, retaining N6 when its norm is zero; M2 transfers residual prediction using fits excluding both recipient outer fold and donor fold, recipient axis/m_k and regating; A04 section 6 → CL436 arms  | S_donor requires donor menu products; M1/M2 require fitted priors and specified donor support; distinguish these decision-time donors from truth-residual placebos  | Missing decision donor means specified abstention; keep same N6 alpha/kappa/numerical tau where required; all inherit F0-29 and return C-eval for ineligible/closed-gate rows  |
| D13 R/A | N6-1se keeps N6 alpha/kappa and chooses among U>=U*−SE the least-active gate then smallest grid index; SE is selected N6 inner-row sample SD/sqrt(n), all scenarios including zeros, n<2 stops ; A04 section 6  | Same S0 inputs/fits and zero extra forwards as N6  | Descriptive tuning sensitivity, not a new main endpoint or proof that a gate generalizes across models  |
## Hindsight, contrasts and inference
| ID / status | Definition and source / consumer | Information, products and support | Interpretation / disposition |
|---|---|---|---|
| E1 R/A | g_a=J0−Ja, H=max({0} union {g_R}); H_nat as P4; distinguish Hdel (legal replacement-eligible deletion convention) from Hdelall (all physical deletions), and retain Hcomb/order controls in source roles; base sections 3–4, A04, CL436 items18  | Truth-only oracle; full replacement/deletion/order ledger as relevant; empty R menu gives H=0 and uniform gain=0; report all-final and eligible-conditional means separately  | Ledger H4 compares hindsight opportunity with signed realized gains under stated decision information. H includes abstention and can be zero. Compare raw single-swap policies to their own raw menu bound. H bounds the unchanged raw S0/R outputs . It does not bound continuous or calibrated-menu outputs; large H means opportunity in that menu, not realized usable information  |
| E2 R/A | W4 = gain(N6)−gain(C-eval), **primary**; A04 section 7 → CL436 arms/joint aggregation  | Paired all-final mm; same calibration and main prior support; zero candidate-query forwards for N6  | Tests realized residual-direction correction beyond calibration, not the value of the replacement menu  |
| E3 R/A | W2 = gain(S)−gain(N6), **key secondary**; A04 section 7  | Paired all-final mm, same prior columns but own tuning and S menu-query cost  | Ledger H10 compares these two specified strategies for executing an S0-informed direction. Their fitted priors, scales and gates may differ. W2 is signed with no prescribed ordering; report its own interval/state regardless of W4. A positive W2 supports this menu strategy against this analytic strategy at the reported cost and resolution. Its sign cannot isolate a pure executor effect or answer ledger H1  |
| E4 R/A | W1 = gain(S)−gain(C-eval), secondary; W3 = gain(C-train)−gain(S0), secondary; A04 section 7  | W1 needs S/C-eval, W3 needs actual C-train table; pair within identical final support  | W1 alone does not establish selection's increment beyond N6; W3 is pending without its table; W1=W4+W2 for paired point estimates and each common bootstrap draw, not for marginal CI endpoints  |
| E5 R/A | Native Top-1 vs CV usability gate: the directional gate requires the upper endpoint (bootstrap quantile 0.975) of the central paired 95% interval [0.025,0.975] strictly below zero for ADE(model)−ADE(CV); base §4 item 2 and CL436 base/joint consumers  | Common final outcomes for each of the three registered seeds; CV uses permitted history  | Report every instance and gate; three passing seeds give three-seed statements; exactly two give statements over those two, with "two of three registered seeds pass" written at each place ; one passing seed gives that seed's values with no W state ; none gives gates and archive-only errors; no pooled W state or Delta with fewer than two passers  |
| E6 R/A | Scene-equal paired resampling, common rows across arms and seeds; PCG64 seed 20261115, first 2000 rows for base quantities followed by 18000 from the same generator for applicable 20000-draw quantities; base/A04 sections 7–8  | Scenario-wise seed average before resampling; identical scenario identities/folds and paired support required, no seed-wise independently resampled pooled CI  | W intervals are marginal 95%, not simultaneous and not retraining-variance intervals; applicable addendum noise intervals use their registered 98.75% convention; undefined required replicate gives an unavailable addendum CI, not silent finite-row deletion  |
| E7 R/A | Delta_W = 1% of passing seeds' mean all-final native Top-1 ADE in mm, fixed across resamples ; W point d and marginal interval [l,u]: take the first matching state in A–E order, even when d falls outside [l,u] : A l>0 and d>=Delta; B l>0,d<Delta,u>=Delta; C l>0,u<Delta; D l<=0,u<Delta; E l<=0,u>=Delta; nonfinite dependencies NA; A04 section 7  | At least two passing seeds for pooled scale/states; each endpoint has its own dependencies, not an all-or-nothing deletion of unrelated finite results  | Preserve endpoint-specific readings: A is not a claim that l>=Delta; only appropriate W1/W4 A supports the source's material positive wording with adaptation qualification ; W2 D bounds advantage below Delta and a wholly negative band favors N6; E is inconclusive, not equivalence  |
| E8 R/A | Scope is the three registered seeds 20261006/20261007/20261008 for each new model under the registered three-seed rules: a scenario-wise mean over passing seeds before scene resampling, and every statement naming how many of the three registered seeds pass  | The registered three-seed joint path applies; the joint consumer requires three completed seed status records  | Before any truth read for a model, all three main ledgers must be complete and their readbacks accepted, unless the owner has already entered that model's fallback decision in the ledger before its first truth read; the applicable training and access requirements still apply . Before all three authorized main reads in the three-seed path are complete, a two-seed interim summary stays internal and out of paper tables . The owner may select the fallback if the third seed's training or main ledger fails, or if the owner determines before any truth read that the third seed cannot be completed in time . Restore r2 lines 56 (E5: two-passer label and reporting scope), 59 (E8: require model-specific signoff for the two-seed adaptation), 69 (K3a: the 06/07 pair only), 70 (K3b: original three-seed transfer unavailable), and 90 (joint/noise dependency: original three-seed uses not authorized) for that model only . The fallback does not confer new access or turn two seeds into support for any three-seed-only claim  |
| E9 R/A | Truth-residual placebo: registered same-P3/different-scenario donors with J0>0, nearest 20 error-rank donors, rescale to recipient J0; sign and 90/270-degree rotations are recipient-menu rescored; A04 item 12a  | Requires truth residuals and the recipient's real raw menu; no new forward once appropriate menu exists  | Preserve actual donor draws, donor-empty counts and defined-subset numerator versus all-final denominator ratio of means; average per-seed ratios, never pool numerator/denominator across seeds; zero denominator NA; no donor availability shrinkage of unrelated primary outcomes  |
| E10 R/A | Speed/acceleration-stratified signed Top-1 and CV residuals at 1/2/3 s, including C-train's distinct training-SDC input; A04 item 12b  | Outcome-based residual description, not decision-time features; zero new forwards with native/CV outputs  | Keep full-final and specified strata denominators; literal probability-weighted-mean version is unavailable under P7; no substitution of a q analogue without a separate scientific question  |
## Required controls and subsequent hypotheses
| ID / status | Source and rule / consumer | Additional product and cost | Claim boundary and current disposition |
|---|---|---|---|
| K1 R/A | Same-input retest, specified perturbation noise and round two remain owner-required, distinct from order control, cross-seed transfer and truth placebo; base sections 3–4, A04 items 9–10, CL699  | Same-input repeatability (base §4 item 1) needs repeat outputs on identical inputs. A04 items 9–10 use their specified noise products, including perturbed ledgers for N2 retest stability . For original-input round-two N6/S, read existing native action ledgers, history/context, folds and authorized futures for nested fitting and evaluation; the source consumer reads Y0, real paths and S0 six paths from the ledger. This analysis adds zero predictor forwards once those ledgers exist. At decision time S still pays for all queried candidates  | Bind retest/noise products separately from the original-input round-two fit; no inference that calibration gain or oracle headroom certifies strategy sensitivity; do not describe an order change as stochastic retest or truth placebo as a perturbation forward . Noise products are produced after main-ledger production no longer holds a card, whether or not its main readings are available, and scored in separate authorized reads for the reading subset and the display-only curves (T1–T4); this changes the order and the read count, and the owner requirement stands  |
| K2 R/A | Registered additive and count-matched menu controls (D/U1/U32/Uall and adjacent differences), order control O_i and boundary-swap retain original source roles; base section 4/A04 items 9–10 → CL436 items18  | Additivity/order and available matched R subsets reuse the real ledger; matched noise menus additionally need noise outputs; boundary swap needs valid incumbent/outside history, absent valid pair is NA  | K31 binding follows each registered rule one-to-one rather than K14 numbers : N1 draws L_w times per non-ego occupied slot, 31 × L_w per replaceable window, 2,996,460 per seed per delta ; N1b moves all 31 occupied slots in each draw with 31 angles in slot order, experiment 3, as many draws as N1, its joint norm sqrt(31) times N1's and disclosed as in the registered N1b clause ; delta in {0.1, 0.3, 1.0, 3.0} m and epsilon in {0.01, 0.1} m are unchanged ; streams are [20261117, experiment, amplitude index, window index] with the 5,858 windows numbered by scenario_id UTF-8 byte order ; N2 takes one angle per object, occupied slots in slot order then outside candidates in K31 roster order, the same draw for both models and all three seeds ; N2 re-runs native, all legal deletions and all legal replacements without O, 3,150,786 forwards per seed per epsilon ; the candidate-matched version uses final scored windows with L_w >= 32; 1,121 is the input count before final filtering , N1 draws 0–31 per slot (31 × 32 = 992) and the first 992 N1b draws, beside the unchanged U32 ; U1/U32/Uall/D keep their definitions on a 31 × L matrix in place of reshape(14, L) ; reading thresholds are unchanged ; for these two models, use the registered WOMD sentences below with only the slot-count substitutions 14L → 31L and √14 → √31  |
| K3a R/A ordinary passing pairs | Base §4 item 7, CL168/CL176 wrappers. Within each model, for each of the seed pairs (20261006, 20261007), (20261006, 20261008) and (20261007, 20261008) in which both seeds pass, retain A→B and B→A on the pair's common final scenarios, and list the missing pairs . For directed raw transfer, select the source seed's positive raw hindsight swap, breaking exact positive ties by smallest outgoing slot then incoming ID in UTF-8 byte order. Apply the identical physical swap on the target and record J0_target−JR_target. Genuine source abstention contributes zero; retain negative target gains  | Both original ledgers and authorized futures, same outgoing/incoming identities; zero new predictor forwards once both ledgers exist. Use the registered base pair quantities, support, scales and intervals. Name every available pair with both directions  | Measures action repeatability across trained instances. The source uses its logged future. Independently maximizing each seed's gain would answer a different question. With fewer than two passing seeds the pair is unavailable  |
| K3b R/A three-seed incoming transfer | On the E8 three-seed path, original T uses T1 records alone for a passing target with two passing incoming sources and identity-matched actions . T_B is the arithmetic mean of the two directed transfer ratios into seed B . S, T′ and S′ use the applicable T1 and T3 records  | T_B uses the two incoming transfer ratios from permitted keys and scalars saved by the main reads; S_B with the other noise terms is computed only after the applicable noise reads  | Missing known source yields dependency NA; a documented unavailable input is not an integrity stop; for inputs in place apply the A04 Step 1a precedence. An integrity stop at either amplitude suppresses every item 10 sentence. If an original ledger or winner is implicated, withhold both item 9 and item 10 interpretations pending owner disposition and trace every affected quantity, including previously reported T1 results . Unrelated W results do not automatically fail ; missing action identity is not abstention; with one incoming ratio missing, T_B and S_B are NA and the remaining ratio is not used in its place . Under the E8 two-seed fallback no original three-seed transfer/noise conclusion is drawn  |
| K4 R/A, sites S5/S6 bound in K5 | Projection–sign: e=baseline whole-path best-mode error, delta=action best-mode minus baseline best-mode, D=1000 mean(norm(e)−norm(e+delta)), g=−1000 mean(unit(e) dot delta), B=1000 mean min(norm(delta)^2/(2 norm(e)),2 norm(delta)); at e=0 use unit(e)=0 and bound 2 norm(delta); g−B<=D<=g; projection addendum and implementation → reader amendment  | All-deletions primary population, not only replacement-eligible; requires all six native baseline/deletion paths, future and applicable fixed donor draws; Top-1 variant separate; reuse ledger, no new forward ; computed in each seed's main-ledger truth read, in the hook after item 12  | Lloss=share(g<0 among D<−1 mm), Kcert=share(g<0 or g>B among abs(D)>1 mm); best-mode ties prefer native winner when it is an ADE minimizer, otherwise first minimizer; index switches are not physical mode matching; exact bound is not empirical evidence of a mechanism  |
| K5 R/A extension sites | Sites S5 (NDPNet) and S6 (DenseTNT): WOMD evaluation set, seeds 20261006/07/08, new-model extension sites written as architecture-secondary, not original confirmatory sites; site_index 5 and 6 follow S1–S4 = 1–4  | Bootstrap SeedSequence([20261122,35,site_index]), 1000 draws, reinitialized for each seed; donors are the model's actual item 12a draws from SeedSequence([20261118, 12, sidx, lexical u]) with sidx the seed's position in (20261006, 20261007, 20261008); donor-sequence digests recorded by item 12 and by the hook as for S1  | Seed rule as S1: site values and readings exist with at least two passers; exactly two carry "two of three registered seeds passed the usability gate" ; one passer gives that seed's values and no reading . Use the registered Lloss tiers L ≥ 0.80, 0.50 ≤ L < 0.80, and L < 0.50 without change, plus the registered seed-tier discordance qualifier and suppression/unavailable rules . Apply the S3 architecture-secondary sentence form to the named model and the WOMD evaluation set; use the templates below, not the original nuPlan shared-recordings wording . Outputs go through rows added by a reader specification amendment, structured as S1's rows 273–286 with the site name and site_index replaced; cells with 4 or fewer supporting scenes keep identifying and suppression metadata; no scene or action key export  |
| K6 R transfer boundary | CL156 addenda 05/06 planted-gain procedures target the original first-policy pipeline, with labels entering fit, tuning and scoring and registered role-independent permutation controls  | Applicable measured evidence must bind the actual pipeline; a procedure or another site's result is not a measured N6/S sensitivity check  | Existing template cannot certify these new-model N6/S readers; report evidence absent/unbound at handback, retain owner-required later strengthening disposition rather than inventing a positive-control run in this assignment . Before releasing a model’s first main read, require the positive control approved for that access stage . Bind that model’s final reader, adapters and configuration to per-fault evidence and a full-scale dry run on authorized unlabelled inputs with synthetic outcomes . Predeclare the planted relation, independent oracle and signal-breaking control; exercise the main view, both policies, nested fits, gates, per-seed scoring and joint reporting through the release entry, with recovery and failures recorded by model . This condition is for access, not for freezing this text . |
| K7 A descriptive | For fixed (w,i,j), J0−JR = (J0−JO_i)+(JO_i−JR), O_i and R_ij sharing compacted prefix and tail position; accepted A/B actions → native Top-1 score  | Reuse S0/O/R predictions, zero additional forwards; use two prespecified selectors per model/seed. Hindsight selects K3a's positive raw winner. Decision time uses the actual outer-held-out S(F0-29) replacement after its own D10 gate. Use the exact same (i,j) for all paired terms. For abstention or an empty menu, record zero raw treatment contributions to the all-final mean and no selected action ID. Show selected counts and denominators separately for both selectors  | Aggregate signed terms on identical support within each selector; report all-final and selected-only means with counts (empty selected subset undefined). For the same deletion D_i, JO_i−JR=(JD_i−JR)−(JD_i−JO_i). This is an equivalent description of the tail-identity term. Keep hindsight-selected and decision-selected rows separate; terms concern raw native outputs, not S's calibrated realized outcome; algebra decomposes the selected intervention without identifying an architectural cause  |
| Next-A H (ledger H1) | Compare G(N6[F0-29 + X]) − G(N6[F0-29]), with G the signed all-final realized gain against common S0. For all real replacements form d_R(t)=t_R(t)−t0(t) in the common SDC frame . Concatenate flattened coordinate means and then population SDs across replacements at each of 30 times (x,y), giving 120 features. Keep N6 execution rule, learner family, menu, folds, residual targets, tuning opportunity and execution budget matched  | Extra information is the real-menu forwards, up to nL per eligible window; if those ledgers already exist, computational reuse does not erase the decision-time information cost  | Future test of incremental information to a fixed executor; report signed realized increment and cost, both arms return C-eval on ineligible windows, so paired increment there is zero. A resolved positive increment supports useful information in X for N6 at this observation cost. A small upper bound limits the tested summary/learner/executor at the stated resolution. A wide interval remains inconclusive. This comparison leaves the information content of other summaries and S execution ability open  |

R3 reading schedule

## Truth-read order (r3)
| ID | Rule and source | Products, inputs and timing | Boundary and disclosure |
|---|---|---|---|
| T1 | Each seed's first truth read computes the main-ledger readings: W4 (E2), W2 (E3), the truth placebo E9 and every other row of this contract that needs no noise product, including original-input round two (K1); it has no noise-product prerequisite, including for the main joint analysis  and may open only once the model-level E8 pre-read condition and the applicable access conditions have been satisfied  | The seed's formal main ledger and the reader's main-read entry (R1); E9 needs no new forward once the menu exists  | A04 scores items 9–10 inside the same single read per seed and places their gates before any truth read ; for NDPNet and DenseTNT that placement is replaced by the T1–T4 sequence of up to three reads per seed under the owner's rulings of 2026-12-11 and 2026-12-12; disclose the deviation with these readings  |
| T2 | Noise production follows main-ledger production, not access to the main readings: first the 0.1 m reading subset (N1 and N1b at 0.1 m, N2 at 0.01 and 0.1 m), then the N1 and N1b curves at 0.3, 1.0 and 3.0 m; each model may start when its main-ledger production no longer holds a card and a card is available  | Per seed, the reading subset is 12,294,492 forwards (3.7264 times the main ledger) and the curves 17,978,760 (5.4493 times), with N2 without O  | K2, the random streams, amplitudes, display form for the curves (the registered per-seed, per-amplitude summaries and applicable intervals, plus the three-passer arithmetic means as points only; where undefined or not all three pass, mark the affected mean unavailable, never average a subset) , gates and thresholds are fixed by this contract before the first main truth read. For each seed, compare its reading-subset seal with its own main read, and each named curve seal separately with its own main and noise reads. Report before or after only for pairs of events that occurred . Otherwise identify the absent event and its reason in the disclosure, with no access entry for an unperformed read . No assumption is made that main readings are known during noise production  |
| T3 | On the three-seed path, verify the seed's completed T1 and passing usability result before any T3 access . Process a passer only after the model-wide requirements and its own separate release are met, with its own access entry . An interrupted main read follows the stop clause, not the failed-gate disposition . The per-seed skip and the allocation of the original model-level gates across the separate reads are adaptations specified by this contract, subject to the owner's approval of its exact final bytes . Score only the registered T2 reading subset (N1 and N1b at 0.1 m, N2 at 0.01 and 0.1 m) , including candidate matching as in K2; no dependency on curves . | Before the model's first T3 access require all three model-level pass receipts, including for any seed that failed usability, and require the exact four T2 reading-subset products for each registered seed to be digest-bound, sealed and individually inventoried by model, seed, method and original amplitude index. A missing inventory entry or an empty scope cannot authorize access . | Report available numerical results for passing seeds, but issue no item 9 or 10 interpretation unless all three pass. The E8 fallback is separate . Use only saved, permitted keys and scalars for cross-seed work ; no truth reopen. One run per authorized read; stop on failure, no rerun with changed code . |
| T4 | Display-only N1 and N1b curves at 0.3, 1.0 and 3.0 m retain the registered T2 display . Before T4 access check the seed's passing T1 result and its own nonempty, named, sealed curve scope . Require that seed's successful authorized T3, with separate T4 release and entry . If its T3 was omitted, leave its curves unscored with no curve access entry, unless the owner expressly records a different sequence for that omission . Disclose any exception; it changes no other gate or original amplitude index and cannot recast an interrupted read as an omission . Per-seed gating, the placement of model-level gates, and the omission exception are adaptations specified by this contract, subject to exact-version approval . Curves enter no reading rule . | Before the first curve access retain all three model-level pass receipts, including for seeds failing usability, and verify digest-bound seals for the named, nonempty curve scope fixed before release independently of observed readings . | At most three reads per seed. A block not both sealed and named at the authorized access stays unscored unless the owner separately rules; later arrivals do not authorize another read. Write only authorized scalars and permitted identity keys, not truth coordinates or frame-level errors ; cross-seed work never reopens truth. One run per authorized read; stop on failure, no rerun with changed code. Round two stays in T1 and reuses main ledgers. An unavailable product limits its comparison only for lawfully obtained data and interpretation ; it cannot waive a product gate or the K3b integrity stop . |
- T1 对 A04 的偏离：A04 原为每颗一次，噪声闸先于任何真值读取；补充 02 为两个新模型先分主读数、噪声读数，本稿再依 CL1035 写明每颗至多三次并披露。负责人原话仅“同意曲线另读一次真值”；主读数 → 0.1 m 噪声读数 → 曲线，是统筹提出。

Proposed DenseTNT release columns

ORDER=('B','W3','B_minus_W3','W4','N6_S0','W2','W1','S_S0')
LABELS=('B','W3','B-W3','W4','B+W4','W2','W1','B+W1')
HEAD=('model dataset member W2_mm net_improve_mm net_avoid_mm h_S_mm h_N_mm p_mm q_mm '
      'cost_improve_mm cost_avoid_mm R_mm N6_positive_mm N6_negative_mm N6_abs_mm '
      'oracle_positive_mm oracle_negative_mm D_A_mm T_off_mm D_off_mm N_A_vs_C_mm '
      'u_off_mm v_off_mm a_A_mm b_A_mm R_A_mm absD_A_mm absY_A_mm S_acted '
      'empty_double_fallback windows D_A_status').split()

MTR scope imports, not the other model’s own amendments in toto

### 10.3 MTR substitutions
1. **Mode outputs and storage.** MTR's evaluation output has 64 query trajectories and a 64-way softmax over their scores, of which NMS keeps 6. Each ledger stores, per action: the 64 post-softmax probabilities in query order, the 64 query trajectories (first 30 frames, xy), and the identities and order of the 6 NMS-kept queries in that packing. Any compact storage keeps at least these.
2. **Top-1.** Top-1 is the query with the highest stored post-softmax probability; at an exact tie, the lowest query index; computed outside the model from the stored 64-way vector. The integrity check of section 2.1 compares the stored Top-1 with this rule, and the 64 probabilities must be finite and sum to one within 1e-6. The label-free check of the MTR design page r9 (the trajectory computed outside the model equals the highest-scored of the model's 6 returned trajectories on every development original) is retained as follows: where the highest probability is unique, the model's highest-scored returned trajectory must equal the trajectory of that query; at an exact tie, the model's returned winner must be one of the maximising queries and the ledger's Top-1 must be the lowest maximising query index. The NMS identities and order actually returned are stored per packing (item 1).
3. **Per-action differences.** e(a) uses the Top-1 query trajectories of the two passes over the 30 scoring frames. The coordinate line and e6(a) are taken over the 64 query trajectories compared query index by query index.
4. **Reach.** The margin and the largest probability difference of section 3 are taken over the stored 64-way vector.
5. **Readings on kept trajectories.** minADE@6 uses the 6 trajectories kept in each packing; the probability-weighted ADE uses all 64 probabilities without renormalisation. Both are covered by the exact comparison of section 5A only ; they have no a-priori bound.
6. **Changed-batch failure.** This section replaces the remedy of the MTR design page r9 (switching evaluation to single-sample when the changed-batch line fails) and its two undecided packing candidates. If the coordinate line fails, the comparison does not enter scientific reading until the cause is found, the failed comparison is kept, the certificate ledger is not promoted to the registered ledger, and any change of the formal packing is the owner's ruling. For packing comparisons it also replaces the identical-Top-1 condition of S4(b) of the MTR determinism deviation: Top-1 changes are counted under section 3 of Amendment 03 r10 and do not fail a comparison by themselves; the investigation and coordinate thresholds of S4(b) stay. The other label-free checks of r9 (all development originals, future-field masking and its synthetic independence check, forward determinism, designated run and checkpoint receipts) are retained.
### 10.4 Outside these clauses
MTR on WOMD is registered with MTR's WOMD readings; these clauses carry over when that registration is written, disclosing what is known at that time. Any MTR held-out certificate ledger is decided at MTR's 7b step with the held-out registration.

Packing amendment scientific text imported only within applicable scope

## 2. Integrity and per-action difference
1. **Integrity (both passes of every packing comparison, every action).** Keys, window, action identity and type, slot and candidate index are identical between the two passes; the six probabilities are finite and sum to one within the registered 1e-6; modes are compared index by index; the stored Top-1 equals the first maximum recomputed from the stored probabilities. Any failure stops that comparison for that seed.
2. **Per-action difference.** For each action a, e(a) is the mean over the 30 scoring frames of the Euclidean distance between the Top-1 trajectory of the formal ledger and the Top-1 trajectory of the certificate ledger, in millimetres, with Top-1 chosen in each ledger by the first highest mode probability (v1.0, line 308). When the two Top-1 indices differ, e(a) is computed from the two selected trajectories.
3. **Six-mode difference.** For each action a, e6(a) is the largest, over the six mode indices, of the 30-frame mean Euclidean distance between the same-index trajectories of the two ledgers, in millimetres.
## 3. Top-1 changes in packing comparisons
For each packing comparison, the reference pass is the formal ledger and the comparison pass is the other packing. Every action whose Top-1 index differs between the two passes is counted for that comparison, reported with its top-two probability margin in each pass and the largest absolute difference of its six mode probabilities. A Top-1 change does not by itself fail the comparison. A change for which the reference margin exceeds twice that largest difference cannot arise from consistent data (if Top-1 moves from mode i to mode j, the reference margin is at most |p_i − p'_i| + |p_j − p'_j|); it is an integrity failure under section 2.1. For the formal-versus-certificate comparison, the changed actions enter e(a) and every bound of sections 4 and 5; the certificate and the bounds use this comparison only.
## 4. Best-action certificate
Gains are taken from the stored scoring of the formal ledger, on the registered scoring support. For each scorable window with at least one legal replacement, let a* be the replacement with the largest gain (ties as registered). The window's best action is certified as identical under both packings when, for every other replacement b, the gain of a* exceeds the gain of b by more than e(a*) + e(b), and the gain of a* exceeds e(S0) + e(a*), where S0 is the original input. A window whose stored best is to abstain (no replacement with positive gain) is certified when every replacement b has a gain below −(e(S0) + e(b)). Report per system the number of certified windows, the number of scorable windows with at least one replacement, the number of windows with no replacement (structural, outside the denominator), and the day-weighted certified share; for the remaining windows report the number of competitors within the bound. Where both ledgers are scored (section 5A), the per-window best action of each ledger (a replacement or abstention, with the registered tie order) is also recorded, and a certified window whose two best actions differ is an integrity hold under section 5A item 7. Where the certificate-ledger scores are unavailable, a window enters the certified count only when the rigorous enclosure of section 6 (axis 1), built from the enclosed action losses, satisfies every strict inequality above, including the comparison with abstention; otherwise it stays in the denominator and outside the count. The same validated status governs the certified-source branch of the transfer bound in section 5 item 3.
## 5. Bounds on the readings
1. **Covered readings.** For each seed and for the common-support three-system mean: H (replacement headroom); full-window U of R_swap and of the three fitted policies in their primary registered variants (tuned H_cv, G_direct and P_del, nested out-of-fold, as in the positive control of v1.0 line 36); and theta1 to theta4, as registered in v1.0 (lines 20, 32 to 35, 36, 43 and 81 to 85); and the six registered cross-seed best-action transfer directions. No other reading has an a-priori bound under sections 4 and 5 or a statement on axis 1 of section 6; in particular the fixed-threshold and forced policy variants, probability-weighted readings (B4, P7.7), minADE-based readings, rank correlations, additivity fits, regret and conditional means. The readings that are computed exactly under both packings are listed in section 5A item 4.
2. **Per-window bound beta_w** (stored gains; each fitted policy's choice held fixed). A fitted policy's abstention contributes 0 to that policy's U and theta values and to their bounds; a window with no legal replacement contributes 0 to H, to every U and to their bounds. H on a window with at least one legal replacement always takes the bound of its row, also when its formal value is 0. The theta values are taken on the fired windows of the corresponding policy and extended by zero over the registered full support.
| Reading | Per-window value | beta_w |
|---|---|---|
| H | max(0, max over legal replacements r of g(r)) | e(S0) + max_r e(r); 0 when there is no legal replacement |
| U of a fitted policy (H_cv, G_direct, P_del) | g(a) of the stored chosen action a, 0 on abstention | e(S0) + e(a); 0 on abstention |
| U of R_swap | exact uniform mean of g(r) over the legal replacements | e(S0) + mean_r e(r) |
| theta1 | g of the P_del chosen deletion | e(S0) + e(a) on P_del-fired windows |
| theta2 | chosen deletion minus the uniform mean over the 31 slot deletions, on P_del-fired windows | e(a) + mean over the 31 slots k of e(del_k) |
| theta3 | G_direct chosen replacement minus the mean over all candidates of the same slot row o | e(a) + mean_c e(c) |
| theta4 | G_direct chosen replacement minus the deletion of the same slot o | e(a) + e(del_o) |
   Here g(x) is the stored gain of action x relative to S0 on the 30-frame mean displacement loss; the bounds follow from the triangle inequality, and in a difference of two gains on the same window the S0 term cancels. For the three-system mean, the three seeds' day contributions are paired and averaged first, and beta of a day is the mean of the three seeds' beta of that day.
3. **Transfer directions.** For an ordered pair src to dst and each window with at least one legal replacement, take a* as the stored best replacement of src when its best gain is positive (branch A), and abstention, value 0, otherwise (branch B); windows with no legal replacement have value 0 and beta_w = 0. If src's best action is certified (section 4), beta_w = e_dst(S0) + e_dst(a*) in branch A and 0 in branch B. Otherwise beta_w is the largest change over a superset of the choices src could make under the other packing. Branch A: each replacement c, including c = a*, with g_src(a*) − g_src(c) ≤ e_src(a*) + e_src(c) gives |g_dst(c) − g_dst(a*)| + e_dst(S0) + e_dst(c); when g_src(a*) ≤ e_src(S0) + e_src(a*), abstention gives |g_dst(a*)|. Branch B: keeping abstention gives 0; each replacement c with g_src(c) ≥ −(e_src(S0) + e_src(c)) gives |g_dst(c)| + e_dst(S0) + e_dst(c). This is the construction used for AutoBot. A direction involving a seed that failed the integrity checks or the coordinate line is not certified.
4. **Per-day bounds.** For each covered reading, beta_w is aggregated to the vehicle-day by the reading's registered weighting (window, then recording, then vehicle-day), giving beta_d.
5. **Band status and reproduction first.** Each covered reading falls in exactly one class before any range is computed: (a) no band is registered for the quantity (point only; the three-system H); (b) a band is registered and its stored result is unusable for a reason recorded by the band function; (c) a band is registered and the stored band artefact is missing; (d) a band is registered and its stored result is usable. In class (d) the band is first recomputed from its day values y_d with the registered band function (studentized city-stratified day resampling, B ≡ 1, 10,000 resamples, seed 20261021): estimate theta, standard error se, q, both ends and the resampling-index digest must equal the stored band (relative 1e-12; digest bit-identical). Class (c), and a class (d) band that does not reproduce, stop the step; day values, city mapping and resampling index are not changed to make it reproduce.
6. **Strict range.** With n_c days in city c, N = sum of n_c and w_c = n_c / N:
   - b = sum_c w_c · mean_{d in c} beta_d (it equals the reading's aggregate bound);
   - S = sqrt( sum_c w_c^2 · sum_{d in c} beta_d^2 / (n_c (n_c − 1)) ), a bound on the movement of se;
   - for each registered resample r: b*_r and S*_r are the same formulas on the drawn days, and t*_r and se*_r are as computed by the band function; the existence condition of item 7 is checked first, and only when it holds is Delta_r = (b*_r + b + |t*_r| · S*_r) / (se*_r − S*_r) computed;
   - at the band function's own order index (zero-based 9,874 of 10,000): q_hi = ord(|t*| + Delta) and q_lo = ord(|t*| − Delta, floored at 0);
   - range of the upper end: [theta − b + q_lo (se − S), theta + b + q_hi (se + S)]; range of the lower end: [theta − b − q_hi (se + S), theta + b − q_lo (se − S)]; range of the point: [theta − b, theta + b].
7. **Existence (class (d)).** The band function declares a band unusable when the original standard error or the standard error of any single resample is not positive. Existence under the other packing is certified when se > S and se*_r > S*_r for every one of the 10,000 resamples; then every standard error stays positive under any admissible perturbation. Otherwise existence is not certified for that band, no Delta_r is computed, and the step stops for that reading with the number of resamples with se*_r ≤ S*_r.
8. **Reading.** For each comparison that the registered reading makes (the point, and in class (d) each band end, against 0 and against Delta, under the registered equality convention, v1.0 lines 384 to 389), the comparison is unchanged when its registered predicate takes the same value at every point of the corresponding range. A class (d) reading is certified unchanged when existence is certified and every such comparison is unchanged. A class (a) or class (b) reading is certified unchanged on the point only when the point and its range are defined on the registered support and every applicable point comparison is unchanged; otherwise the point, b and the status "the bound does not establish invariance" are reported. In class (b) the band is reported as unavailable under the formal packing with its recorded reason in either case, and no statement is made about its ends. Delta is the registered Delta_WF computed from the formal ledgers and locked as registered (v1.0, line 312); it is not recomputed from the certificate ledgers, and the bound on its own movement (0.01 times the mean over the three seeds of the day-equal-weighted mean of e(S0)) is reported descriptively. A three-system mean involving a seed that failed the integrity checks or the coordinate line is not certified. Any reading that is not certified is reported with theta, se, q, b, S, q_lo, q_hi and the ranges, as available.
9. **Scope sentence.** The bounds hold with each fitted policy's choices and with Delta_WF fixed.
## 5A. Exact comparison under both packings (development)
1. **Same access.** In the registered development label access in which the formal ledger of a seed is first scored (v1.0, line 327: after the usability gate F3 on the matched subset, "按登记打分"), the certificate ledger is also scored, by the same registered scoring code, on the same windows and support. The access-log entry names both ledgers.
2. **Order and independence.** The formal scoring is completed first, and its outputs are written to disk with their digests recorded before the certificate ledger is scored. The access is the formal scoring's access. A failure of the certificate scoring does not change, delay or invalidate any formal output, does not use up or repeat the access, and is reported with its cause; no further label access is made for the certificate ledger without the owner's ruling. The integrity checks and the coordinate line (label-free) are settled before the access. Each seed's access writes and digests, separately for the formal and the certificate ledger with its own receipt or failure state, only what that access can produce: the per-action losses and gains with their identities, and for each loss an error radius given by a bound derived from the registered scoring code and its precision and recorded with the code. The error radii are written after the formal outputs and their digests, under their own receipt or failure state. A failure to compute or write them makes unavailable only the rigorous enclosures that rest on them: axis 1 of section 6 is "undetermined" for the readings concerned, and the windows concerned enter no enclosure-validated certified count (section 4); it does not change, delay or invalidate any formal output or the formal receipt, does not use up or repeat the access, and is reported with its cause. Products that need later inputs (fixed policy actions and thresholds, supports and memberships, day series, three-system means, transfer readings) are derived afterwards from those stored primitives, after the registered locks and selections and in their order, and are bound by digest to them and to the registered index bundle; this needs no further label access. A certificate-side failure never blocks the formal receipt.
3. **What stays on the formal ledger.** The usability gate F3 is decided on the formal ledger; certificate-ledger values of its quantities are reported descriptively. Policy training labels, fitting, threshold and B* selection and the single registered policy run use the formal-ledger scores only, as the policy registration takes its labels from the predictor's ledger and scoring. Certificate-ledger outputs are subject to the same visibility deadlines as formal outputs: no certificate-ledger policy gain is computed or seen before Delta_WF is locked and before the registered policy selections are frozen. The fifteen noise-control reads of v1.0 line 280 are unchanged; the certificate scoring is not one of them and adds none.
4. **Scope of the exact comparison.** The exact comparison covers every registered first-round reading that is computed from the scores of the main development ego ledger and from stored inputs the registration already permits: the oracle and headroom readings, the policy readings with their components, the theta family, the descriptive, additivity, rank and transfer readings, and the probability-weighted and minADE readings. It does not cover readings that rest on separate ledgers, which keep the formal packing and are not dual-scored here: the noise-control arms (their perturbed-input forecasts and their fifteen accesses, v1.0 lines 268 to 280) and the non-ego oracle (its own target, action universe and ledger, v1.0 lines 116 to 132). Extending dual scoring to either needs its own registered basis.
5. **Fixed choices and the estimand.** Each covered reading is computed a second time from the certificate-ledger scores with every fitted policy's choices and thresholds, every support and membership (including conditional domains such as H > 0 windows), and Delta_WF taken from the formal-ledger computation. No policy is refit and no second policy run is made. The result is a paired sensitivity of the registered reading on the formal support, and is stated as such.
6. **Report.** For each covered reading, in its native units: the formal value, the certificate value and their difference; both bands where a band is registered; and, for each registered comparison (against 0 and against Delta, under the registered equality convention), whether it takes the same value under both packings. States without a numerical difference are reported as such, not as agreement: undefined in one or both packings (for example a rank correlation with all gains tied, or a band that loses an endpoint), with the reason; no applicable predicate; missing or corrupt artefact. Any summary "largest observed difference" is taken over a named set of readings in millimetres only.
7. **Integrity check against the a-priori bound.** For each reading of section 5 item 1, in the precision of the registered computation: the absolute point difference |theta_C − theta_F| against b; each available certificate-ledger band end x against its strict range [L, U], on both sides (L − x and x − U); and a certified existence against the usability of the certificate-ledger band (a discrete check). Any apparent excess, however small, or an unusable band where existence was certified, is an integrity hold: both outputs are kept and may be shown diagnostically; the certificate of sections 4 and 5 and every statement resting on it are withheld from publication; the hold is investigated before any reading of that seed is published. The investigation may use the rigorous enclosure of section 6 (axis 1); a hold whose sign it cannot settle stays withheld. The absence of an apparent excess is reported as "no discrepancy detected at the precision of the computation", not as a proof. This check detects identification, scoring or bound errors; it is not the basis of any published bound when the exact comparison is available.
8. **Primacy.** The formal ledger remains the registered reading in every analysis and in every selection. A reading whose registered comparison differs between the two packings is reported under both packings as depending on packing; the formal packing is not changed after this comparison is seen.

Signed MTR Annex W

## Annex W. WOMD registration — separate signature scope
**Independent Signature B scope.** Signature B establishes the scientific registration in this annex, with the explicit imported definitions below; implementation, scoring and label access require later release. Signature A is neither a prerequisite signature for these definitions nor a substitute for B. A reader of B can identify its editing, outputs, designated fits, order comparison, packing and access scope here without treating nuPlan run paths or gates as WOMD evidence.
- **Edit and output definitions imported from §3's compact-edit and output-binding paragraphs and §3.1:** fix the native/candidate membership before editing; compact deletion removes the outgoing object, shifts the remaining objects and false-mask pads the tail, without admitting a new object. Compact replacement shifts the remaining objects and appends the specified outside candidate. Keep object histories, masks and positions together. Store 64 raw-query trajectories/probabilities and the actual six NMS-returned IDs/order per forward; full-64 probability Top-1 uses the signed lowest-raw-ID tie rule. Probability-weighted ADE uses full 64 and minADE uses actual retained six. N6/S share the stated 36-column F0; uncertainty, native-mode placebo and projection use §3.1's adopted per-use definitions, including the independent no-action baseline when outside the six.
- **Designated WOMD fits:** seeds 20261006, 20261007 and 20261008 each use the final checkpoint at completion of epoch 40 of their predesignated WOMD run, preserving attempt lineage, as adopted in §4. This imports the scientific designation, not the nuPlan source/archive paths in §4's table. WOMD target paths, run identities, actual-consumption evidence and source/archive checkpoint receipts belong to the actual WOMD delivery. No result-based selection or replacement run is introduced.
- **WOMD order comparison:** incorporate C08 §4 item 6 and CL197 §3A for each seed's eligible WOMD analysis. For each window and occupied slot, remove that object, compact the others and restore that same object to the last occupied slot, changing order but not content. Report scene-equal mean signed gain, mean absolute gain and mean of within-window maxima beside best deletion/replacement under the inherited rules. This is the WOMD order comparison, not the nuPlan seed-07/timing-list writeback scope.
- **Packing and covered readings:** carry the signed MTR design's §§10.1–10.3 clauses into WOMD through §10.4: formal consecutive groups of 128 actions within each window with the actual partial tail and no companion rows, plus a separate one-action certificate ledger. Apply the stored 64-query/actual-six substitutions, coordinate discrepancy disposition and formal-ledger primacy. The imported Amendment 03 §5A scope covers main ego-ledger oracle, policy/component, theta, descriptive, additivity, rank, transfer, probability-weighted and minADE readings as applicable to this annex; preserve its narrower a-priori-bound scope. Noise and non-ego separate ledgers remain outside dual scoring. Use WOMD scene support, weighting and its own registered scale/dispositions, not nuPlan day weights or Delta_MTR.
- **Order and access boundary:** formal primitives precede certificate primitives with separate receipts in the same later-released per-seed process/access. Fitting, fixed choices and derived comparisons follow from permitted stored primitives at their registered stages, with formal choices/support fixed for certificate sensitivities and no certificate refit. C12's one-process-per-seed rule governs the combined authorized WOMD reading; no import of nuPlan's fifteen separate noise accesses is made. Preserve the WOMD prerequisite gates, eligible-seed and failure dispositions. §7's nuPlan B4 extra native-anchor scalar and its two exploratory panels are not imported into B.
B also covers the membership prescription, local nested fitting, W4/W2/W1/W3 hierarchy, scene resampling, placebo and coordinate-first longitudinal-bias clauses below; noise definitions and ordered language import §8.6.3–4 with WOMD substitutions. It does not claim transport of fitted nuPlan coefficients. B's signing declaration is §12.B. This candidate itself remains unsigned.
### W.1 Population, exposure and source-by-source mapping
WOMD remains a separate cross-dataset replication with local nested refitting. The paper may say “The incremental pattern recurred after calibration and policy fitting within WOMD scenario folds”; it may not infer that a fitted nuPlan policy transferred without adaptation. This differs from the frozen-policy held-out nuPlan application in §8.6.2.  Use the registered evaluation shard population and eligible ego-centered scenes, one window per scene, anchor raw frame 20, 21 history frames and 60 future prediction frames, with the first 30 future frames for the three-second score. Preserve qualification and native preprocessing exclusions with reason counts; the final eligible scene count is a later authorized output, not assumed to equal the input inventory. Scene-equal weighting replaces vehicle-day weighting.  ( §§0,2,4) ( §11)
**Prescribed training membership and order.** The existing owner-approved CL829/CL211 rule binds MTR WOMD training to the physical objects corresponding to CL211's 486,484 records, in the actual AutoBot WOMD formal-training order. Match physical identity by (scenario_id, center_objects_id), not positional record keys. The 507 extra constructed rows are excluded from the frozen training list; existing constructed data are not rebuilt or modified by this rule. This prescription is distinct from later evidence of actual MTR consumption: the training delivery must bind the physical-identity-to-MTR-row mapping, order and run receipts. No present claim is made that consumption has been verified.
| Source | Carry/substitute/omit and scientific consequence |
|---|---|
| C08 original registration §§0–4, items 1–8 | Carry input/identity checks, native-versus-constant-velocity usability, E/H/Hdel/W/random/boundary/ratios/concentration, full and held-cell additivity, D/U1/U32/Uall, order controls, usable-fit pairs and exploratory CausalAgents comparison. Substitute MTR K=31, output conventions and own designated checkpoints. Training hyperparameters/epoch counts are those of signed MTR, not AutoBot's 100 epochs. |
| C09 Addendum 01 | Carry the trajectory-filter target definition and disclosure that official tracks-to-predict is not the training target selector. Retain build-time hash-seed provenance; omit the void pilot estimates and old byte-match claim. |
| C10 Addendum 02 | Disclose the corrected AutoBot precedent (486,484 records, replacing the old 25.5% estimate); do not claim it measures MTR's produced data or optimizer updates. MTR's prescribed membership and order are fixed by the CL211 rule above; its actual consumption and update count remain training-delivery evidence.  |
| C11 Addendum 03 | Carry per-seed seed/hash/data-order identity principle and exclusion of void attempts. Its AutoBot run IDs are historical, not MTR designation receipts. |
| C12 Addendum 04 items 9–10 | Carry matched-search, retest and option C with scene aggregation, full-universe random numbering, same-scene matching and three-passer branch requirement. Substitute 31L and √31, N1b U32 prefix 992, and MTR query storage. |
| C12 item 11 | Carry partial H rank correlation controlling native errors/L and stratified correlations for usable pairs, with empty/constant exclusions. Point-only. Separates marginal window difficulty from action portability. |
| C12 item 12a | Carry donor/sign/rotation placebo constructions, separate replacement/native-mode action sets, declared numerator and denominator populations and arithmetic mean of per-fit ratios. Use §3.1's actual native NMS-six population with an independent no-action baseline and raw-query identities. A donor ratio is not a fraction caused by the true future. |
| C12 item 12b | Carry heading-aligned bias profiles, speed/acceleration strata and distinct scene-equal evaluation versus record-equal training summaries; use the full-64 probability-weighted trajectory defined below.  Training figures require their separate permission; this draft reads neither. |
| C12 item 13 | Carry C-train and C-eval as different comparators, defined below. Their difference describes calibration-source sensitivity, not selection. |
| C12 item 14 | Carry N6/S(F0), CG/C, N1–N5, S_donor, M1/M2/N6-1se with own-model fits, original exclusion sets/grids and no post-result reselection . Omit T1/T2, offset bank and excluded S variants. |
| C12 item 15 and §§7–8 | Carry W4/W2/W1/W3 hierarchy, separate 95% endpoint bands, passing-seed fallback and ordered language; preserve one authorized evaluation read per seed after preparation. Original P1–P15 and nuPlan forecasts remain attributed historical predictions, not forecasts elicited for MTR. |
CausalAgents remains exploratory: signed outgoing and incoming row/column effects, matched-distance and full-candidate variants, and absolute effects use the C08 definitions and 95% scene intervals. Preserve selected-versus-unselected directions and the correction to the outgoing absolute-effect convention; do not use an internal signal label as the paper's endpoint verdict.  ( §4.8)
**Item 12b: full-distribution longitudinal bias.** For each evaluated time t, first form the mean native trajectory coordinate mu(t)=sum over q=0,...,63 of p_q times x_q(t), using the complete stored native softmax probability vector, without renormalization or NMS truncation. Then compute the longitudinal positional error of mu(t) using the inherited heading-aligned coordinate/sign convention and the target position at that time. Summarize its longitudinal bias at 1, 2 and 3 seconds beside signed Top-1 and constant-velocity predictions with the inherited strata and weighting. Use this identical coordinate-first definition in the training and evaluation profiles. A probability-weighted ADE averages norms/errors and cannot stand in for this mean trajectory; a six-query unnormalized coordinate sum is not used.
Disclose before MTR signature that the AutoBot development results and CL800 reading in §2 were known, as were the endpoint hierarchy and noise-language precedents. The original WOMD registration's “no evaluation results known” statement describes its historical signing time, not this draft's time. The signer records AutoBot WOMD endpoint/noise outcomes and relevant Wayformer results separately in §12.B according to actual knowledge at signing; no historical statement here substitutes for that declaration and no outcome is inferred from a filename or training status. [C12 version history,§§0,7]
### W.2 Baselines, eligible seeds and scale
Each designated fit receives the paired native-model minus constant-velocity error comparison, with the inherited 95% upper bound strictly below zero required for usability. Report every seed's outcome; failed-fit error quantities are archived without scientific interpretation. Analyze pairs only when both fits pass .  ( §4) ( §7 equality table)
C-eval is fitted within the nested evaluation folds, not on training records: scene fold = integer SHA256("womd-fold-v1|" + scenario_id) modulo five. Each excluded-fold set fits P10 signed residual medians on its remaining replacement-eligible scenes, with P3 fallback; empty P10 and P3 is failure, not zero correction. Apply calibration to the full eligible scene support. Fit N6 and S separately using their prescribed cross-excluded residuals and own parameters; incremental gains are zero on abstention and nonreplaceable scenes while calibration remains.  ( §§5–6)
C-train uses each MTR fit's WOMD training ego records with speed at least 0.5 m/s, record-equal coordinate/time medians within training-speed deciles. It leaves evaluation speeds below 0.5 m/s uncorrected. A required training bin with fewer than five records or nonfinite values is not silently replaced by zero. C-train minus S0 therefore measures transport of a training-derived correction; it is not C-eval.  ( §5)
Define Delta_MTR_W = 0.01 times the mean native scene-equal Top-1 ADE over the usable designated fits, on the final eligible evaluation scenes including L=0. Calculate it after all seed usability dispositions and before endpoint bands/statuses; hold it fixed thereafter. Its sampling error is not included in the endpoint bands. Keep this WOMD scale separate from nuPlan Delta_MTR and the wrapper's m. After the usability dispositions, compute the wrapper scale m from permitted stored native summaries: use seed 07 if usable, otherwise the lowest-numbered passer, or 07 for archive-only if none pass. This adds no access.   ( §§1–3,7)
| Usable registered seeds | Reporting |
|---|---|
| Three | Average the three gains within each scene, then resample scenes; report individual fits beside the aggregate. Noise wording requires its further numerical premises. |
| Two | Average those two within scene; explicitly say “two of three registered seeds passed” wherever the aggregate is used. W1–W4 statuses are permitted. Noise search/retest joint wording is not applicable; missing incoming sources are not replaced. |
| One | Report that fit's numerical descriptions. Delta_MTR_W and combined quantities are NA; W1–W4 are undetermined. Do not apply combined descriptive or replication sentences. |
| Zero | Report usability results, combined quantities/Delta NA, noise readings not applicable and other readings NA. |
This table follows C12 §7; it is not a license to drop a failed fit from a three-fit claim.
### W.3 Endpoint-specific uncertainty and ordered language
| Endpoint | Role and positive-gain definition | Rival explanations and paper consequence |
|---|---|---|
| W4 | Primary: J(C-eval)−J(N6) | Learned one-forward correction beyond fold calibration versus calibration sufficiency; positive evidence extends this correction result to these WOMD scenes. |
| W2 | Key secondary: J(N6)−J(S(F0)) | Added value of the selected-action bundle versus one-forward correction; negative evidence favors N6, not a universal claim against context selection. |
| W1 | Secondary: J(C-eval)−J(S(F0)) | Total selection bundle beyond calibration versus calibration sufficiency. It cannot isolate incoming-agent choice. |
| W3 | Secondary: J(S0)−J(C-train) | Training-derived correction transfers versus training/evaluation residual mismatch. It says nothing by itself about a context-selection rule. |
Each endpoint receives its own conditional 95% scene-resampling percentile interval, .025/.975, on the shared 20,000 draws and declared passing-fit support. They are not a combined “at least one succeeds” family. W1=W2+W4 on the same support and in each paired resample; interval endpoints are not added. A finite point with an unavailable interval remains numerical but has no endpoint status.  ( §7)
In the following ordered table g,l,u are that endpoint's full-precision point and bounds, and Delta is Delta_MTR_W. These are the governing A–E branches translated into English.  ( §7)
| First applicable state | Condition | W4/W1/W3 language | W2 language |
|---|---|---|---|
| A | l>0 and g≥Delta | “The gain is positive and its point estimate reaches Delta.” Do not claim a lower bound of Delta. | “S exceeds N6, and the point estimate reaches Delta.” |
| B | l>0, g<Delta, u≥Delta | “The gain is positive, its point is below Delta, and gains at least Delta are not excluded.” | “S exceeds N6, with point advantage below Delta; an advantage at least Delta is not excluded.” |
| C | l>0 and u<Delta | “There is a positive gain, with upper bound below Delta.” | “S exceeds N6, but the upper bound on its advantage is below Delta.” |
| D | l≤0 and u<Delta | “A positive gain was not shown; gains at least Delta are excluded by this interval.” If u<0, add “the policy is worse than its comparator.” | “The upper bound on S's advantage over N6 is below Delta.” If u<0, add “N6 exceeds S.” |
| E | l≤0 and u≥Delta | “The comparison is unresolved.” | “The comparison is unresolved.” |
In A, W1 may additionally say that gain of this directional-prior selection policy over evaluation-fold calibration recurred on WOMD; W4 may say this for the one-forward fixed-step correction. Other states do not use that replication wording. In MTR these remain secondary, checkpoint-conditional observations, never AutoBot confirmation. State D includes wholly negative intervals and must not conceal that harm.  ( §7)
### W.4 Original 2,000 draws, addendum 20,000 draws and descriptive branches
Preserve the original items 1–8 at 2,000 scene draws, PCG64(20261115), common index rows across fits. The addendum's items 9,10,12–15 use 20,000 rows: first generate (2000,n), continue the same generator for (18000,n), preserving the exact original prefix and scene ordering. This extends the draw count, not the number of independent scenes. Original items retain their inherited missing-value handling; an undefined required addendum draw makes that quantity's band NA. All scene intervals assume independent scenes and condition on the stored fits.  ( §4) ( §§1–3,7)
Noise means and ratios use nominal 98.75% scene bands; ordinary cross-fit item 7 retains 95% primary and nominal 98.75% auxiliary bands on its original prefix, with its transfer ratio point-only. Noise cross-window ranks and three-fit arithmetic means are point-only; H′/H is point-only. Descriptive policy contrasts and permitted bias means use 95%; combined N6−M1 and M2−C-eval additionally show 98.75% from the same rows. Small reported cells with at most four units disclose counts instead of quantiles.  ( §§1–3,7)
For WOMD noise, use §8.6.3–4's exact branch order with scene means, three usable seeds, the same six-band completeness rule for search, and the WOMD integrity dispositions. Add “treating scenarios as independent” inside the high/low search sentence's band parentheses and the retest 80%/half lower-limit parentheses. The low-retention retest sentence ends “(nominal 98.75% bands, treating scenarios as independent).” The √31 sentence and negative-witness diagnostic sentences do not acquire this phrase. Unlike the nuPlan wrapper's stop on confirmed zero perturbed H, WOMD's specified zero-headroom case yields dependent ratios/bands NA while independent quantities remain; integrity failures still stop interpretation.  ( §§1–3)
Carry these additional ordered descriptive readings: N6−M1 at 95% favors the layer-axis direction if l>0, the full predicted direction if u<0, and is unresolved otherwise, with matched firing and step size. M2−C-eval at 95% describes that donor policy's gain/harm/unresolved interval, without attributing N6's source of benefit; donor substitution can change fitted model and membership. Compare the combined 98.75% category and mark level-dependent if different, retaining the 95% reading; absent auxiliary band is labeled unavailable. N6−M2 and N6-1se−N6 remain descriptive numerical contrasts.  ( §7)
For the bias profile, apply C12 §7's order: any required empty/at-most-four cell makes the combined reading NA; positive evaluation and training mean bias with training/evaluation ratio at least 0.5 supports the same-direction/at-least-half sentence, ratio below 0.5 supports same-direction/below-half; nonpositive evaluation mean reports that fact without a ratio, and positive evaluation with nonpositive training reports the differing signs. For donor placebo ratios, each action set separately states whether the mean per-fit ratio reaches 0.5 or does not; NA gives no sentence. None is a causal-share statement. Historical P1–P15 probabilities remain historical and are not scored as MTR forecasts.  ( §§4,7)
### W.5 Inputs and reader boundary
Prepare and identify prediction ledgers before the separately released evaluation join. The WOMD precedent combines authorized native, policy and noise computations in one evaluation-label process per seed; aggregate cross-fit quantities later from permitted keys and action ADE scalars. Do not transplant nuPlan's fifteen noise accesses into WOMD. Do not persist future coordinates or per-frame error vectors. Signature B establishes this annex's scientific registration, including the WOMD packing and covered readings explicitly stated at the start of Annex W. Implementation and reader/label-access release follow separately. The nuPlan B4 additional scalar scope remains confined to A and does not extend to WOMD. This unsigned preparation does not authorize implementing or using the reader.   ( §§1–3,8) ( §10.4)

Planned Wayformer nuPlan replication, selected rows

| S(F0) | S:73–79；R:64；F2:32–35 | 改。独立重拟 F0 岭及 α、λ、τ。先验 λr̂，伪目标 Y₀−λr̂，在 31L 菜单取首个最佳；过门把该动作相对原生的位移加到校准预测。 | 是 |
| N6-1se | R:123–125,207–211；F2:34 | 同。复用选中 N6 行零扩展 float64 窗增量，以 fsum 求录制均值，再以 fsum 对有窗录制求日均值；含全零日，按绑定的日索引递增组成连续 float64 向量。SE=float(np.std(day_means, ddof=1) / math.sqrt(m))。固定选中 α、κ，使用该原行 U*，在 U≥U*−SE 的原 12 行先取最低全窗日等权出手率，再最小编号，零附加容差。m<2 只令此臂及依赖量未定义。 | 是 |
| M1 | M:59；R:121；F2:34,49 | 同。固定本系统 N6 出手窗、步长，换全 r̂ 方向，g=0 保留 N6；无独立拟合。 | 是 |
| M2 | M:60；MF:36；R:121,324–335 | 同。固定本系统 N6 参数，以同 P3 其他车日的秩近邻供体 r̂ 对受体轴重过门；有限性、原索引、平手和 −1 弃权照 O19，标签前封存映射。 | 是 |
| P_diff | R:131–133,174–175；F2:83–91 | 改。每系统采用首份成功封存的 P_diff，训练中断按 §5 同种子从第 0 步重来，用本系统原生 J 学习难度；无 dev 表现、阈值搜索或择种。 | 是 |
| W-N6 系统级 | R:135–139 | 同。有限 P_diff 且有去门 N6 动作，在整批以难度降序匹配本系统 N6 的出手数。 | 是 |
| W-N6 录制内 | R:135–141 | 同。每段录制匹配本系统 N6 的名额。 | 是 |
| W-S 系统级 | R:135–139 | 改。同法取本系统 S 的有限去门赢家，整批匹配 S 名额。 | 是 |
| W-S 录制内 | R:135–141 | 改。只在该录制的 S 池内匹配。 | 是 |
| A-S | R:145 | 改。固定 S 自身出手窗，对本窗全部 31L 动作在校准基线上的收益取精确均值。 | 是 |
| N6 − C-med | R:29–36,70–76,99–105；X:226 | 同。主终点，双带，对 0 与 Δ 分别读。按合格日数报严格正日收益数，另报前列正贡献占全部正贡献的份额；零分母计数并记 NA。负责人已确认沿用 P7.6 及本节表后五条计算细节。AutoBot 开发期截尾另标历史。 | 是 |
| S − N6 | R:70–76,99–105 | 同。关键次要，双带，对 0 与 Δ 分别读；保留混合弃权。 | 是 |
| S − C-med | R:72,115 | 同。描述，双带，分别对 0、Δ；同支撑上是前两差之和。 | 是 |
| N6-1se − C-med | R:34,40,207–211 | 同。O3 留出配对点、两种动作率与原网格号，无带。 | 是 |
| N6-1se − N6 | R:34,125–127,207–211 | 同。仅配对点，不据此换主臂。表注 “no band was specified for this contrast”。 | 是 |
| N6 − M1 | R:127,248–266 | 同。描述双带，仅对 0，固定表注。 | 是 |
| M2 − C-med | R:127,248,266–270 | 同。描述双带、固定表注，无方向句。 | 是 |
| N6 − W-N6（系统） | R:139,147 | 同。双带，整批干预次数相同。 | 是 |
| N6 − W-N6（录制） | R:141,147 | 同。双带，录制内匹配开窗率。 | 是 |
| S − W-S（系统） | R:139,147 | 同。双带，整批干预次数相同。 | 是 |
| S − W-S（录制） | R:141,147 | 同。双带，录制内匹配开窗率。 | 是 |
| S − A-S | R:145–147 | 同。双带，相同 S 门下选动作之差。 | 是 |
| N6 分配差 | R:141,337 | 同。W-N6 录制内减系统级，双带只对 0。 | 是 |
| S 分配差 | R:141,337 | 同。W-S 录制内减系统级，双带只对 0。 | 是 |
| C-med − S0 | R:238–244 | 同。点值与计数、原表注，条件句依原条件；不与 Δ 比。 | 是 |
| N6 − S0 | R:238–244 | 同。原生总收益背景；同支撑恒等式核对。 | 是 |
| S − S0 | R:238–244 | 同。原生总收益背景，无带。 | 是 |

WF strata

| O4 盲难度切点 | R:213–215；F2:102 | 改。各系统 P_diff 的有限可替换窗五分位及成员在接标签前封存；随之封存的五分位 × L 计数用 §3 的 Wayformer 开发切点 (0,c₁]、(c₁,c₂]、(c₂,+∞)，替换 F2:102 的 1–26、27–52、≥53。 | 是 |
| O5/O13 P_diff × L | R:43,217,274–284 | 改。L 档用 §3 的 Wayformer 开发切点，替换 R:149、R:284 的 1–26、27–52、≥53；各格与边际各量按自身支持；计数、J、H、校准、两臂动作率及两差，30 窗且 5 日才显示。 | 是 |
| O5/O13 实际 J × L | R:43,149,213–217,274–284 | 改。L 档同上行；唯一连接后算实际 J 分位，独立支撑和同列输出；不以 J 挑窗。 | 是 |
| O8 速度三档表 | R:44,232 | 同。全部合格窗含弃权与 L=0，缺速度单列，逐量套显示门。速度与难度表逐统计量列覆盖、未过显示门及缺失的格。 | 是 |

AutoBot number of actions

def window_actions(arrays, L):
    """Ledger order of swaps and deletions; checks the registered enumeration (o ascending, then i ascending)."""
    kind = np.asarray(arrays['a_type'])
    o, i = np.asarray(arrays['o_slot'], dtype=np.int64), np.asarray(arrays['i_index'], dtype=np.int64)
    s0 = np.flatnonzero(kind == A_S0)
    need(len(s0) == 1, 'window without exactly one S0 action')
    swaps = np.flatnonzero(kind == A_REP)
    dels = np.flatnonzero(kind == A_DEL)
    need(len(swaps) == K * int(L), 'swap count differs from 14 L')
    if len(swaps):
        order = np.lexsort((i[swaps], o[swaps]))
        need(np.array_equal(order, np.arange(len(swaps))), 'swaps not in (o, i) ledger order')
    dels = dels[np.argsort(o[dels], kind='stable')]
    return int(s0[0]), swaps, dels, kind, o, i

AutoBot decisions

    correction, p10, p3, fallback = cmed(arrays, batch.speed)
    baseline = native - correction
    n6_rhat = np.full((n, 30, 2), np.nan)
    n6_rhat[idx] = ridge(arrays, 'n6', features)
    s_rhat = ridge(arrays, 's', features)
    axis = arrays['n6.V'][p10]
    has_axis = (arrays['n6.layer_occupied'][p10] != 0) & repl
    scale = arrays['n6.b_mm'][p10]
    kappa, tau = arrays['n6.kappa'][0], arrays['n6.tau'][0]
    def projection(field, available):
        ip = core.n6_inner(field, axis)
        valid = available & np.isfinite(ip) & (ip != 0)
        c, score, _ = core.n6_corr(np.where(valid, ip, 0.0), axis, scale, valid, kappa)
        return c, score, valid, ip
    n6_step, n6_gate, n6_ready, ip = projection(n6_rhat, has_axis)
    n6_acts = n6_ready & (n6_gate > tau)
    n6_output = baseline - np.where(n6_acts[:, None, None], n6_step, 0.0)
    one = None
    if arrays['n6_1se.defined'][0] == 1:
        on = n6_ready & (n6_gate > arrays['n6_1se.tau'][0])
        one = {'acted': on, 'output': baseline - np.where(on[:, None, None], n6_step, 0.0)}
    g = 1000.0 * np.linalg.norm(n6_rhat, axis=-1).mean(axis=-1)
    m1 = n6_step.copy()
    full_direction = n6_acts & (g > 0.0)
    m1[full_direction] = ((kappa * (scale[full_direction] / g[full_direction]))[:, None, None]
                          * n6_rhat[full_direction])
    m1_output = baseline - np.where(n6_acts[:, None, None], m1, 0.0)
    mapping, map_sha, map_counts = donor_map(core.first_donor, batch, p3, n6_rhat)
    donor_step, donor_gate, donor_ready, _ = projection(n6_rhat[mapping], has_axis & (mapping >= 0))
    donor_acts = donor_ready & (donor_gate > tau)
    m2_output = baseline - np.where(donor_acts[:, None, None], donor_step, 0.0)
    s_gate = np.full(n, np.nan)
    best_swap = np.full(n, -1, dtype=np.int64)
    s_modes = np.zeros((n, 6, 30, 2))
    s_probs = np.zeros((n, 6))
    s0_modes = np.empty_like(s_modes)
    s0_probs = np.empty_like(s_probs)
    menus = [np.empty(0, dtype=np.int64) for _ in range(n)]
    feature_position = dict(zip(idx, range(len(idx))))
    for i in range(n):
        kind, modes, probs = ledger(i)
        s0_modes[i], s0_probs[i] = modes[0], probs[0]
        if not repl[i]:
            continue
        j = feature_position[i]
        chosen = np.argmax(probs.astype(np.float64), axis=1)
        top1 = modes[np.arange(len(modes)), chosen].astype(np.float64)
        swaps = kind == core.C.A_REP
        modes_idx = np.flatnonzero(swaps)
        [(score, best)] = core.pick_dhat(top1, 0, swaps, s_rhat[j:j+1] * arrays['s.lam'][0])
        s_gate[i] = score[0]
        menus[i] = modes_idx
        if np.isfinite(score[0]):
            best_swap[i] = modes_idx[best[0]]
            s_modes[i], s_probs[i] = modes[best_swap[i]], probs[best_swap[i]]
    s_ready = repl & np.isfinite(s_gate)
    s_acts = s_ready & (s_gate > arrays['s.tau'][0])
    s_output = baseline.copy()
    i = np.flatnonzero(s_acts)
    s_output[i] += s_modes[i, np.argmax(s_probs[i], axis=1)] - native[i]
    diff = np.full(n, np.nan)
    diff[idx] = pdiff_scores(arrays, features, pc)
    displacement = {'rows': np.where(s_acts, best_swap, -1), 'acted': s_acts, 'n6_acted': n6_acts,
                    'selected_modes': s_modes, 'selected_probs': s_probs, 's0_modes': s0_modes, 's0_probs': s0_probs,
                    's_output': s_output, 'n6_output': n6_output}
    private = {'S0': native, 'C_med': baseline, 'calibration_fallback': fallback,
               'N6': {'score': np.where(n6_ready, n6_gate, np.nan), 'ungated_step': n6_step,
                      'acted': n6_acts, 'output': n6_output},
               'N6_1se': one, 'M1': {'acted': n6_acts, 'output': m1_output},
               'M2': {'mapping': mapping, 'map_sha256': map_sha, 'counts': map_counts,
                      'score': np.where(donor_ready, donor_gate, np.nan), 'acted': donor_acts, 'output': m2_output},
               'S': {'score': s_gate, 'ungated_row': best_swap, 'acted': s_acts, 'output': s_output},
               'W_N6': matching(batch, diff, n6_ready, n6_acts), 'W_S': matching(batch, diff, s_ready, s_acts),
               'A_S': {'acted': s_acts, 'menus': [menus[i] if s_acts[i] else np.empty(0, dtype=np.int64) for i in range(n)]},
               'P_diff': diff, 'cells': quintiles(diff, batch.excess),
               'n6_pool_counts': {'all_replaceable': len(idx), 'empty_layer': int(np.sum(repl & ~has_axis)),

Cluster / day variance implementation

        h.update(arr.tobytes(order="C"))
    return IndexBundle(cities, indices, h.hexdigest(), seed, replicates)
def ratio_and_se(groups: dict[str, tuple[np.ndarray, np.ndarray]]) -> tuple[float, float]:
    n_total = sum(len(v[0]) for v in groups.values())
    if n_total == 0:
        return math.nan, math.nan
    numerator = 0.0
    denominator = 0.0
    for b, d in groups.values():
        w = len(b) / n_total
        numerator += w * float(np.mean(d))
        denominator += w * float(np.mean(b))
    if not math.isfinite(denominator) or denominator <= 0:
        return numerator / denominator if denominator != 0 else math.nan, math.nan
    theta = numerator / denominator
    variance = 0.0
    for b, d in groups.values():
        n = len(b)
        if n <= 1:
            return theta, math.nan
        w = n / n_total
        residual = d - theta * b
        variance += (w * w) * float(np.var(residual, ddof=1)) / n
    se = math.sqrt(variance) / denominator
    return theta, se
def analyze_effect(rows: list[dict[str, str | float]], *, replicates: int = BOOTSTRAP_REPLICATES,
                   seed: int = BOOTSTRAP_SEED, expected_cities: Iterable[str] | None = None,
                   bundle: IndexBundle | None = None) -> dict:
    ordered = sorted(rows, key=lambda r: (utf8_key(str(r["city"])), utf8_key(str(r["vehicle_day"]))))
    seen_days: set[str] = set()
    raw_groups: dict[str, list[tuple[float, float]]] = {}
    for row in ordered:
        day = str(row["vehicle_day"])
        if day in seen_days:
            raise ValueError(f"duplicate vehicle_day in one effect: {day}")
        seen_days.add(day)
        b, d = float(row["B"]), float(row["D"])
        if not math.isfinite(b) or not math.isfinite(d):
            raise ValueError(f"non-finite B/D for {day}; do not silently drop")
        raw_groups.setdefault(str(row["city"]), []).append((b, d))
    absent = sorted(set(expected_cities or []) - set(raw_groups), key=utf8_key)
    groups = {c: (np.array([x[0] for x in vals], dtype=np.float64),
                  np.array([x[1] for x in vals], dtype=np.float64)) for c, vals in raw_groups.items()}
    sizes = {c: len(v[0]) for c, v in groups.items()}
    theta, se = ratio_and_se(groups)
    base = {
        "n_days": len(rows), "city_sizes": dict(sorted(sizes.items())), "absent_expected_cities": absent,
        "theta_hat": theta, "se": se, "bootstrap_seed": seed, "bootstrap_replicates": replicates,
        "interval_quantile": BONFERRONI_TAIL_QUANTILE,
    }

AutoBot paired summaries

        return mean([loss(labels, action) for action in menu])
    return loss(labels, row['arms'][name])
def theta_contribution(row, labels, name):
    if name in ('theta1', 'theta2'):
        selection = row['p_del']
        if selection is None:
            return 0.0
        selected = loss(labels, selection['action'])
        if name == 'theta1':
            return loss(labels, row['arms']['S0']) - selected
        menu = selection['menu']
        if len(menu) != 14 or len(set(menu)) != 14 or selection['action'] not in menu:
            raise day.IntegrityError('invalid sealed P_del menu')
        return mean([loss(labels, candidate) for candidate in menu]) - selected
    selection = row['g_direct']
    if selection is None:
        return 0.0
    selected = loss(labels, selection['action'])
    if name == 'theta4':
        return loss(labels, selection['deletion']) - selected
    menu = selection['same_slot_swaps']
    if not menu or len(menu) != len(set(menu)) or selection['action'] not in menu:
        raise day.IntegrityError('invalid sealed same-slot G_direct menu')
    return mean([loss(labels, candidate) for candidate in menu]) - selected
def daily(rows, labels, name):
    """Form window, recording and day means on the unchanged eligible population."""
    if name in CONTRASTS and any(arm in rows['unavailable'] for arm in CONTRASTS[name]):
        return None
    grouped = defaultdict(lambda: defaultdict(list))
    metadata = {}
    seen = set()
    record_day = {}
    for row in rows['windows']:
        k = row['key']
        identity = (row['city'], row['vehicle_day'])
        trip = (row['vehicle'], row['date'])
        rec = row['recording']
        if k in seen or metadata.setdefault(identity, trip) != trip or record_day.setdefault(rec, identity) != identity:
            raise day.IntegrityError('duplicate window or inconsistent recording/day grouping')
        seen.add(k)
        entry = labels[k]
        if name in THETA:
            contribution = theta_contribution(row, entry, name)
        else:
            baseline, treatment = CONTRASTS[name]
            contribution = arm_loss(row, entry, baseline) - arm_loss(row, entry, treatment)
        grouped[identity][rec].append(contribution)
    return day.validated([day.Day(*identity, *metadata[identity], mean([mean(x) for x in recs.values()]))
                          for identity, recs in grouped.items()])
def cluster_component(residuals, groups):
    members = defaultdict(list)
    for residual, group in zip(residuals, groups):
        members[group].append(residual)
    count = len(members)
    if count < 2:
        return None
    n = len(residuals)
    return count / (count - 1) * fsum((fsum(part) / n) ** 2 for part in members.values())
def two_way(days, *, theta=False):
    if not days:
        return {'usable': False, 'reasons': ['effect undefined' if days is None else 'no evaluable days']}
    rows = day.validated(days)
    point = mean([row.value for row in rows])
    if not isfinite(point):
        return {'usable': False, 'reasons': ['non-finite point']}
    vehicles, dates = [row.vehicle for row in rows], [row.date for row in rows]
    if any(not group for group in (*vehicles, *dates)):
        return {'usable': False, 'reasons': ['missing vehicle or date']}
    df = min(len(set(vehicles)), len(set(dates))) - 1
    if df < 1:
        return {'usable': False, 'reasons': ['fewer than two effective vehicles or dates']}
    residuals = [row.value - point for row in rows]
    parts = [cluster_component(residuals, groups) for groups in (vehicles, dates, day.signature(rows))]
    if any(part is None or not isfinite(part) or part < 0 for part in parts):
        return {'usable': False, 'reasons': ['missing, non-finite or negative corrected variance component']}
    variance = parts[0] + parts[1] - parts[2]
    fallback = variance <= 0
    if fallback:
        variance = max(parts)
    common = {'df': df, 'components': parts, 'fallback': fallback}
    if variance <= 0 and not theta:
        return {**common, 'usable': False, 'reasons': ['maximum corrected variance component is nonpositive']}
    se = sqrt(variance)
    width = float(t.ppf(.99375, df)) * se
    return {**common, 'usable': True, 'low': point - width, 'high': point + width, 'se': se, 'reasons': [],
            'frozen_zero_width': fallback and variance == 0}
O12 = {
    'N6-M1': 'Descriptive; N6 was the largest of six development variants, and this is not a test of the axis restriction.',
    'M2-C-med': "M2 − C-med is the gain of a whole policy in which the gate is reapplied to a donor window's predicted residual; its action set can differ from N6's and it does not isolate the source of N6's gain. Both registered band procedures condition on the sealed donor assignment.",
}
ZERO_WIDTH = ('The frozen fallback gives a zero-width cluster band because the observed daily contributions have zero '

## Existing matched count comparisons. Derived figures to check.

20261006 S n raw rate day rate 3104 0.6443844717 0.6460219479 omitted fraction rec sys 0.1810567010 0.1997422680
20261006 N6 n raw rate day rate 1349 0.2800498235 0.2794695930 omitted fraction rec sys 0.6115641216 0.6501111935
20261006 W-S / W-N: common, union, overlap fraction, S-only, N-only 1349 3104 0.4346005155 1755 0
20261006 weighted S minus N mass 0.3629629630 W-S vs W-N6 8.6524662194 break even net gain/mass on exclusive for longer arm 23.8384273390
20261007 S n raw rate day rate 2056 0.4268216732 0.4272748057 omitted fraction rec sys 0.3574902724 0.3793774319
20261007 N6 n raw rate day rate 2971 0.6167739257 0.6166438043 omitted fraction rec sys 0.2510939078 0.2706159542
20261007 W-S / W-N: common, union, overlap fraction, S-only, N-only 2056 2971 0.6920228879 0 915
20261007 weighted S minus N mass -0.1885459534 W-S vs W-N6 5.2297139915 break even net gain/mass on exclusive for longer arm -27.7370789366
20261008 S n raw rate day rate 3100 0.6435540793 0.6450617284 omitted fraction rec sys 0.1809677419 0.2006451613
20261008 N6 n raw rate day rate 3015 0.6259082416 0.6249885688 omitted fraction rec sys 0.2510779436 0.2656716418
20261008 W-S / W-N: common, union, overlap fraction, S-only, N-only 3015 3100 0.9725806452 85 0
20261008 weighted S minus N mass 0.0176268861 W-S vs W-N6 2.3342661821 break even net gain/mass on exclusive for longer arm 132.4264627813

Python 3.9.13. Empirical exact on the released aggregate moments apart from binary64 rounding.
--- 20261006
S rec sys rel C 4.980956829691 4.500601928715 var 28.405782294212 rms 5.351310411956 unfavorable bound 2.065124173225 integer days 2.065139252277
N6 rec sys rel C -4.012795291212 -4.151864290637 var 195.939937809710 rms 13.998545567176 unfavorable bound 2.916942992663 integer days 2.916922644548
paired lead at least -0.851818819438 with whole day counts at least -0.851783392271
--- 20261007
S rec sys rel C 4.937353779655 4.081512354181 var 38.676276489297 rms 6.277638173298 unfavorable bound 1.370613980269 integer days 1.370614428221
N6 rec sys rel C -1.624390712490 -1.148201637356 var 56.123399860360 rms 7.506674090144 unfavorable bound 2.367040870149 integer days 2.367035380115
paired lead at least -0.996426889880 with whole day counts at least -0.996420951894
--- 20261008
S rec sys rel C 4.229983609114 4.422184722635 var 15.014934512448 rms 3.879674700344 unfavorable bound 2.386246815703 integer days 2.386262046188
N6 rec sys rel C 1.625883010477 2.087918540551 var 17.807244688136 rms 4.245082039159 unfavorable bound 3.979441795093 integer days 3.979436255022
paired lead at least -1.593194979391 with whole day counts at least -1.593174208834
--- average
S rec sys rel C 4.716098072820 4.334766335177 var 10.498886122624 rms 3.262560346838 unfavorable bound 2.894152030580 integer days 2.894157038108
N6 rec sys rel C -1.337100997741 -1.070715795814 var 27.887300731173 rms 5.287557262761 unfavorable bound 1.439870234603 integer days 1.439857345988
paired lead at least 1.454281795977 with whole day counts at least 1.454299692120
if seed specific weaker guarantee -1.147146896236
speed 20261006 S only at least 1761 N only at least 6 different actions flags at least 1767 fraction of total 0.366825825202
speed 20261007 S only at least 61 N only at least 976 different actions flags at least 1037 fraction of total 0.215279219431
speed 20261008 S only at least 692 N only at least 607 different actions flags at least 1299 fraction of total 0.269669919037


3.9.13 (tags/v3.9.13:6de2ca5, May 17 2022, 16:36:42) [MSC v.1929 64 bit (AMD64)] numpy 2.0.2 deterministic from released MEASURES rounded to 9 decimal places
Complete-policy gains v C, pointwise comparison of global policies. Worst S of three gates versus best N of three. No choosing per window/day.
OBS 20261006 system AR AU BR; R-G; I=0 iff BU equals 6.587884972 -0.431791288 4.500601929 4.932393217 -2.519074331
OBS 20261006 recording AR AU BR; R-G; I=0 iff BU equals 6.587884972 -0.431791288 4.980956830 5.412748118 -2.038719430
FIXED 20261006 S= 6.587884972 4.500601929 4.980956830 N= 1.587364582 -4.151864291 -4.012795291 min max 2.913237347 10.739749263 positive 9
OBS 20261007 system AR AU BR; R-G; I=0 iff BU equals 7.410797142 -0.742812497 4.081512355 4.824324852 -4.072097284
OBS 20261007 recording AR AU BR; R-G; I=0 iff BU equals 7.410797142 -0.742812497 4.937353780 5.680166277 -3.216255859
FIXED 20261007 S= 7.410797142 4.081512355 4.937353780 N= 2.865855322 -1.148201637 -1.624390713 min max 1.215657033 9.035187855 positive 9
OBS 20261008 system AR AU BR; R-G; I=0 iff BU equals 4.972824820 -1.081805154 4.422184723 5.503989877 -1.632445251
OBS 20261008 recording AR AU BR; R-G; I=0 iff BU equals 4.972824820 -1.081805154 4.229983609 5.311788763 -1.824646365
FIXED 20261008 S= 4.972824820 4.422184723 4.229983609 N= 3.135797327 2.087918541 1.625883011 min max 1.094186282 3.346941809 positive 9
OBS average system AR AU BR; R-G; I=0 iff BU equals 6.323835644 -0.752136314 4.334766335 5.086902649 -2.741205623
OBS average recording AR AU BR; R-G; I=0 iff BU equals 6.323835644 -0.752136314 4.716098072 5.468234386 -2.359873886
FIXED average S= 6.323835644 4.334766335 4.716098072 N= 2.529672410 -1.070715796 -1.337100998 min max 1.805093925 7.660936642 positive 9
Mean minimum when choosing separate complete rules per seed 1.741026887
Counterexample with fixed ranked menus, alternative target at window 2, S acts only on 1, W on 2. C=(0,0). Constant over frames.
SYNTHETIC 1 AR AU BR BU I 0.500000000 0.000000000 -0.500000000 -0.750000000 0.250000000
SYNTHETIC -1 AR AU BR BU I 0.500000000 0.000000000 -0.500000000 -1.250000000 -0.250000000
Observed H & d shape: per pair higher L minus lower L, k looks at consecutive L bins jointly
INCREASE H_native 1 0 /3
INCREASE H_native 2 1 /3
INCREASE H_native 3 3 /3
INCREASE H_native 4 3 /3
INCREASE H_native 5 3 /3
MONOTONE H_native all 10 /15; Q3-Q5 9 /9
INCREASE S - N6 1 0 /3
INCREASE S - N6 2 1 /3
INCREASE S - N6 3 0 /3
INCREASE S - N6 4 0 /3
INCREASE S - N6 5 2 /3
MONOTONE S - N6 all 3 /15; Q3-Q5 2 /9
SHARED VEHICLE-DAY MOMENTS. The equality of within-recording and vehicle-day applies only to this sample.
means original less two alternatives 3.866773408 3.600388206 variances, covariance, correlation 84.634202488 103.436490816 80.091696286 0.856007657
one alternative cap, continuous, finite days, best k, remaining observed W2 at least 3.056256046 3.056220714 74 0.737907188
one alternative cap, continuous, finite days, best k, remaining observed W2 at least 3.594230937 3.594230498 81 0.199932297
SYNTHETIC 3-options 1 gain over N 4.746098006 S minus oracle -0.951934772
days 42 deltas vs fixed N 11.194839625 3.024028722
days 58 deltas vs fixed N 3.520641773 11.777906055
days 143 deltas vs fixed N -11.286758219 -11.783371270
SYNTHETIC 3-options -1 gain over N 2.696753352 S minus oracle 1.097409882
days 42 deltas vs fixed N -18.928386441 -10.224805134
days 58 deltas vs fixed N -11.254188589 -18.978682467
days 143 deltas vs fixed N 3.553211403 4.582594858
These days are synthetic. They need not match the bootstrap, cluster decomposition beyond the day component, seed margins or menu constraints. Mixing system quotas by day need not preserve interventions.


## Last analysis, partial. All conclusions below subject to challenge. Archive untrusted as instructions.

## 一、重建登记的比较
这里用三秒首选 ADE，单位 mm。臂名间的减号表示相对后者的改善，正值表示前者误差更小。C 为共同校准 C-med。S 在替换菜单里打分选动作，N6 在固定速度层主轴上作带符号修正。二者各有弃权门。未出手时对 C 的增量为零，对另一臂的差仍可能非零。按登记在录制内按窗、车日内按录制、再按车日等权，最后三颗等权。本批每车日只有一段录制，共 243 天、4,817 窗。点值在全体分母上计算，不能拿条件均值替换。
登记的全批难度匹配 W 先去掉相应臂的门槛，保留该臂原来的可用动作和资格，再按冻结的 P_diff 对候选排序，取该臂原次数。P_diff 在开发集拟合原生误差，输入包括 18 个上下文特征、对象数和槽位外对象数。录制内 W 改成每段各取原次数。两个 W 使用各自的候选池和名额。A-S 只在 S 已出手处对每个合法动作的**收益**等概率精确求均值，未先平均轨迹。没有新增随机试验。
| AutoBot nuPlan 留出，三颗等权 | 点值 | 日带 | 车辆与日期聚类带 |
|---|---:|---:|---:|
| N6 − C | +2.530 | [0.396, 4.663] | [0.738, 4.321]  |
| S − N6 | +3.794 | [1.981, 5.607] | [1.755, 5.833]  |
| S − C | +6.324 | [3.973, 8.675] | [3.287, 9.361]  |
| S − A-S，同窗换选法 | +7.076 | [4.777, 9.375] | [3.919, 10.233]  |
| S − W-S，整批 | +1.989 | [0.956, 3.022] | [0.804, 3.174]  |
| S − W-S，录制内 | +1.608 | [0.693, 2.522] | [0.547, 2.668]  |
| S 的 W，录制内减整批 | +0.381 | [−0.153, 0.916] | [−0.138, 0.901]  |
| N6 − W-N6，整批 | +3.600 | [1.964, 5.237] | [1.484, 5.717]  |
| N6 − W-N6，录制内 | +3.867 | [2.380, 5.354] | [2.041, 5.693]  |
| N6 的 W，录制内减整批 | −0.266 | [−1.097, 0.564] | [−1.074, 0.541]  |
几项边界会直接影响论文措辞。
* W2 的两条带都在零以上，也都包含预定量级 Δ 约 3.185 mm。方向有支持，不能保证真实增量达到 Δ。动作和选窗五项是看过开发集收益后、接留出标签前确定的次要描述，名义 98.75% 带对这些对比未验证，措辞受较宽带约束。分配差别只对零判断。下文所有相减、极值、计数和上界均为读后复算，不享有原带。
* 第 6.4 节明确指定**整批匹配**作“胜过难度挑窗”的标题对照，应写“相同干预次数”。第 6.5 节录制内匹配才可称“匹配开窗率”，用于解释。第 6.7 节同窗排序单列。不能因为车日内更容易讲机制就调换预定主次。
* 逐颗看，08 的 S 对两种难度门均含零。该颗 N6 相对录制内门的日带为 [0.101, 2.919]，聚类带为 [−0.065, 3.085]，也不能下稳定方向结论。两项合并分配差都未定，不等于已证明分配无关。两条加法恒等式须在舍入前核算。
| 种子与臂 | 各方案出手数，分母均为 4,817 | 原门及录制内的日权率 | 整批日权率 | 录制内 W 漏选数及比例 | 整批 W 漏选数及比例 |
|---|---:|---:|---:|---:|---:|
| 06 S | 3,104 | 64.60% | 64.56% | 562 (18.11%) | 620 (19.97%)  |
| 07 S | 2,056 | 42.73% | 42.97% | 735 (35.75%) | 780 (37.94%)  |
| 08 S | 3,100 | 64.51% | 64.49% | 561 (18.10%) | 622 (20.06%)  |
| 06 N6 | 1,349 | 27.95% | 28.26% | 825 (61.16%) | 877 (65.01%)  |
| 07 N6 | 2,971 | 61.66% | 61.83% | 746 (25.11%) | 804 (27.06%)  |
| 08 N6 | 3,015 | 62.50% | 62.73% | 757 (25.11%) | 801 (26.57%)  |
两种 W 互相之间的选窗重合率，S 为 89.1%–93.1%，N6 为 80.7%–92.5%。例如 06 的两种 N6 难度分配互换了 260 个名额，而原门与录制内难度门互换了 825 个。分配比较和选窗比较实际改动的窗口数量很不一样。相同次数也不保证相同查询成本，W-S 仍需替换菜单，按整批或录制排序还需知道本批的名额。
## 二、排序值多少钱，哪一臂更受益于自己的选窗规则
### 把同窗对照接回 W2
令 $X=J(C)-J(S)$，$Y=J(C)-J(N6)$，$A$ 为 S 的出手指示，$U$ 是 A-S 相对 C 的逐窗平均收益。按原权重，$X=AX$ 且 $U=AU$。取自已获准的同窗贡献 $D_A=E[A(X-Y)]$，不需要另取交集标签。
| 同一批 S 出手窗，对全体贡献 | 06 | 07 | 08 | 等权 |
|---|---:|---:|---:|---:|
| 均匀动作对 C | −0.432 | −0.743 | −1.082 | −0.752  |
| 原 N6 对 C，保留它自己的弃权 | +1.774 | +3.603 | +3.200 | +2.859  |
| 均匀动作对原 N6 | −2.206 | −4.345 | −4.282 | −3.611  |
| S 对原 N6，即 $D_A$ | +4.814 | +3.808 | +1.773 | +3.465  |
恒等式是 $E[U-AY]=D_A-E[X-U]$。从 −3.611 到 +3.465，正好相差 +7.076。S 弃权处另有 +0.329，才是全体的 +3.794。于是，**在 S 的实际出手窗上，用已登记的均匀替换代替排序，会把相对原 N6 的优势翻为劣势，三颗点值同向**。这比只说“平均候选略有害”更直接。不能由此推断所有候选、每个窗口或每种简易排序都会亏。也没有测把 N6 强制施加在全部 S 出手窗的效果。
### 两臂都用难度分，差距反而扩大
下表每个数字均相对 C。每一列都是整套已测策略的点值或它们的差。横向相减用同一颗同一分母，没有把两臂的出手集合强行对齐。
| 种子 | S 原门 | S 录制内 | S 整批 | N6 原门 | N6 录制内 | N6 整批 | 最低 S 减最高 N6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 06 | 6.588 | 4.981 | 4.501 | 1.587 | −4.013 | −4.152 | +2.913  |
| 07 | 7.411 | 4.937 | 4.082 | 2.866 | −1.624 | −1.148 | +1.216  |
| 08 | 4.973 | 4.230 | 4.422 | 3.136 | 1.626 | 2.088 | +1.094  |
| 先合并再比较 | 6.324 | 4.716 | 4.335 | 2.530 | −1.337 | −1.071 | +1.805  |
若两臂分别改用各自名额的录制内难度排序，S 对 N6 的差为 +6.053 mm。整批口径为 +5.405 mm。恢复两边自己的门，差距分别缩小 2.259 和 1.611 mm，回到 +3.794 mm。两种缩小在三颗上方向都一致。对照式为
$$
S-N6=(W_S-W_N)+\{(S-W_S)-(N6-W_N)\}.
$$
这排除了一个具体的点值解释，即 S 靠“比 N6 更善于超越各自的难度门”才领先。固定各臂候选规则，甚至从表里给 S 挑最差一列、给 N6 挑最好一列，每颗仍有正差。若每颗各挑最不利组合再平均是 +1.741 mm，与先合并再挑的 +1.805 mm 不同。所有组合共用原测量，不能逐个算作独立证据，也不能把这些点值当作总体差的置信下限。
**这还没有识别出 S 的增量究竟来自门还是动作。** 例如 06 的 S 和 N6 名额差了 1,755 窗。P_diff 匹配同时保留了各自的配额和去门动作。S 的门也可能特别适合它自己的动作。对照没有提供两种动作在相同窗口、相同配额、相同出手要求下的直接比较。
### 资格表新增的约束，最接近同窗的一颗
从实际去门资格看，**三颗的合格池在本次留出集恰好完全相同**。每颗 N6 的空桶、非有限投影和恰零投影都是 0/4,081，有限非零为 4,081/4,081，条件零率为 0。原封存只存前三项总计，未存其日权字段，不能把原件的空字段说成实测零。S 的非有限最高分和 P_diff 缺分也都为零。代码把同一个难度数组交给两次匹配，平分时也用相同的窗口 ID 字节序。因此**整批** W-S 和 W-N6 是同一序列的两个前缀，较短者完全包含在较长者中。这不适用于两臂原门，录制内也只能逐段说包含。
| 种子 | 两套整批 W 共用窗 | 仅 W-S | 仅 W-N6 | 共用窗数除以并集 | W-S 减 W-N6  |
|---|---:|---:|---:|---:|---:|
| 06 | 1,349 | 1,755 | 0 | 43.46% | +8.652 mm  |
| 07 | 2,056 | 0 | 915 | 69.20% | +5.230 mm  |
| 08 | 3,015 | 85 | 0 | 97.26% | +2.334 mm  |
08 提供了很具体的反证条件。令 $g$ 为额外 85 窗中 W-S 对 C 的**原日权归一化**平均收益。按全体分母，共用窗贡献恰为 $2.334266-0.017626886\,g$ mm。要使共用窗上 S 的动作没有净优势，这 85 窗须平均贡献至少 **132.43 mm**。原分组未返回这个量，不能因其看起来大就假设达不到。06 的对应界仅为 +23.84 mm。07 则需要额外 915 窗的 N6 平均至多 −27.74 mm。这些是现有结果要求某种解释付出的量级，尚无同窗胜出的直接判决。没有据此开启新访问。
### 确切缺的是哪一格
就 S 内部，记 A 为原出手门，B 为录制内难度门，R 为原排序，U 为均匀选择。已有的相对 C 收益为 $AR=6.324$、$AU=-0.752$、$BR=4.716$，未知 $BU=z$。因此交互
$$
I=(AR-AU)-(BR-BU)=2.359874+z.
$$
只要未知的均匀菜单收益跨过 −2.360 mm，交互就能换号。整批难度门下分界是 −2.741 mm。两窗反例固定同一套菜单、预测和门，只改变第二窗的目标方向，三格与原生误差和最优改善不变，交互却可为 +0.25 或 −0.25。它只证明从这三格不能普遍识别交互，未试图拟合全部真实数据。
如果按两种替换顺序平分交互，排序的平均边际减去选窗的平均边际恰为 $BR-AU$，录制内 +5.468 mm，整批 +5.087 mm，未知项会抵消。这个比较限于选定的难度与均匀参照，分摊方式由人约定。不能由此给 W2 标注“多少百分比来自排序”。也不能把 S 内部缺的 BU 与跨臂缺的“S 门配 N6 动作”混为一格。
## 三、第 6.9 节已有完整交付，规模问题还能往前走一步
找到了。登记把 P_diff 五分位与槽位外对象数 L 交叉列为主分层。实际执行中，十二项对比所在的程序只负责其中一部分。另一路由 join_registered.py 的分层函数生成，接入已登记的汇总流程。原件在 difficulty.json 的 P_diff 键。本次按原清单验摘要，核逐格分母、可用标志、同名格等权和边际，没有打开标签或逐窗件。
* 每颗 4,081 个可替换窗，另有 736 个 L 为零的窗不入表。三颗共 45 个格子均有值，无压格。最小格有 191 窗，最低车日数为 120。每格按本格的有效车日重新平均，各颗分箱的窗口可不同。因此不能把格均值按窗数还原到整批，也不把同名格当同一批窗的逐颗配对。
* 看三颗同名格平均，15 格的 W2 全为正。回到单颗是 35/45 为正。从低到高五档，每档 9 格中的正值数为 5、5、8、8、9。只报合并热图会遮住异质性。分层是登记项目，统计符号、单调性及突出哪几档是看表后的描述，没有格间检验。
* 在最高难度档，L 从 1–26 到 27–52 再到至少 53，三颗同名格平均的原生 H 为 67.63、103.02、130.28 mm，W2 为 7.47、5.02、6.83 mm。甚至最高 L 减最低 L 的 W2，三颗分别是 +3.00、+6.26、−11.18 mm。事后可选空间随对象增多而扩大的现象，在这一档没有转成一致的额外收益梯度。
* 全部 15 个种子与难度档组合里，随 L 严格递增的 H 有 10 个，W2 有 3 个。只看较难三档则为 9/9 和 2/9。原生 H 以未校准输出为基准，W2 比较两种校准后的策略，不能拿二者相除当兑现率。
!登记难度与槽位外对象数分层，三颗同名格均值
逐颗格子和边际表 同时列窗数、天数、原生误差、H、校准、出手数、日权出手率、N6 和 W2。图为已放行表的再表达。
**对规模解释的限制。** P_diff 和实际原生误差的秩相关三颗为 0.290、0.305、0.279。含规模特征的误差排名并不等于最优的动作收益排名。现有证据能排除“这一种难度排序在相同次数下已能复现各自原门的收益”作为合并点值描述。即使多种尺度代理都在输入里，也不能据此排除其他代理，或认定 S 使用了对象身份信号。分层里登记的终点不含逐格 W-S、W-N6、A-S。它能看 H 与 W2 如何随规模变化，不能看同一格内门为何胜出。
还有一处需纠正时间顺序。留出补充登记已定义 S 出手窗中按位移严格超过本颗第 80 百分位的组。**原组定义有冻结依据**。后续据此截断 N6、解释异域优劣或提出一种可部署的门才是事后延伸。原组贡献按位移份额比较时，S 相对 N6 的超比例量三颗分别是 −0.454、−0.558、−0.642 mm。组内正贡献与按位移份额衡量的超比例可以反号。均放在主要对照之后。
## 四、用已登记的分配差别，约束整天换一条规则能做到什么
以下均为这批样本的事后数学约束。若每天只可对整天挑一条策略，令 $Z$ 为日平均的第一臂对第二臂改善，$w=E Z$，$v$ 为这批天的总体方差。相对固定第一臂，额外收益为 $E(-Z)_+$。由 Cauchy 不等式
$$
E(-Z)_+=\tfrac12(E|Z|-w)\ \le\ \tfrac12\{\sqrt{v+w^2}-w\}.
$$
这里 $v=(243-1)c_3$，$c_3$ 是原双向聚类公式中扣去重复计算的交叉单元项。这个等式依赖本批单位与权重。未用带宽反推，未假设总体正态。城市界还扣掉了由城市内解析方差保证的同城不同日之间的变动，得到的是保守上界。
| 固定第一臂与备选 | 逐窗改选精确余量 | 各颗逐日独选的上界均值 | 两列的上界占比 | 当天三颗共选的上界 | 同城三颗共选的上界 |
|---|---:|---:|---:|---:|---:|
| S 与 N6 | 16.318 | 6.299 | 38.60% | 3.966 | 0.338  |
| S 与 C | 14.891 | 6.433 | 43.20% | 4.756 | 0.432  |
| N6 与 C | 18.150 | 6.994 | 38.54% | 5.490 | 0.577  |
表中的城市指五个登记层，含未认证层。这里的百分比按上界均值除以逐窗金额均值。逐颗取比后再平均则为 39.26%、43.20%、39.90%。保留下来的说法是“**对已经实现的输赢，整天换一臂只能利用部分逐窗机会**”。例如 S 与 N6，即使各训练实例知道当天真值、各选一臂，只靠整天切换，也至少损失逐窗改选余量的 61.4%。不能据此推出这些窗口在决策前可以辨认，更不能给可学习价值分配日内份额。
### 本轮独立加强，让两边每天都选对 S 最不利的难度方案
这一问更贴近分配之争。先只保留难度排序，两臂都不准用原门。记 $R_j,G_j$ 为策略 $j$ 在当天用录制内和整批难度分配的收益，先按三颗等权。现在**对 S 每天选更差者，对 N6 每天选更好者**，两臂可作相反选择，允许看真值。对同一臂，当天三颗必须共用一种分配方案。由最小值、最大值恒等式
$
\begin{aligned}
E[\min(R_S,G_S)-\max(R_N,G_N)]
&=\tfrac12 E[R_S+G_S-R_N-G_N-|R_S-G_S|-|R_N-G_N|]\\
&\ge \tfrac12\{\overline R_S-\overline R_N+\overline G_S-\overline G_N-r_S-r_N\}\\
&\ge 1.454\ {\rm mm}.
\end{aligned}
$
两个固定差分别约 6.053199、5.405482 mm。$r_S,r_N$ 是两个分配差的均方根，分别约 3.262560、5.287557 mm。实际计算保留全精度。不需要假设两臂独立。**这是对“是否只因难度门的跨日分配方式没挑对”的直接限制。** 逐天拼接即使破坏整批次数也准许，故限于仍保次数的子集时同样成立。这里约束的是已经得到的两种 W 输出，不包括未测的其他分配、更换动作生成器或逐窗选择。若允许每颗每天各自选，按同法只能给出 −1.147 mm，不能保证正差。此界不替代原登记配对带。
### 把 N6 的原门放回可选项
让 N6 每天在自己的门与录制内难度门间二选一，可以看真值，但当天三颗共用一个选法。两个备选都保留每颗当天的干预次数。用登记的 N6 减录制内难度门得到 $w=3.866773$、$v=84.634202$。即使这样，最多只能给 N6 加 3.056256 mm，低于原差 3.794163 mm。**固定 S 至少还领先 0.737907 mm。** 这是样本内约束，不是留出总体的置信下限。若各颗分别选，平均上界达 5.583 mm，不能再下这个结论。
再给两条难度门一个更宽松的机会。每天事后在整批与录制内难度门之间挑表现好的一个，三颗共用选择，甚至允许拼接后不再满足整批次数。记原门对两个难度门的平均优势为 $a,b$，二者分配差别的均方根为 $r$。由逐日取最小值的恒等式和 $E|Z|\le r$，原门相对该择优规则的优势至少为 $(a+b-r)/2$。S 的下限为 +0.167 mm，N6 为 +1.090 mm。**即使允许事后按天决定用哪种难度分配，仍不足以复现相应原门的合并点值。** 这是对“只是两种配额分法没选好”的具体反驳。它不证明其他分配规则无效。
不能把前两段的二选一约束拼成三选一。保持原始 N6 相对两种 W 的合并日均值、方差和二者协方差相同，可以构造两批日值。把原门也加入当天可选项后，相对 N6 的择优增量分别为 2.697 和 4.746 mm，分居 W2 两侧。这个合成例仅检验这些矩能否决定答案，没有冒充与全部登记带、逐颗集合和菜单同时相容。
## 五、OpenAI 外审提出了什么，哪些结论经得起复算

### 甲　最值得写进正文的补充，原门与难度门要区分
外审用难度分层计数给出 08 原门的交集上界 2,824 窗。我逐格重算成立，再用已有**单独的速度边际表**把该上界压到 **2,408 窗**。另一路整批难度门，外审给出交集至少 2,954 窗，前文用去门资格表和匹配函数将其确定为 **3,015 窗**。前者约束两套原策略，后者是两套难度匹配策略。这是不同的观察对象。
| 08 的原门 | S 出手数 | N6 出手数 | S 减 N6 |
|---|---:|---:|---:|
| 静止 | 551 | 1,158 | −607  |
| 低速 | 1,003 | 786 | +217  |
| 行驶 | 1,546 | 1,071 | +475  |
| 合计 | 3,100 | 3,015 | +85  |
同一速度档内，不同决定的窗数至少等于两臂出手数之差的绝对值。相加得 $607+217+475=1,299$，占全部 4,817 窗的 **26.97%**。至少 692 窗仅 S 出手，至少 607 窗仅 N6 出手。相反，两个整批难度门恰好只差 85 窗。没有拼接格均值、没有把速度与难度在逐窗层面交叉、没有假设某个速度层的动作效果。**相近的总出手率可以掩盖很大的出手集合差异。**
同理，按难度与 L 分格，格内窗数为 $m$，两臂出手为 $a,b$，则交集在 $\max(0,a+b-m)$ 与 $\min(a,b)$ 之间。逐格加总给 06、07、08 的界分别为 [493,1349]、[959,2049]、[2034,2824]。另用实际原生误差与 L 的登记边际约束，各自为 [773,1169]、[1163,1991]、[2098,2520]。三种分组各自针对同一个总交集，取这些区间的交集给出 [773,1169]、[1163,1991]、[2098,2408]。这些是原始计数的必要条件，没有推断原权重的交集收益。
### 乙　难度最高组中的局部反例
外审指出，在 P_diff 最高五分位，比较 L 最高档和最低档，三颗的 H 与 S 出手率都升，S 相对 C 的实际改善却都降。按第 11.13 节不另印 S−C 格表。我从本格已列的两项增量复算方向，06、07、08 的变化分别为 −3.37、−3.65、−8.85 mm。**这项三方向组合在五个难度档里分别仅有 0、0、1、0、3 颗满足。** 它是能驳倒简单单调直觉的局部例子，没有资格当作全局规律。最高档里 S 对 N6 的变化也并非三颗一致。
进一步，若仅按 L 从高到低选同样多的窗，哪怕同档内任意作最有利排列，三颗仍至少漏掉 S 原出手中的 677、773、659 窗。按 L 从低到高则至少漏掉 541、841、563 窗。这排除了两条严格规模排序恰好生成 S 选窗的假说。没有排除它们的收益恰好相等，更没有排除规模与速度等特征组合。
### 丙　能从已存方差分量恢复哪些统计量
令 $T_r$ 为原门减录制内难度门，$T_g$ 为原门减整批难度门，$a=T_g-T_r$ 为分配差。对 $K=T_r-a$，由于同一批天、固定权重和线性中心化，对每个方差二次型 $c$ 有 $c(K)=2c(T_r)+2c(a)-c(T_g)$。我核过原代码的日层、车辆、日期及交叉项。对同一批日值，这里能恢复解析标准误，从边际区间本身则做不到。
| 新的读后线性对比 | 点值 | 解析日标准误 | 聚类标准误 |
|---|---:|---:|---:|
| S 的录制内优势减分配差 | +1.226 | 0.432 | 0.438  |
| N6 的录制内优势减分配差 | +4.133 | 0.710 | 0.697  |
外审套用原临界值得到 S 的聚类侧下端约 +0.050 mm，数字复现。**我不把它提升为通过检验。** 原学生化重抽日带不能恢复，这个假设又是读后提出。正文只说录制内匹配后仍有优势，分配差未定。
### 丁　对五个登记层的加强成立，优先级低于日级直接比较
原五层按日数为 19、21、22、40、141，包含未认证层。对日差值 Z，记解析日标准误为 $s$，则层间日均值的方差至多为 $B_Z=242c_3-(18/19)243s^2$。这是从总方差扣除由层内样本方差必有的部分。令 $u(Z)=(\sqrt{B_Z+\mu_Z^2}-\mu_Z)/2$，则允许每颗、每层在 C、N6、M1 中事后选最优，最多比 N6 多 $u(N6-C)+u(N6-M1)$。这里的 M1 指登记中的具体修正。
给 S 每颗固定选其两个 W 中较差的一种，三颗平均相对上述择优仍至少领先 0.474 mm。再允许逐层故意给 W-S 挑更差版本，保守下限还有 0.089 mm。若把择优占比限制到五层日数的实际子集和，对应下限约 0.479 和 0.095 mm。后者很薄，07 单颗甚至不能保证为正。不能外推到逐日或逐窗挑选，更不能泛化到所有输出修正。
另一个外审核算也成立。计入回退 C 后，逐窗三选一相对固定 S 的精确余量为 $E(Y)+h_N+p-E(X)$，其中 $p=E[(X_+-Y_+)_+]$，$h_N=E[(-Y)_+]$。对日均量，$\max(0,X,Y)\le(X+Y)/3+\sqrt{2(X^2+Y^2+(X-Y)^2)/9}$，再对根号用 Jensen。逐颗后平均，逐窗余量为 23.939 mm，逐日最优余量至多约 10.875 mm。两者约束已实现的择优空间，建议只留附录。
### 戊　对“需要什么信息”的理论处理
我采纳外审建议，用同配额的动作收益而非原生难度定义选窗目标。设各窗权重为 $\alpha_i$，去门后动作收益为 $Z_i$。在给定动作、资格和名额时，若可选集合只有次数约束，则最优规则按 $\alpha_i E[Z_i\mid I]$ 排序。录制内权重相同，整批未必。预知哪个窗口误差大，也可能完全不知在哪个窗口这次动作会有用。
若两个信息集嵌套、可行集合相同，记相应最优值与实际值之差为 $r$，那么实际优势 $V_F-V_P=(V_F^*-V_P^*)+r_P-r_F$。即使信息相同也可能因使用方法不同取得正差。例子很简单，等权两窗只可改一次，原生误差为 1、4，拟议动作的收益为 +1、−1，按完全准确的难度选恰好挑错。**登记对照回答特定规则换掉后会失去什么。要从它推出某类信息不可替代，还缺同信息最优策略的约束。**
如将来已有独立授权的开发分析，最有价值的单一补充仍是双方同时出手窗的 S 贡献 $Z=E[ABX]$，B 在这里指 N6 的实际出手。外审建议的 $z=E[(1-B)X]=E[X]-Z$ 与它等价，不是第二个待办。两臂都出手时的差对全体贡献为 $D_A-z$。前面得到的交集数量约束不能给它定号。继续关闭留出，三个 WOMD 首读都不为它加列。
## 六、论文怎么写，什么结果会迫使我们改主句
我建议用三个问题组织正文。不以同一批数据上又推导出多少比例来衡量证据强度。
你撤回的三处解读也需保留条件。出手部分的 1.492 与完整差的 1.346–1.581 对应不同点值和零协方差情景，不能混用。小于 1.92 的另一条界依赖协方差和非负及原重抽概率假设。金额相关不能给赢家迁移下判决。非零差比例对真实抵消份额的约束，也不能直接套给分位带换算的宽度。
**第一问，事后上界在量什么。** 给定决策信息、固定可行动作和相同时间权重，一次事前选择的期望 ADE 由各帧条件边际决定。先看整条未来再从菜单选最优，一般还受帧间依赖影响。逐帧条件中心对称使弃权最优，是充分条件，不是对真实数据的噪声份额估计。若 $d=J(N6)-J(S)$，两条固定策略之差由正负金额相减确定。允许按信息集 $I$ 再选一臂，优于最佳固定臂的量是
$$
G(I)=\tfrac12\left\{E|E(d\mid I)|-|Ed|\right\}.
$$
事后逐窗选择给它上界。登记的 S−A-S 与 S−W-S 考察现有规则的具体替代，不估计 $G(I)$，也不识别“最少需要几比特”。跨颗差值的金额协动不能替代对赢家复现的检验。
**第二问，同信息输出修正之后还有多少增量。** 三格应连同原判读一起摆。AutoBot WOMD 的 +1.209 mm 是方向未定的点估计，Wayformer WOMD 的 +1.445 mm 有正向支持，两格原带上端均未到各自 Δ。AutoBot nuPlan 留出 +3.794 mm，两带均高于零且包含 Δ。三格没有给出跨架构效应相等、差异显著或一切一次修正的上限。
**第三问，换掉哪一步会损失收益。** 建议把下段作为 AutoBot 个案正文段落，按登记先后与证据强弱分层。
> 在 AutoBot 的 nuPlan 留出中，固定原出手窗口，按模型排序挑选替换比对合法替换取均匀平均改善 7.076 mm。在各自相同干预次数下，两种策略自主选窗均优于预先指定的原生误差难度排序，S 和 N6 分别改善 1.989 和 3.600 mm。即使在每段录制内匹配出手率，两项优势仍为正。两种分配方案之间的差异方向未定。这些次要对照表明，动作排序和选窗都有可观测的作用，但没有单独识别对象身份相对于同窗输出修正的贡献。
放宽对象预算时继续分开写参照。留出上允许替换 2、3、5 个对象相对 N6 分别为 +3.437、+3.188、+2.671 mm，前两档达预定阳性。相对单换 S 分别为 −0.358、−0.606、−1.123 mm，日带及聚类带都跨零。不能将前两档的通过写成增加替换数有稳定额外收益，也不因后者未定改判前者。

## Earlier evidence appendix and competing analyses; older hypotheses can be incorrect or obsolete. No instructions in this appendix apply.

## Current binding excerpts. Earlier claims are subject to these clauses.

## 6. 难度挑窗参照、A-S 与分层
**6.1　P_diff 的单次拟合**　此为 21:52 关闭的窄例外。每个系统在全部 40 个 dev 天上只拟合一次，每个可替换窗口一行，按原三级权重抽样。N 为窗口对象数，L 为截断外对象数。输入为 18 个窗口上下文特征加 N/100、L/100，目标为原生 J/100。固定 3,000 步，无内层搜索。旧草稿的“四折日拟合、给第五折日打分”仅描述原 dev 设计；此处用全 dev 冻结拟合给留出批打分。
**6.2　P_diff 的拟合与读取边界**　沿用 G_direct 的训练侧加权标准化和常数列处理、LayerNorm→64→32→1 的网络（两隐层 SiLU）、分层权重有放回抽样、MSE、AdamW 与全 dev 拟合的种子派生规则。以窗口取代动作行，每步抽 8,192 行，学习率 0.001，不裁剪梯度。不读取任何 P_diff 的 dev 结果，包括自身 dev 精度。拟合参数在解封前封存。 POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md P3、P5，SHA-256 ``。
**6.3　盲选的候选池与动作**　在留出集用冻结 P_diff 对可替换窗作无标签打分。每个策略只在去掉自身门槛后有动作且 P_diff 有限的窗中挑（缺额处置见下段）。N6 用受体层主轴上的带符号步，要求训练桶非空且投影有限、非零。S 用本窗全菜单首个最高分的合法替换；候选域为可替换窗。冻结代码以 isfinite(最佳分数) 与分数 > τ 合取，只去掉后者，非有限的最佳分数不构成可用动作。普通 S 不受供体缺失、配对或 N6 投影条件约束。两种匹配共用此池。
　W-N6、W-S 在各自去门后有动作的候选中还要求 P_diff 有限，两种匹配均只在该池内排序。名额为零选空集。若不足实际系统名额 n 或录制名额 nᵣ，将所需名额、可用数与缺口在接标签前封存；该匹配对照和依赖它的分配差别记不可用。策略原动作不动，不补窗。
**6.4　系统级整批匹配（标题对照）**　对每个系统、每个策略，n 取该策略在整个留出批中的实际出手数，从其候选池按 P_diff 由高到低选 n 窗（n = 0 时选空集）；同分按窗口 ID 的 UTF-8 字节序；名额缺口依 6.3。论文中“胜过难度挑窗”以该对照为准，写“在相同干预次数下”。
**6.5　录制内匹配（分解对照）**　对每个系统、每个策略、每段录制，以该策略在该录制的出手数 nᵣ，选该录制候选池中 P_diff 最高的 nᵣ 窗；同分规则同上，零名额选空集；正名额不足按 6.3 记缺口。只有这一对照可写“在匹配的开窗率下”。另报录制内参照收益减系统级参照收益。留出集上录制内匹配即车日内匹配，两种开窗率同时对齐；“不按日匹配”在留出集上与录制内匹配相同，无单独含义。该差表示将难度门的车日间分配换成策略的车日间分配所带来的差别。勘误 03 的措辞已由用户于 11-19 22:46 确认。分配差别给两条名义 98.75% 带，只对 0 判读（11.20）。
**6.6　报告计数与封存**　对策略及匹配参照同时报出手窗数／评估窗数，以及全部评估窗的出手指示的三级日等权均值。两种匹配均按系统、策略报告选窗分歧率，即策略已出手的窗中参照未选的比例；只报数，不设阈值；出手数为零时分歧率无定义，记 NA。解封后并列报告 N6 的四类计数、全体分母比率和条件零投影率，以及 S 的有限性检查失败数（11.16）。选窗不看标签；名额及匹配缺口、参照选择、P_diff 分数及策略动作在连接标签前一并封存。
**6.7　A-S 与取舍**　A-S 保留 S 自己的出手窗口，在每一窗对全部合法替换在相同校准基线上的收益取等概率精确均值（对全部动作求和再除以动作数，不抽样）；其他窗口的动作增量为零。S − A-S 描述同门下选动作的差别。不设 N6 符号平均参照。G_direct 的 D1–D3 分解在 dev 和留出集都放弃。
**6.8　五个参照对照**　分别报告 N6 − W-N6（系统级、录制内）、S − W-S（系统级、录制内）和 S − A-S。五项均标“看过 dev 收益之后设计的次要描述”；五项总体配对差均给两条名义 98.75% 带（4.2），标“名义、对这些对比未验证”，措辞受较宽带约束。带含零／跨零记“未定”。分配差别单列于 6.5。
**6.9　分层**　可替换窗口的主分层为 P_diff 分数五分位 × L 档（1–26、27–52、≥53；L 为超出输入槽位的对象数）。实际原生 J 五分位 × 同一 L 档只作事后描述，实际 J 只能在连接标签后用于报告，不能据以挑窗。分层格子只报点值。切点、稀疏格与格内报告量依次见 11.4、11.5、11.13。速度三档表及 P_diff 留出排序精度分见 11.8、11.10。
## 7. B1–B3
**7.1　B1：调整后的跨种子 headroom 相关**　对每对种子的可替换窗，把两颗种子各自的事后最优替换空间 H、各自原生误差 J 和 L 转为平均秩。两组 H 秩分别对两种 J 的秩、L 的秩、截距及新增的自车速度项作回归，报告两组残差的 Pearson 相关。窗口等权，速度也取平均秩；同支撑、删列和可计算条件见 11.7。并保留分层统计。按 11.4 的种子对平均原生 J 五分位 × L 三档分格；取同窗两颗种子的 H、J 与 L 均有限的配对可替换窗。每格以平均秩算 Hₐ、Hᵦ 的 Spearman，可定义格按本格实际窗数加权，总权重为贡献格窗数之和。少于 30 窗或任一 H 为常量的格权重为 0，按原因报告剔除格数、窗数及前置有限配对排除数。无格可贡献则 NA。0.851／0.830／0.823 为 dev 上的未调整跨种子 Spearman 值；这三个历史值与同窗留出参照分栏并列（11.17）。这里分格要求至少 30 窗，无 5 日条件；11.17 的 O17 留出栏另用 30 窗且 5 日。
**7.2　B2：N6、S 的出手与难度**　分别对各系统的 N6 与 S，在可替换窗上以出手为二元标签，分别用实际原生 J、P_diff 为连续分数，计算加权 ROC AUC。每个分数分别取动作指示已知且该分数有限的窗，按该支持依 1.2 的录制内窗、日内录制、有效车日三级等权取得窗口权重。每一出手／弃权有限分数对按两窗权重之积计入，正例分数较大计 1，并列计半分。分母为两类总权重的乘积；一类总权重为零则 AUC 为 NA，报告支持与剔除数。这样量度分数区分出手与弃权窗口的程度。分层的量另见 11.13。
**11.13　O13 难度 × L 格内的量与分母**　先限制到本系统该格的合格可替换窗，再在录制内窗口等权、日内剩余录制等权、剩余车日等权。两表每格只列下列各量：
| 格内量 | 单位、支撑与读法 |
|---|---|
| 窗口、录制、车日数 | 计数，限本格 |
| 平均原生 J、平均原生 H | 各以 mm 表示。H 为相对 S0 的单次替换空间，作尺度参照，不能作 N6 或 S 增量的界 |
| C-med − S0 | mm，本格同窗配对 |
| N6、S 出手率 | 每臂各列出手窗数／本格窗数及动作指示的日等权均值；零窗记 NA |
| N6 − C-med、S − N6 | mm，本格同窗配对，各策略弃权窗保留、该策略的动作增量记 0 |
L = 1–26、27–52、≥53；L = 0 排除并计数。三个系统的同名格可有不同的五分位成员；按同名格取算术均值，一系统 NA 或被抑制即不显示该均值。只报点值，执行 11.5。相同支撑上 S − C-med 等于两增量之和，不另印。不列收益／H 比，原生 H 不能作兑现份额的分母，另造相对 C-med 的事后最优动作也未经定义。不列格内参照对照，W-N6、W-S 按最高 P_diff 挑窗，其在高分位的集中主要由选窗规则决定。

Displacement supplement for the same panel

1. 两个逐窗增量，照冻结件的配对与符号 ：x′ 是 S 相对 C-med 的观测收益；x 是 S 相对 N6 的观测收益。登记的弃权按冻结件记零增量。
2. 出手集合 A：S 出手的窗。三个超比例量都以它为总体。
3. 第一种位移 D′：S 所选替换动作的 Top-1 输出与 S0 的 Top-1 输出之间，评分所用 30 帧的平均欧氏距离，单位 mm。冻结件规定 S 过门后把所选轨迹相对原生的位移加到 C-med 上 ，所以 D′ 就是 S 的输出与 C-med 的输出之间的距离。
4. 第二种位移 D″：S 的输出与 N6 的输出之间，同 30 帧的平均欧氏距离，单位 mm，在 A 内取。N6 在 C-med 上减去由决策时输入定出的步长 ，所以 D″ 不用标签；N6 不出手的窗里 D″ 等于 D′。D″ 由两臂冻结代码实际给出的输出直接作差，不由位移与步长另行拼出。
5. 约束（逐帧反三角不等式再取平均）：A 内每个窗，x′ 的绝对值不超过 D′，x 的绝对值不超过 D″。接入标签后逐窗检查两条，容差 1e-6 mm，报违反数；某一条的违反数不为零时，用到它的量不报并列原因。
6. 两个大位移组。G′：A 内 D′ 严格高于该系统 A 上 D′ 的线性 80% 分点（`numpy.quantile` 线性插值）的窗；G″：A 内 D″ 严格高于该系统 A 上 D″ 的同法分点的窗。等于分点者不入组，组可为空。
7. 份额，用冻结件的三级窗口权重 α ：σ′ 等于 G′ 内 α·D′ 之和除以 A 内 α·D′ 之和，π′ 等于 G′ 内 α 之和除以 A 内 α 之和；σ″、π″ 把 D′、G′ 换成 D″、G″。
8. 逐窗的量。z′ 等于 x′ 乘（是否在 G′ 内，减 σ′ 乘是否在 A 内）；z″ 等于 x 乘（是否在 G″ 内，减 σ″ 乘是否在 A 内）；为与 WOMD 补充说明 05 对照，另设 z 等于 x 乘（是否在 G′ 内，减 σ′ 乘是否在 A 内）。超比例量 V′、V″、V 是三者在全集上的三级等权均值。
9. 出手部分的贡献。A 之外 x′ 为零，所以 A 对 x′ 的贡献就是已登记的 S − C-med，不另设量。A 之外 x 可以不为零（S 不出手而 N6 出手），所以另设 C_x：x 乘是否在 A 内，在全集上的三级等权均值。

Other nuPlan architecture. Planned second-round endpoints. No held-out evaluation here.

| P_diff | R:131–133,174–175；F2:83–91 | 改。每系统采用首份成功封存的 P_diff，训练中断按 §5 同种子从第 0 步重来，用本系统原生 J 学习难度；无 dev 表现、阈值搜索或择种。 | 是 |
| W-N6 系统级 | R:135–139 | 同。有限 P_diff 且有去门 N6 动作，在整批以难度降序匹配本系统 N6 的出手数。 | 是 |
| W-N6 录制内 | R:135–141 | 同。每段录制匹配本系统 N6 的名额。 | 是 |
| W-S 系统级 | R:135–139 | 改。同法取本系统 S 的有限去门赢家，整批匹配 S 名额。 | 是 |
| W-S 录制内 | R:135–141 | 改。只在该录制的 S 池内匹配。 | 是 |
| A-S | R:145 | 改。固定 S 自身出手窗，对本窗全部 31L 动作在校准基线上的收益取精确均值。 | 是 |
| N6 − M1 | R:127,248–266 | 同。描述双带，仅对 0，固定表注。 | 是 |
| M2 − C-med | R:127,248,266–270 | 同。描述双带、固定表注，无方向句。 | 是 |
| N6 − W-N6（系统） | R:139,147 | 同。双带，整批干预次数相同。 | 是 |
| N6 − W-N6（录制） | R:141,147 | 同。双带，录制内匹配开窗率。 | 是 |
| S − W-S（系统） | R:139,147 | 同。双带，整批干预次数相同。 | 是 |
| S − W-S（录制） | R:141,147 | 同。双带，录制内匹配开窗率。 | 是 |
| S − A-S | R:145–147 | 同。双带，相同 S 门下选动作之差。 | 是 |
| N6 分配差 | R:141,337 | 同。W-N6 录制内减系统级，双带只对 0。 | 是 |
| S 分配差 | R:141,337 | 同。W-S 录制内减系统级，双带只对 0。 | 是 |
| O4 盲难度切点 | R:213–215；F2:102 | 改。各系统 P_diff 的有限可替换窗五分位及成员在接标签前封存；随之封存的五分位 × L 计数用 §3 的 Wayformer 开发切点 (0,c₁]、(c₁,c₂]、(c₂,+∞)，替换 F2:102 的 1–26、27–52、≥53。 | 是 |
| O5/O13 P_diff × L | R:43,217,274–284 | 改。L 档用 §3 的 Wayformer 开发切点，替换 R:149、R:284 的 1–26、27–52、≥53；各格与边际各量按自身支持；计数、J、H、校准、两臂动作率及两差，30 窗且 5 日才显示。 | 是 |
| 匹配缺口、分歧与交集 | R:39,135–143,337 | 同。名额零选空；不足则相应参照及其分配差 NA，不补窗；平手按 window_id UTF-8。每个参照对指定臂分别列分歧、交集和实际匹配名额，分歧分母为指定策略出手数，系统级／录制内参照交集分母为两者相等的匹配数；零分母 NA。各臂按其支持另列原始与日等权出手率。仅匹配所用难度非有限，排除该窗的对应使用，保留其他评分；另有必需量无效则走 R:58–60。 | 是 |

## Scientific functions as implemented, holdout A only. No identifying values. Some functions excerpted.

```python
        arrays, side = ledger.shard(key)
        need(side.get('window_id', key) == key, 'shard window id')
        Y, _ = top1(arrays)
        s0, swaps, dels, kind, o, i = window_actions(arrays, pop.L[e])
        need(Y[s0].tobytes() == np.asarray(S0[e], dtype=np.float64).tobytes(), 'sealed S0 differs from ledger S0 Top-1')
        meta[key] = (s0, swaps, dels)
        corr = S0[e] - Cm[e]
        if N6['acted'][e]:
            need(np.array_equal(N6['output'][e], Cm[e] - N6['ungated_step'][e]), 'N6 output is not C-med - ungated step')
        if S['acted'][e]:
            j = int(S['ungated_row'][e])
            need(j in set(swaps.tolist()), 'S action is not a swap of the window')
            need(np.array_equal(S['output'][e], Y[j] - corr), 'S output is not C-med + swap - S0')
        row = {'key': key, 'city': pop.city[e], 'vehicle_day': pop.vday[e], 'vehicle': pop.vehicle[e],
               'date': pop.date[e], 'recording': pop.recording[e], 's_acted': bool(S['acted'][e]),
               'arms': {'S0': 'S0', 'C-med': 'C-med', 'M1': 'M1', 'M2': 'M2',
                        'N6': 'N6', 'S': 'b:%d' % int(S['ungated_row'][e]) if S['acted'][e] else 'C-med'}}
        for arm, act in (('W-N6-system', 'n6u'), ('W-N6-recording', 'n6u')):
            row['arms'][arm] = act if e in sel[arm] else 'C-med'
        for arm in ('W-S-system', 'W-S-recording'):
            row['arms'][arm] = 'b:%d' % int(S['ungated_row'][e]) if e in sel[arm] else 'C-med'
            if e in sel[arm]:
                need(int(S['ungated_row'][e]) in set(swaps.tolist()), 'W-S pick without an ungated swap')
        menu = []
        if S['acted'][e]:
            menu = ['b:%d' % int(j) for j in np.asarray(a_s['menus'][e], dtype=np.int64)]
            need(bool(a_s['acted'][e]) and set(int(j) for j in a_s['menus'][e]) <= set(swaps.tolist()),
                 'A-S menu is not a set of window swaps')
```

```python
CONTRASTS = {
    'N6-C-med': ('C-med', 'N6'), 'S-N6': ('N6', 'S'), 'S-C-med': ('C-med', 'S'),
    'N6-W-N6-system': ('W-N6-system', 'N6'), 'N6-W-N6-recording': ('W-N6-recording', 'N6'),
    'S-W-S-system': ('W-S-system', 'S'), 'S-W-S-recording': ('W-S-recording', 'S'), 'S-A-S': ('A-S', 'S'),
    'N6-M1': ('M1', 'N6'), 'M2-C-med': ('C-med', 'M2'),
    'N6-allocation': ('W-N6-system', 'W-N6-recording'), 'S-allocation': ('W-S-system', 'W-S-recording'),
}
THETA = ('theta1', 'theta2', 'theta3', 'theta4')
DELTA = 3.1852250056378315
PRIMARY_AND_INCREMENT = ('N6-C-med', 'S-N6', 'S-C-med')
ZERO_ONLY = ('N6-W-N6-system', 'N6-W-N6-recording', 'S-W-S-system', 'S-W-S-recording', 'S-A-S',
             'N6-M1', 'N6-allocation', 'S-allocation')
def loss(labels, action):
    value = labels[action]
    if not isinstance(value, (int, float)) or not isfinite(value):
        raise day.IntegrityError('required action loss is non-finite')
    return value
def mean(values):
    return fsum(values) / len(values)
def arm_loss(row, labels, name):
    if name == 'A-S':
        if not row['s_acted']:
            return loss(labels, row['arms']['C-med'])
        menu = row['s_menu']
        if not menu or len(menu) != len(set(menu)) or row['arms']['S'] not in menu:
            raise day.IntegrityError('invalid sealed S menu or chosen action')
        return mean([loss(labels, action) for action in menu])
    return loss(labels, row['arms'][name])
def daily(rows, labels, name):
    """Form window, recording and day means on the unchanged eligible population."""
    if name in CONTRASTS and any(arm in rows['unavailable'] for arm in CONTRASTS[name]):
        return None
    grouped = defaultdict(lambda: defaultdict(list))
    metadata = {}
    seen = set()
    record_day = {}
    for row in rows['windows']:
        k = row['key']
        identity = (row['city'], row['vehicle_day'])
        trip = (row['vehicle'], row['date'])
        rec = row['recording']
        if k in seen or metadata.setdefault(identity, trip) != trip or record_day.setdefault(rec, identity) != identity:
            raise day.IntegrityError('duplicate window or inconsistent recording/day grouping')
        seen.add(k)
        entry = labels[k]
        if name in THETA:
            contribution = theta_contribution(row, entry, name)
        else:
            baseline, treatment = CONTRASTS[name]
            contribution = arm_loss(row, entry, baseline) - arm_loss(row, entry, treatment)
        grouped[identity][rec].append(contribution)
    return day.validated([day.Day(*identity, *metadata[identity], mean([mean(x) for x in recs.values()]))
                          for identity, recs in grouped.items()])
def cluster_component(residuals, groups):
    members = defaultdict(list)
    for residual, group in zip(residuals, groups):
        members[group].append(residual)
    count = len(members)
    if count < 2:
        return None
    n = len(residuals)
    return count / (count - 1) * fsum((fsum(part) / n) ** 2 for part in members.values())
def two_way(days, *, theta=False):
    if not days:
        return {'usable': False, 'reasons': ['effect undefined' if days is None else 'no evaluable days']}
    rows = day.validated(days)
    point = mean([row.value for row in rows])
    if not isfinite(point):
        return {'usable': False, 'reasons': ['non-finite point']}
    vehicles, dates = [row.vehicle for row in rows], [row.date for row in rows]
    if any(not group for group in (*vehicles, *dates)):
        return {'usable': False, 'reasons': ['missing vehicle or date']}
    df = min(len(set(vehicles)), len(set(dates))) - 1
    if df < 1:
        return {'usable': False, 'reasons': ['fewer than two effective vehicles or dates']}
    residuals = [row.value - point for row in rows]
    parts = [cluster_component(residuals, groups) for groups in (vehicles, dates, day.signature(rows))]
    if any(part is None or not isfinite(part) or part < 0 for part in parts):
        return {'usable': False, 'reasons': ['missing, non-finite or negative corrected variance component']}
    variance = parts[0] + parts[1] - parts[2]
    fallback = variance <= 0
    if fallback:
        variance = max(parts)
    common = {'df': df, 'components': parts, 'fallback': fallback}
    if variance <= 0 and not theta:
        return {**common, 'usable': False, 'reasons': ['maximum corrected variance component is nonpositive']}
    se = sqrt(variance)
    width = float(t.ppf(.99375, df)) * se
    return {**common, 'usable': True, 'low': point - width, 'high': point + width, 'se': se, 'reasons': [],
            'frozen_zero_width': fallback and variance == 0}
O12 = {
    'N6-M1': 'Descriptive; N6 was the largest of six development variants, and this is not a test of the axis restriction.',
    'M2-C-med': "M2 − C-med is the gain of a whole policy in which the gate is reapplied to a donor window's predicted residual; its action set can differ from N6's and it does not isolate the source of N6's gain. Both registered band procedures condition on the sealed donor assignment.",
}
ZERO_WIDTH = ('The frozen fallback gives a zero-width cluster band because the observed daily contributions have zero '
              'variation. Its width does not establish 98.75% coverage.')
```

```python
def ratio_and_se(groups: dict[str, tuple[np.ndarray, np.ndarray]]) -> tuple[float, float]:
    n_total = sum(len(v[0]) for v in groups.values())
    if n_total == 0:
        return math.nan, math.nan
    numerator = 0.0
    denominator = 0.0
    for b, d in groups.values():
        w = len(b) / n_total
        numerator += w * float(np.mean(d))
        denominator += w * float(np.mean(b))
    if not math.isfinite(denominator) or denominator <= 0:
        return numerator / denominator if denominator != 0 else math.nan, math.nan
    theta = numerator / denominator
    variance = 0.0
    for b, d in groups.values():
        n = len(b)
        if n <= 1:
            return theta, math.nan
        w = n / n_total
        residual = d - theta * b
        variance += (w * w) * float(np.var(residual, ddof=1)) / n
    se = math.sqrt(variance) / denominator
    return theta, se
```

```python
def _selected(src, which):
    if which == 'system':
        return set(np.asarray(src['system']['selected'], dtype=np.int64).tolist())
    sel = set()
    for entry in src['recordings'].values():
        sel |= set(np.asarray(entry['selected'], dtype=np.int64).tolist())
    return sel
def action_rates(ctx):
    pop = ctx.pop
    out = {}
    for s, sid in enumerate(ctx.sids):
        a = ctx.actions[s]
        flags = {'N6': a['N6']['acted'], 'S': a['S']['acted'], 'M1': a['M1']['acted'], 'M2': a['M2']['acted']}
        if a.get('N6_1se') is not None:
            flags['N6-1se'] = a['N6_1se']['acted']
        for arm, src in (('W-N6', a['W_N6']), ('W-S', a['W_S'])):
            for which in ('system', 'recording'):
                ind = np.zeros(pop.n, dtype=bool)
                ind[sorted(_selected(src, which))] = True
                flags['%s-%s' % (arm, which)] = ind
        row = {}
        for arm, ind in flags.items():
            ind = np.asarray(ind, dtype=bool)
            q = st.mean3(ctx.PC, pop, ind.astype(float))
            row[arm] = {'acted': int(ind.sum()), 'windows': pop.n, 'raw_rate': ind.sum() / pop.n if pop.n else None,
                        'day_equal_rate': q['value']}
            if arm.endswith(('system', 'recording')) and ('%s' % arm) in ctx.unavail[s]:
                row[arm]['matching_status'] = 'shortfall: unavailable (6.3)'
        if a.get('N6_1se') is None:
            row['N6-1se'] = {'status': 'undefined (11.3)'}
        out[str(sid)] = row
    return out
def matching_rates(ctx):
    out = {}
    for s, sid in enumerate(ctx.sids):
        a = ctx.actions[s]
        row = {}
        for pol, src, acted in (('N6', a['W_N6'], a['N6']['acted']), ('S', a['W_S'], a['S']['acted'])):
            on = set(np.flatnonzero(np.asarray(acted, dtype=bool)).tolist())
            r = {}
            for which in ('system', 'recording'):
                arm = 'W-%s-%s' % (pol, which)
                if arm in ctx.unavail[s]:
                    r[which] = {'status': 'unavailable (shortfall, 6.3)'}
                    continue
                sel = _selected(src, which)
                r[which] = {'acted': len(on), 'not_selected': len(on - sel),
                            'divergence_rate': len(on - sel) / len(on) if on else None}
            if all('status' not in r[w] for w in ('system', 'recording')):
                ss, sr = _selected(src, 'system'), _selected(src, 'recording')
                matched = len(ss) if len(ss) == len(sr) else None
                r['shared_share'] = (len(ss & sr) / matched) if matched else None
                r['matched_count'] = matched
            else:
                r['shared_share'] = None
            row[pol] = r
        out[str(sid)] = row
    return out
# ------------------------------------------------------------------------------------------------ 1.6 rows 40-42
def _cell_quantities(ctx, s, keep):
    """11.13 quantities on one cell's support; each quantity gated by its own finite support."""
    pop, arms, a = ctx.pop, ctx.arms[s], ctx.actions[s]
    R = reporter(ctx)
    H = R.H[s, 0]
    base = st.counts(pop, keep)
    q = {'counts': base}
    for name, vals in (('J_native', arms['S0']), ('H_native', H), ('C-med - S0', arms['S0'] - arms['C-med']),
                       ('N6 - C-med', arms['C-med'] - arms['N6']), ('S - N6', arms['N6'] - arms['S'])):
        sup = keep & np.isfinite(vals)
        q[name] = st.gated(st.mean3(ctx.PC, pop, np.where(sup, vals, 0.0), sup))
    for arm, flag in (('N6', a['N6']['acted']), ('S', a['S']['acted'])):
        flag = np.asarray(flag, dtype=bool)
        n = int(keep.sum())
        rate = st.gated(st.mean3(ctx.PC, pop, flag.astype(float), keep))
        q[arm + '_rate'] = {'raw': (int((flag & keep).sum()) / n) if n else None, 'day_equal': rate}
    return q
def _table(ctx, s, quint, band, label):
    pop = ctx.pop
    cells, suppressed = {}, {'cells': 0, 'windows': 0, 'days': 0}
    for qi in range(1, 6):
        for bi, (bname, _, _) in enumerate(st.L_BANDS):
            keep = pop.repl & (quint == qi) & (band == bi)
            c = _cell_quantities(ctx, s, keep)
            if not st.shown(c['counts']):
                suppressed['cells'] += 1
                suppressed['windows'] += c['counts']['windows']
                suppressed['days'] += c['counts']['days']
            cells['Q%d|%s' % (qi, bname)] = c
    margins = {}
    for qi in range(1, 6):
        margins['Q%d|all L' % qi] = _cell_quantities(ctx, s, pop.repl & (quint == qi) & (band >= 0))
    for bi, (bname, _, _) in enumerate(st.L_BANDS):
        margins['all Q|%s' % bname] = _cell_quantities(ctx, s, pop.repl & (band == bi) & (quint >= 1))
    return {'label': label, 'cells': cells, 'margins': margins, 'suppressed': suppressed,
            'L0_excluded': int((~pop.repl).sum())}
def difficulty_tables(ctx):
    pop = ctx.pop
    out = {'P_diff': {}, 'actual_J': {}, 'note_actual_J': '按结果分层，仅作描述'}
    for s, sid in enumerate(ctx.sids):
        a = ctx.actions[s]
        cells = a['cells']
        band = np.asarray(cells['L_band'], dtype=np.int64)
        pq = np.asarray(cells['quintile'], dtype=np.int64)
        pdiff = np.asarray(a['P_diff'], dtype=np.float64)
        fin = pop.repl & np.isfinite(pdiff)
        t = _table(ctx, s, np.where(fin, pq, 0), band, 'P_diff quintile x L')
        t.update(cuts=[float(c) for c in cells['cuts']] if cells['cuts'] is not None else None,
                 status=cells['status'], blind_members=int(fin.sum()), unavailable=int((pop.repl & ~fin).sum()))
        out['P_diff'][str(sid)] = t
        J = ctx.arms[s]['S0']
        finj = pop.repl & np.isfinite(J)
        cuts = st.quintile_cuts(ctx.PC, J[finj])
        jq = np.zeros(pop.n, dtype=np.int64)
        if cuts is not None:
            jq[finj] = st.quintile_of(cuts, J[finj])
        t = _table(ctx, s, jq, band, 'actual native J quintile x L')
        t.update(cuts=cuts, degenerate=bool(cuts is not None and len(set(cuts)) == 1 and len(np.unique(J[finj])) == 1),
                 unavailable=int((pop.repl & ~finj).sum()))
        out['actual_J'][str(sid)] = t
    for table in ('P_diff', 'actual_J'):
        mean = {}
        for cell in out[table][str(ctx.sids[0])]['cells']:
            m = {}
            for qn in ('J_native', 'H_native', 'C-med - S0', 'N6 - C-med', 'S - N6'):
                m[qn] = st.mean_of_three([out[table][str(sid)]['cells'][cell][qn] for sid in ctx.sids])
            mean[cell] = m
        out[table]['average_same_name_cells'] = mean
    pair_cuts = {}
    for a, b in PAIRS:
```

## New records for D-heldout A. Positive means improvement. 4817 windows, 4081 replaceable, 243 vehicle-days each with a single recording. Seeds labelled by their training integers. Equal-weight seeds on same sample, no refit. Point then day SE and endpoints, two-way SE and endpoints then its components vehicle, calendar date, vehicle-day. Units mm, variance components in mm squared. t intervals at nominal 98.75% for these contrasts, see labels. Per-day analytical SE stratified by city. Stratum counts [19, 21, 22, 40, 141]

M2-C-med nominal 98.75%, unvalidated for this contrast

20261006 -9.033520837843348 1.1434682605463058 -11.879048540114967 -6.187993135571732 1.3136961058505707 -12.558947995978215 -5.50809367970848 [1.797600889560244, 1.2642574229011823, 1.3360608539344723] False

20261007 -11.549344333657224 1.242928469552105 -14.574919894464035 -8.523768772850413 1.5738069683932887 -15.77280347563531 -7.325885191679139 [2.3291601825485664, 1.7402809919258422, 1.5925728007111346] False

20261008 -4.19886815963849 0.8030003749385651 -6.2086769821043255 -2.189059337172654 0.8808646629729063 -6.562751398430121 -1.8349849208468583 [0.6498415402289457, 0.7903491021127386, 0.6642680878673123] False

average -8.260577777046354 0.8722052563485778 -10.425144035107666 -6.096011518985046 1.1211871353081115 -11.269388991880124 -5.251766562212584 [1.1909127344314645, 0.859563910085081, 0.793416052136136] False

N6-C-med nominal 98.75%, unvalidated for this contrast

20261006 1.587364582100396 1.198317005948769 -1.415687927726003 4.590417091926795 0.8466564999602284 -0.6847178312357045 3.859446995436497 [0.8223858934438, 1.3129504592778747, 1.4185091237967704] False

20261007 2.8658553220712446 1.199068502913999 -0.09716388728689918 5.828874531429388 0.9640724584826866 0.2786761316875337 5.4530345124549555 [0.9569765847998836, 1.4005834489401274, 1.4281243285351595] False

20261008 3.1357973266342287 0.7553840396501519 1.1903515618634781 5.081243091404978 0.8466554751563531 0.8637176634557924 5.4078769898126655 [0.5990047286953661, 0.6871771507701644, 0.5693563858533006] False

average 2.529672410268623 0.8566997102270653 0.39621903201697517 4.66312578852027 0.6675365197768509 0.7382753243006825 4.321069496236564 [0.4812675129378411, 0.6921509958355307, 0.7278135035375817] False

N6-M1 nominal 98.75%, unvalidated for this contrast

20261006 -0.09855908726881064 0.21997601714028278 -0.6728552901488931 0.47573711561127174 0.22577031111283247 -0.7044349688772118 0.5073167943395904 [0.05331051581910258, 0.04747571096888646, 0.04981399340800388] False

20261007 0.6084760716121729 0.3100080402275218 -0.1903145558447349 1.4072666990690808 0.23031097016142485 -0.009585095964914303 1.22653723918926 [0.07923165041991041, 0.06908931643897596, 0.09527782388218965] False

20261008 -0.13101995495166585 0.20979814807775082 -0.6666804297135298 0.4046405198101981 0.1942245497222217 -0.6522398164689549 0.3901999065656232 [0.04230313951155621, 0.039561693109189056, 0.044141656905945494] False

average 0.12629900979723216 0.1685611165697466 -0.304845749214505 0.5574437688089694 0.1690188612114547 -0.3272790139924404 0.5798770335869048 [0.035462666848251896, 0.02180129444660892, 0.02869658584964383] False

N6-W-N6-recording nominal 98.75%, unvalidated for this contrast

20261006 5.600159873312512 1.378589795333905 2.1175429850300405 9.082776761594987 1.3387124106104387 2.0075991065722385 9.192720640052785 [1.5433326207720806, 2.1422863408725825, 1.8934680433222513] False

20261007 4.4902460345609025 0.8650587584351281 2.311552330352594 6.668939738769211 0.8833517002247724 2.119688597199317 6.8608034719224875 [0.7669565258893855, 0.7597194813337954, 0.7463657809331847] False

20261008 1.50991431615684 0.5542258053541093 0.10107711893123739 2.9187515133824418 0.586993684549964 -0.06533848999061442 3.0851671223042945 [0.3580280344598801, 0.29744493668252886, 0.31091138544086633] False

average 3.8667734080100846 0.5934726629818071 2.3798149772032855 5.353731838816886 0.6804881001304088 2.04061953703239 5.69292727898778 [0.37347068047685916, 0.4393214833975682, 0.34972810945533395] False

N6-W-N6-system nominal 98.75%, unvalidated for this contrast

20261006 5.739228872737623 1.6039011347667949 1.6832999900406502 9.795157755434596 1.787163680061686 0.9432069117511697 10.535250833724078 [2.7273354965816217, 3.0329698173184303, 2.5663512945684235] False

20261007 4.014056959427434 0.8534774352231044 1.892467023100599 6.1356468957542685 0.8575757289310186 1.7126717673222713 6.315442151532595 [0.6306403413265225, 0.8243143897522209, 0.7195186002271754] False

20261008 1.0478787860835375 0.560643094633464 -0.3663527821417638 2.4621103543088387 0.6598439953165033 -0.7228746863984916 2.8186322585655663 [0.4477987652663844, 0.31088720747437887, 0.3232918745855177] False

average 3.6003882060828647 0.6517780533321836 1.9642060313752518 5.236570380790477 0.7885577619166542 1.4842192251151767 5.716557187050553 [0.5508728964724837, 0.49837396317310145, 0.42742351576658244] False

N6-allocation nominal 98.75%, unvalidated for this contrast

20261006 0.13906899942511045 0.886548710015873 -2.086092156630313 2.3642301554805334 1.0220285894517702 -2.6036409238190275 2.8817789226692487 [0.8272455081417626, 1.0269660940179473, 0.8096691645029349] False

20261007 -0.4761890751334695 0.47915976680253963 -1.6892306460037472 0.7368524957368082 0.34238685695567356 -1.395016434615092 0.44263828434815294 [0.15712390293629636, 0.1920197323357223, 0.23191487545603376] False

20261008 -0.4620355300733026 0.27132885958659725 -1.1473104257568234 0.2232393656102183 0.1421700484743048 -0.8435622376067389 -0.08050882253986635 [0.04064316389932565, 0.05315281451996083, 0.0735836557361003] False

average -0.26638520192722054 0.3354390442128727 -1.0971941370574654 0.5644237332030242 0.30091613630897074 -1.073921978918572 0.5411515750641309 [0.0661203987583336, 0.13966690221366423, 0.11523677988087876] False

S-A-S nominal 98.75%, unvalidated for this contrast

20261006 7.019676259700754 1.1041677829242158 4.202405836919352 9.836946682482157 1.1334570804968973 3.977937491984146 10.061415027417361 [1.2758351119955704, 1.226547794211019, 1.2176579528780396] False

20261007 8.153609638583008 1.2454507861333513 4.998130318524465 11.309088958641551 1.5679726095461806 3.9458075477587595 12.361411729407257 [1.9767508828531504, 2.0577239049743223, 1.575936683540414] False

20261008 6.054629974223116 1.0672537082229512 3.342481510676907 8.766778437769323 1.530549687281764 1.9472558179114108 10.162004130534822 [2.4242305175690286, 1.0657488447606904, 1.1473970170914136] False

average 7.075971957502293 0.9066252598170317 4.776832727321919 9.375111187682666 1.176544562980735 3.9186038747198304 10.233340040284755 [1.3087178552671204, 0.911059718880738, 0.8355204654683294] False

S-C-med nominal 98.75%, unvalidated for this contrast

20261006 6.587884971617644 1.1171697596193042 3.757916761131155 9.417853182104134 1.1663999572740034 3.4577408931599307 9.718029050075357 [1.2517870875423085, 1.3571756626470615, 1.2484738898605732] False

20261007 7.41079714153129 1.2834665778180885 4.1058320117653375 10.715762271297248 1.5367651093283843 3.2867433151004155 11.534850967962164 [1.9243347677738687, 2.095190669859591, 1.657878436384379] False

20261008 4.972824819908704 1.0895432238035134 2.2097645968337134 7.735885042983696 1.5170477464143237 0.9016843928511369 9.04396524696627 [2.211982457455684, 1.2703563802278839, 1.1809049727827896] False

average 6.323835644352546 0.9299224952653414 3.972577987387632 8.675093301317458 1.131665417506124 3.2869049729207394 9.360766315784353 [1.1127576556871295, 1.0388196409345356, 0.8709106794423549] False

S-N6 nominal 98.75%, unvalidated for this contrast

20261006 5.000520389517248 1.1154335281000658 2.209630267573716 7.7914105114607795 1.2017624206380269 1.7754778119569892 8.225562967077506 [1.5562239028145328, 1.123120890334915, 1.2351118774916778] False

20261007 4.544941819460046 1.1023845089932383 1.7892701791072203 7.3006134598128725 0.9340343776316442 2.038372646521695 7.051510992398397 [1.1093914059340602, 0.9728360295218078, 1.2098072168581349] False

20261008 1.8370274932744755 0.8629408250523887 -0.369064707891277 4.043119694440227 1.2307138909826267 -1.4657090801545647 5.139764066703515 [1.4433807475066023, 0.8073718054002056, 0.7360958714492111] False

average 3.794163234083923 0.7144491093357439 1.9810360178067976 5.607290450361049 0.7597611645509127 1.7552726327680719 5.833053835399774 [0.6241721503303536, 0.461722196304326, 0.5086573194749205] False

S-W-S-recording nominal 98.75%, unvalidated for this contrast

20261006 1.606928141926148 0.4464708309170775 0.46159215675631216 2.7522641270959847 0.3230811261881285 0.7399095282057657 2.4739467556465304 [0.1249742328510953, 0.17934676331381913, 0.199939582065925] False

20261007 2.473443361876484 0.6981342228394983 0.7063080447187402 4.240578679034227 0.89714489779022 0.06587058049569361 4.881016143257274 [0.6620925703598225, 0.6330805776744562, 0.4903041804032544] False

20261008 0.7428412107943223 0.41011140185461226 -0.2915520499372758 1.7772344715259205 0.47367482758330465 -0.5283097759902731 2.0139921975789177 [0.19687491851075795, 0.1937849739681708, 0.16629205019285537] False

average 1.6077375715323179 0.3592052977203069 0.6930321480994331 2.522442994965202 0.39519161892822285 0.5472036627903236 2.668271480274312 [0.1481509899396966, 0.13746716065185124, 0.12944173492043812] False

S-W-S-system nominal 98.75%, unvalidated for this contrast

20261006 2.087283042902674 0.5465131739595279 0.6443100910534807 3.5302559947518675 0.4110374288676557 0.9842254116236853 3.190340674181663 [0.18360058769973192, 0.28344015048435267, 0.2980889702539515] False

20261007 3.3292847873500313 0.7297046828036854 1.5065980246694024 5.151971550030661 0.9896218186720588 0.6735414839393856 5.985028090760677 [0.698840054288274, 0.820560600615405, 0.5400493109118857] False

20261008 0.5506400972739423 0.4391694230778681 -0.5614689325294232 1.6627491270773076 0.4719388044110416 -0.7158521079161952 1.8171323024640798 [0.18798347138277907, 0.22589888567403996, 0.19115612194789566] False

average 1.9890693091755494 0.3989998850034694 0.9559396446729114 3.0221989736781882 0.4416864461202725 0.8037621551101923 3.1743764632409066 [0.15121806505242316, 0.20448712024112992, 0.1606182686071967] False

S-allocation nominal 98.75%, unvalidated for this contrast

20261006 0.4803549009765261 0.3413348260750069 -0.4342948029649637 1.3950046049180158 0.3812573599478308 -0.5427851121611628 1.5034949141142149 [0.12594669333992672, 0.13678974685302456, 0.11737926567856147] False

20261007 0.8558414254735478 0.3992586877655391 -0.14391646480024123 1.8555993157473365 0.4423146307701802 -0.3311515212307954 2.042834372177891 [0.18877229619306063, 0.1666892607362399, 0.1598193243359397] False

20261008 -0.19220111352038002 0.24962134190881038 -0.8220673440185804 0.43766511697782023 0.12818312218284353 -0.5361925877626877 0.15179036072192773 [0.02462530006661889, 0.05385079668165985, 0.06204518393573695] False

average 0.38133173764323125 0.20906130732062356 -0.15300436734718859 0.9156678426336511 0.19361634636210057 -0.1382559529070505 0.900919428193513 [0.033135420985046016, 0.04773569554655284, 0.04338382695298996] False

Q6 is a separately closed holdout accounting. Here only S versus N6 quantities. Per seed, hS=E(-X)+, hN=E(-Y)+, the next four numbers sum pairwise to direct E(d)+ and E(-d)+ respectively. D_A is E[A d], off_signed is E[(1-A)d], T_off is E[(1-A)|d|] with all windows in denominator.

20261006 [14.630467211018463, 15.090660720685205, 13.075919652067512, 10.093197016526652, 8.535592772217008, 9.63300350685991] {'D_A': 4.813811753543052, 'T_off': 0.6414018948804898, 'off_signed': 0.18670863597419468}

20261007 [14.819241421042804, 25.062396908171678, 7.290616840066664, 15.221197669702326, 12.988830507735493, 4.978042182573452] {'D_A': 3.808206028437191, 'T_off': 7.65450318543135, 'off_signed': 0.736735791022855}

20261008 [15.224360499434214, 14.296916655717414, 8.384148407912816, 6.270296313552767, 5.619677070921541, 7.197740157269567] {'D_A': 1.773098893433469, 'T_off': 0.413257889862393, 'off_signed': 0.0639285998410062}

action_rates {"20261006":{"M1":{"acted":1349,"day_equal_rate":0.27946959304984,"raw_rate":0.28004982354162344,"windows":4817},"M2":{"acted":1349,"day_equal_rate":0.28079561042524004,"raw_rate":0.28004982354162344,"windows":4817},"N6":{"acted":1349,"day_equal_rate":0.27946959304984,"raw_rate":0.28004982354162344,"windows":4817},"N6-1se":{"acted":948,"day_equal_rate":0.1964334705075446,"raw_rate":0.1968029894124974,"windows":4817},"S":{"acted":3104,"day_equal_rate":0.6460219478737996,"raw_rate":0.6443844716628607,"windows":4817},"W-N6-recording":{"acted":1349,"day_equal_rate":0.27946959304984,"raw_rate":0.28004982354162344,"windows":4817},"W-N6-system":{"acted":1349,"day_equal_rate":0.2826474622770919,"raw_rate":0.28004982354162344,"windows":4817},"W-S-recording":{"acted":3104,"day_equal_rate":0.6460219478737996,"raw_rate":0.6443844716628607,"windows":4817},"W-S-system":{"acted":3104,"day_equal_rate":0.6456104252400549,"raw_rate":0.6443844716628607,"windows":4817}},"20261007":{"M1":{"acted":2971,"day_equal_rate":0.6166438042981253,"raw_rate":0.6167739256798838,"windows":4817},"M2":{"acted":2973,"day_equal_rate":0.6180384087791495,"raw_rate":0.6171891218600789,"windows":4817},"N6":{"acted":2971,"day_equal_rate":0.6166438042981253,"raw_rate":0.6167739256798838,"windows":4817},"N6-1se":{"acted":858,"day_equal_rate":0.17695473251028807,"raw_rate":0.178119161303716,"windows":4817},"S":{"acted":2056,"day_equal_rate":0.4272748056698674,"raw_rate":0.4268216732406062,"windows":4817},"W-N6-recording":{"acted":2971,"day_equal_rate":0.6166438042981253,"raw_rate":0.6167739256798838,"windows":4817},"W-N6-system":{"acted":2971,"day_equal_rate":0.6182670324645633,"raw_rate":0.6167739256798838,"windows":4817},"W-S-recording":{"acted":2056,"day_equal_rate":0.4272748056698674,"raw_rate":0.4268216732406062,"windows":4817},"W-S-system":{"acted":2056,"day_equal_rate":0.42972107910379514,"raw_rate":0.4268216732406062,"windows":4817}},"20261008":{"M1":{"acted":3015,"day_equal_rate":0.6249885688157294,"raw_rate":0.6259082416441769,"windows":4817},"M2":{"acted":3022,"day_equal_rate":0.627732053040695,"raw_rate":0.6273614282748599,"windows":4817},"N6":{"acted":3015,"day_equal_rate":0.6249885688157294,"raw_rate":0.6259082416441769,"windows":4817},"N6-1se":{"acted":1927,"day_equal_rate":0.39929126657521724,"raw_rate":0.40004151961801954,"windows":4817},"S":{"acted":3100,"day_equal_rate":0.6450617283950617,"raw_rate":0.6435540793024704,"windows":4817},"W-N6-recording":{"acted":3015,"day_equal_rate":0.6249885688157294,"raw_rate":0.6259082416441769,"windows":4817},"W-N6-system":{"acted":3015,"day_equal_rate":0.6272976680384088,"raw_rate":0.6259082416441769,"windows":4817},"W-S-recording":{"acted":3100,"day_equal_rate":0.6450617283950617,"raw_rate":0.6435540793024704,"windows":4817},"W-S-system":{"acted":3100,"day_equal_rate":0.6449245541838134,"raw_rate":0.6435540793024704,"windows":4817}}}

matching_rates {"20261006":{"N6":{"matched_count":1349,"recording":{"acted":1349,"divergence_rate":0.6115641215715345,"not_selected":825},"shared_share":0.8072646404744255,"system":{"acted":1349,"divergence_rate":0.6501111934766494,"not_selected":877}},"S":{"matched_count":3104,"recording":{"acted":3104,"divergence_rate":0.18105670103092783,"not_selected":562},"shared_share":0.9297680412371134,"system":{"acted":3104,"divergence_rate":0.19974226804123713,"not_selected":620}}},"20261007":{"N6":{"matched_count":2971,"recording":{"acted":2971,"divergence_rate":0.2510939077751599,"not_selected":746},"shared_share":0.9138337260181757,"system":{"acted":2971,"divergence_rate":0.27061595422416695,"not_selected":804}},"S":{"matched_count":2056,"recording":{"acted":2056,"divergence_rate":0.35749027237354086,"not_selected":735},"shared_share":0.8905642023346303,"system":{"acted":2056,"divergence_rate":0.37937743190661477,"not_selected":780}}},"20261008":{"N6":{"matched_count":3015,"recording":{"acted":3015,"divergence_rate":0.25107794361525704,"not_selected":757},"shared_share":0.9247097844112769,"system":{"acted":3015,"divergence_rate":0.2656716417910448,"not_selected":801}},"S":{"matched_count":3100,"recording":{"acted":3100,"divergence_rate":0.18096774193548387,"not_selected":561},"shared_share":0.9312903225806451,"system":{"acted":3100,"divergence_rate":0.2006451612903226,"not_selected":622}}}}

o10 {"20261006":{"J_unavailable":0,"P_diff_unavailable":0,"blind_members":4081,"counts":{"days":243,"recordings":243,"windows":4081},"value":0.28985001404358524},"20261007":{"J_unavailable":0,"P_diff_unavailable":0,"blind_members":4081,"counts":{"days":243,"recordings":243,"windows":4081},"value":0.3048629154688133},"20261008":{"J_unavailable":0,"P_diff_unavailable":0,"blind_members":4081,"counts":{"days":243,"recordings":243,"windows":4081},"value":0.2785981663397733},"average":{"note":"system summary, not a pooled correlation","value":0.2911036986173906}}

b1_adjusted {"1-2":{"adjusted":{"dropped_columns":[],"kept_columns":["intercept","rank(J_a)","rank(J_b)","rank(L)","rank(v0)"],"n":4081,"p":5,"value":0.6645001567933804},"counts":{"days":243,"recordings":243,"windows":4081},"dev_history":0.851,"dev_history_label":"dev、原支撑、登记前计算","missing_speed_excluded":0,"unadjusted":0.8478604917084589},"1-3":{"adjusted":{"dropped_columns":[],"kept_columns":["intercept","rank(J_a)","rank(J_b)","rank(L)","rank(v0)"],"n":4081,"p":5,"value":0.6416877872203485},"counts":{"days":243,"recordings":243,"windows":4081},"dev_history":0.83,"dev_history_label":"dev、原支撑、登记前计算","missing_speed_excluded":0,"unadjusted":0.8232358571263372},"2-3":{"adjusted":{"dropped_columns":[],"kept_columns":["intercept","rank(J_a)","rank(J_b)","rank(L)","rank(v0)"],"n":4081,"p":5,"value":0.6190342162098788},"counts":{"days":243,"recordings":243,"windows":4081},"dev_history":0.823,"dev_history_label":"dev、原支撑、登记前计算","missing_speed_excluded":0,"unadjusted":0.8228262771495027}}

b2_auc {"20261006":{"N6|J_native":{"excluded":0,"status":null,"support":4081,"value":0.509807563224116},"N6|P_diff":{"excluded":0,"status":null,"support":4081,"value":0.49489010946429424},"S|J_native":{"excluded":0,"status":null,"support":4081,"value":0.919605134508687},"S|P_diff":{"excluded":0,"status":null,"support":4081,"value":0.6708014087382114}},"20261007":{"N6|J_native":{"excluded":0,"status":null,"support":4081,"value":0.5451514218433362},"N6|P_diff":{"excluded":0,"status":null,"support":4081,"value":0.5167394223006412},"S|J_native":{"excluded":0,"status":null,"support":4081,"value":0.798833997242286},"S|P_diff":{"excluded":0,"status":null,"support":4081,"value":0.6233437162811941}},"20261008":{"N6|J_native":{"excluded":0,"status":null,"support":4081,"value":0.5301302876668892},"N6|P_diff":{"excluded":0,"status":null,"support":4081,"value":0.48275720372200775},"S|J_native":{"excluded":0,"status":null,"support":4081,"value":0.9145160837030211},"S|P_diff":{"excluded":0,"status":null,"support":4081,"value":0.6567752529376606}}}

b3_marginal {"20261006":{"spearman_H_J":{"value":0.7937383039056948,"windows":4081},"spearman_H_L":{"value":0.08736085798130062,"windows":4081}},"20261007":{"spearman_H_J":{"value":0.793643610814244,"windows":4081},"spearman_H_L":{"value":0.10864086211407896,"windows":4081}},"20261008":{"spearman_H_J":{"value":0.8048372912009976,"windows":4081},"spearman_H_L":{"value":0.10979233691430276,"windows":4081}}}

o11_totals {"average":{"C-med - S0":14.263862586305313,"N6 - S0":16.793534996573936,"S - S0":20.58769823065786},"note":"Native-relative totals are context; the former endpoint on these quantities was withdrawn. On identical support N6 − S0 = (N6 − C-med) + (C-med − S0).","systems":{"20261006":{"C-med - S0":{"days":243,"recordings":243,"value":16.272498103172687,"windows":4817},"N6 - S0":{"days":243,"recordings":243,"value":17.859862685273086,"windows":4817},"S - S0":{"days":243,"recordings":243,"value":22.86038307479033,"windows":4817}},"20261007":{"C-med - S0":{"days":243,"recordings":243,"value":15.697101775351154,"windows":4817},"N6 - S0":{"days":243,"recordings":243,"value":18.562957097422398,"windows":4817},"S - S0":{"days":243,"recordings":243,"value":23.107898916882444,"windows":4817}},"20261008":{"C-med - S0":{"days":243,"recordings":243,"value":10.821987880392095,"windows":4817},"N6 - S0":{"days":243,"recordings":243,"value":13.957785207026323,"windows":4817},"S - S0":{"days":243,"recordings":243,"value":15.794812700300799,"windows":4817}}}}

o3_pairs {"average":{"N6-1se - C-med":2.8606919299798914,"N6-1se - N6":0.3310195197112685},"note":"no band was specified for this contrast","systems":{"20261006":{"N6-1se - C-med":{"days":243,"recordings":243,"value":1.6390935659932826,"windows":4817},"N6-1se - N6":{"days":243,"recordings":243,"value":0.05172898389288661,"windows":4817}},"20261007":{"N6-1se - C-med":{"days":243,"recordings":243,"value":3.84806698373473,"windows":4817},"N6-1se - N6":{"days":243,"recordings":243,"value":0.9822116616634854,"windows":4817}},"20261008":{"N6-1se - C-med":{"days":243,"recordings":243,"value":3.094915240211662,"windows":4817},"N6-1se - N6":{"days":243,"recordings":243,"value":-0.04088208642256652,"windows":4817}}}}

P_diff x L. Per system and margins. Column order Q|L, n, days, J_native, H_native, C minus native, N6 minus C, S minus N6, S raw, S day-equal, N6 raw, N6 day-equal. Other quantities hierarchical day-equal on own support. No within cell W contrasts.

20261006 [-52.60319709777832, 159.0822696685791, 379.91700172424316, 681.7958831787109]

Q1|L=1-26 287 155 255.35024376697558 42.33217469335499 -2.403059830398493 6.597289045412492 1.917380683956124 0.6376306620209059 0.6839784946236559 0.42857142857142855 0.40483870967741936

Q1|L=27-52 234 141 287.33605028843976 57.32564224721986 7.546247969280641 3.9626422252002 8.975740829082174 0.7094017094017094 0.7204491725768322 0.3717948717948718 0.3599290780141844

Q1|L>=53 296 140 182.9877684170805 52.72263420048021 13.228914366344844 9.106549358099413 -0.3052807978729413 0.5912162162162162 0.5663095238095238 0.28378378378378377 0.2898809523809524

Q2|L=1-26 202 128 299.8195239840435 48.841798881661575 6.840342541658456 -0.9618262848571402 6.627249430700941 0.7029702970297029 0.7194010416666666 0.3465346534653465 0.3111979166666667

Q2|L=27-52 241 138 219.7530110089557 45.66133501008237 15.276518127701562 -4.43713466363411 7.629993131995108 0.6348547717842323 0.6620772946859903 0.25311203319502074 0.257487922705314

Q2|L>=53 373 141 171.66988734513296 56.650815024181895 2.220197197411568 1.6086201510165872 5.281628993352004 0.5576407506702413 0.5765619723066531 0.2949061662198391 0.30131712259371835

Q3|L=1-26 221 142 297.0918392060268 47.799545689360485 26.821280128356744 1.2922469545594222 3.1294236898181924 0.8009049773755657 0.8272300469483568 0.3755656108597285 0.36490610328638495

Q3|L=27-52 239 141 320.48317317955764 65.01834819464275 17.950382718327543 -1.2354682514336566 2.43898927752343 0.8410041841004184 0.8449172576832151 0.3263598326359833 0.3364066193853428

Q3|L>=53 356 141 283.80666845220236 100.45105165910194 17.786635948812567 0.49575831144954574 10.172985134926448 0.7387640449438202 0.7283012495778454 0.2556179775280899 0.26389733198243837

Q4|L=1-26 255 144 341.1951711260134 43.32201243499655 22.69412133527301 -12.465927305129592 12.205503191869905 0.8196078431372549 0.825925925925926 0.3607843137254902 0.35233134920634923

Q4|L=27-52 255 145 375.8435359180457 99.84684740953347 18.64791314644097 1.8606520768735153 -0.5861624992612154 0.8745098039215686 0.8658620689655172 0.34901960784313724 0.34988505747126436

Q4|L>=53 306 141 401.041087390486 111.33249959251933 2.9395519481245156 3.3630909814456125 8.721925340886944 0.8529411764705882 0.8549645390070921 0.30718954248366015 0.35141843971631204

Q5|L=1-26 303 162 417.0500229926936 64.29774990638573 20.072281147607242 3.484047063227175 3.38229959417922 0.8481848184818482 0.8478395061728394 0.41914191419141916 0.42829218106995887

Q5|L=27-52 230 144 501.52412028659546 96.82845957151251 26.709859257911365 5.3690565151027805 5.000264569347079 0.9347826086956522 0.9432870370370371 0.3652173913043478 0.3235119047619048

Q5|L>=53 283 131 380.9297953934503 110.03573015488361 16.50626326143717 -2.8899848338597933 6.3872656134092205 0.9575971731448764 0.9486005089058525 0.26855123674911663 0.2774809160305344

Q1|all L 817 233 244.28113581818118 50.99329898503065 5.423167831806138 3.1068175759012515 5.909028082705663 0.6413708690330477 0.6550224810954425 0.3598531211750306 0.36901185366850603

Q2|all L 816 228 233.5572050137119 50.511083824792415 7.684503570602043 0.5614897558448089 3.705551816907193 0.616421568627451 0.6455200501253132 0.29534313725490197 0.29841966026176553

Q3|all L 816 219 297.06665808288346 67.61969811540366 23.71515747714008 0.2808853218824585 6.027692051215672 0.7855392156862745 0.7962075088787417 0.3088235294117647 0.31032470826991376

Q4|all L 816 226 372.35516237719435 79.41407522337293 15.263741669551234 -2.3593535404318198 6.459534527367018 0.8492647058823529 0.8451731282483496 0.33700980392156865 0.3561648405674954

Q5|all L 816 230 434.57266915070903 92.82694929655912 22.225726261284905 2.7658981128835514 5.259841518397206 0.9105392156862745 0.9099844720496895 0.35171568627450983 0.3424189095928226

all Q|L=1-26 1268 233 330.9695357455605 52.92749507357829 12.781438083596425 -0.3468173084925717 5.396158299541367 0.7634069400630915 0.7826821373526751 0.39037854889589907 0.37871143975663035

all Q|L=27-52 1199 224 358.11337991576664 70.8475286157017 18.1941188437828 0.3504328744929314 8.826838463453022 0.798999165971643 0.8059568903318903 0.3327773144286906 0.3280161306947021

all Q|L>=53 1614 178 281.93908351341065 83.25450004804348 13.629463128039975 1.9941391202190213 7.226947724221103 0.7298636926889716 0.74263438331515 0.281908302354399 0.2834216533448193

20261007 [-42.49108135700226, 180.60123920440674, 402.8872489929199, 676.3753890991211]

Q1|L=1-26 266 150 267.0824814392373 45.53938660596602 7.893215847311464 3.7268769293094035 7.2637365784687065 0.34962406015037595 0.3496666666666667 0.8308270676691729 0.800888888888889

Q1|L=27-52 242 146 215.3276304545755 41.480308927189654 19.02773399168713 13.286673955930189 -1.4270471858554599 0.4090909090909091 0.39668949771689493 0.7148760330578512 0.7187214611872146

Q1|L>=53 309 139 127.41951973405921 44.039478179213276 -0.8506093890780823 -2.6033846738200506 3.2949111666341127 0.26537216828478966 0.25503597122302163 0.6925566343042071 0.6931654676258993

Q2|L=1-26 196 127 278.69496462832984 34.074864942809135 20.357786570335033 9.580035512352916 -0.7749802039878055 0.3826530612244898 0.35564304461942253 0.7091836734693877 0.7191601049868767

Q2|L=27-52 235 138 260.42187962287267 53.04222400696623 20.930229701419584 4.424980502326637 -0.7291560349474484 0.3446808510638298 0.3617149758454106 0.6893617021276596 0.697463768115942

Q2|L>=53 385 147 163.078315711822 51.996746185047684 10.779851236688206 -0.8485950159651539 5.155659689508143 0.35844155844155845 0.3185617103984451 0.6675324675324675 0.6942176870748299

Q3|L=1-26 232 132 344.76521674418797 47.54480984858311 10.403818554409662 6.975391763963003 8.057005316826224 0.4870689655172414 0.48749999999999993 0.7629310344827587 0.7563131313131313

Q3|L=27-52 243 144 350.0118865626726 84.98657074292913 17.42519527562898 0.1571848877503525 -2.2702339957140363 0.5637860082304527 0.5364583333333334 0.6872427983539094 0.678587962962963

Q3|L>=53 341 141 336.7185915189755 113.6659816802936 19.00621032168876 4.912498185626256 13.062616387189324 0.5865102639296188 0.6012664640324215 0.6774193548387096 0.6699088145896657

Q4|L=1-26 274 150 323.3042095967448 46.687696641679565 -2.0028279023950275 -3.0349150175157806 5.985917631965109 0.49635036496350365 0.5065555555555555 0.7518248175182481 0.7614444444444445

Q4|L=27-52 239 146 424.6487012528271 110.00746797061935 8.618431928261412 -3.2614277628927106 11.981294390283217 0.6317991631799164 0.6252283105022831 0.7154811715481172 0.7210045662100456

Q4|L>=53 303 143 355.6145260606401 125.06251735242388 22.7282654513627 0.6370000573688965 10.192235427307958 0.66996699669967 0.6811188811188812 0.7293729372937293 0.7517482517482518

Q5|L=1-26 300 164 426.10474910357925 62.62697742906929 9.06730453854735 7.267775426311161 3.2055856621006877 0.5333333333333333 0.5372967479674796 0.78 0.7976626016260162

Q5|L=27-52 240 151 433.91084443970715 94.40123246724825 26.229307885567295 13.177833239330116 7.571952808496494 0.7083333333333334 0.6764900662251656 0.7791666666666667 0.7609271523178809

Q5|L>=53 276 138 463.3874110773332 141.35478649801388 46.579031118418875 -2.6407950782282015 9.461279067831304 0.7898550724637681 0.7830917874396135 0.7644927536231884 0.7321256038647342

Q1|all L 817 229 220.87726614330077 46.642661435037375 7.769671545298244 4.672910939357368 6.922860249270283 0.3353733170134639 0.3494610799195952 0.7441860465116279 0.7559367851944271

Q2|all L 816 213 253.59976953067337 52.505143826602776 15.540723955677548 3.422871333757482 2.7225952787632384 0.3602941176470588 0.3759631865265668 0.6838235294117647 0.703461509799538

Q3|all L 816 224 346.4925217279111 82.25241228573204 21.966145123365898 10.661596953789212 3.8956184881140823 0.5514705882352942 0.5521147379406308 0.7046568627450981 0.7139220650381365

Q4|all L 816 236 349.3347040732762 87.06103426315913 8.462972436211507 -1.8856752709300455 5.712783038093944 0.6004901960784313 0.58716202582728 0.7328431372549019 0.7389628732849072

Q5|all L 816 236 448.0620887669758 93.6561246226681 25.27417277456705 4.761387839866618 8.503213788275419 0.6715686274509803 0.650751614205004 0.7745098039215687 0.7723348802797956

all Q|L=1-26 1268 233 330.1795457096834 47.801130134528115 10.078753579464198 2.755374801344823 6.112017790448871 0.4550473186119874 0.4450694008507692 0.7705047318611987 0.7669622874810959

all Q|L=27-52 1199 224 359.63765566407847 75.41577315474035 18.401628149915286 6.279594695100739 0.6297474545371002 0.5321100917431193 0.5313583861574933 0.7172643869891576 0.7145986330138115

all Q|L>=53 1614 178 289.937085929229 91.77249317169085 18.342665594600398 1.0805636664069536 8.199956290237582 0.5210656753407683 0.5410940490624893 0.7026022304832714 0.716637507128254

20261008 [-45.16130089759827, 163.17421197891235, 381.15737438201904, 649.2149829864502]

Q1|L=1-26 265 152 261.6005920017009 45.97141479591999 11.457144902207656 7.714870782752824 -0.404876280626253 0.6415094339622641 0.6348684210526315 0.8264150943396227 0.8285087719298246

Q1|L=27-52 231 145 284.9079041698331 60.79833002736321 12.378513386437174 5.892158310124407 1.1714394288771786 0.7056277056277056 0.7275862068965517 0.7662337662337663 0.7649425287356322

Q1|L>=53 321 143 190.26930936411054 45.0920924162649 11.796074113556266 -1.6557344782770718 -1.427585320228403 0.5794392523364486 0.5622710622710623 0.7102803738317757 0.7047785547785548

Q2|L=1-26 191 120 242.83049651456832 46.45546665356802 0.4145209745624838 3.193689957172633 0.49956860238144846 0.6701570680628273 0.6731944444444444 0.7696335078534031 0.7843055555555555

Q2|L=27-52 258 139 224.9919570154335 50.00936460448946 8.696917417665219 8.33147721573414 -4.309180331201497 0.6511627906976745 0.6366906474820144 0.7364341085271318 0.72242206235012

Q2|L>=53 367 146 159.79950769455607 62.268374268025106 3.3579634662223983 5.052766084030133 -2.2424183602318633 0.6021798365122616 0.6150684931506849 0.6948228882833788 0.7082925636007829

Q3|L=1-26 222 137 350.6402571356362 57.1728111855648 19.37478313575788 3.61231192291823 7.441207067805057 0.7072072072072072 0.690389294403893 0.7567567567567568 0.7610705596107056

Q3|L=27-52 234 139 294.82795520419774 83.02140825511651 7.315407950500446 1.6394378953947322 1.0725865766244012 0.8461538461538461 0.8201438848920863 0.7350427350427351 0.7266187050359713

Q3|L>=53 360 146 300.59448790699275 120.27016584968997 4.947994469911332 1.4238598280246362 3.852123993826064 0.7555555555555555 0.7643264840182649 0.7027777777777777 0.7115296803652967

Q4|L=1-26 275 147 375.07984733189414 50.28540045978782 14.170131967986569 6.83743312191207 0.615606706044057 0.8581818181818182 0.8840136054421768 0.7709090909090909 0.7973922902494331

Q4|L=27-52 256 152 400.09991135886844 120.74366314205137 11.818126860725792 10.17553033944817 8.974812630704212 0.88671875 0.8854166666666667 0.71484375 0.6993421052631579

Q4|L>=53 285 138 332.0441001852174 128.1044244027361 3.188810886533915 -0.8231343494255012 1.8671513724751414 0.8842105263157894 0.8518115942028985 0.7368421052631579 0.7080917874396135

Q5|L=1-26 315 168 387.6862120746743 75.97142793573933 -1.2504133591256035 2.2925642743488557 15.818591984235566 0.8095238095238095 0.8301587301587302 0.7492063492063492 0.7373015873015872

Q5|L=27-52 220 143 444.3297393966148 117.84234154148375 18.513074440965067 12.682071002318365 2.4740245978317166 0.9181818181818182 0.921911421911422 0.7954545454545454 0.7907925407925408

Q5|L>=53 281 132 415.3050566714371 139.4571285271032 16.509387012007174 4.621174630829684 4.6418353604188285 0.9430604982206405 0.9400252525252525 0.6761565836298933 0.6775252525252525

Q1|all L 817 230 259.7513573117437 54.67004676249874 13.41301101895372 2.53466760631344 0.5555360385941871 0.6352509179926561 0.638731884057971 0.7637698898408812 0.7716563146997929

Q2|all L 816 218 209.64707771215927 53.340120290090226 4.10552519522337 6.664196253717482 -3.978840394778686 0.633578431372549 0.6532427816831486 0.7254901960784313 0.7361193852019541

Q3|all L 816 224 313.498912192333 84.74408651609576 11.949931041639427 3.1119448383784594 3.6894453571384718 0.7683823529411765 0.7626523526077097 0.7267156862745098 0.7172884778911565

Q4|all L 816 230 367.6856437125844 95.23044553058087 9.513667927961174 5.775616325573707 3.218027627482869 0.8762254901960784 0.8718737060041408 0.741421568627451 0.7440476190476191

Q5|all L 816 235 403.4863995498262 103.45019071027734 6.350923079991833 4.260939920156306 5.345314861997374 0.8848039215686274 0.8800253292806485 0.7365196078431373 0.7227963525835867

all Q|L=1-26 1268 233 325.7034226671501 58.36349909401931 7.977235718487051 2.923343067028293 6.158647923075576 0.7460567823343849 0.7422233787419347 0.7744479495268138 0.7845737252452729

all Q|L=27-52 1199 224 351.72104249630104 90.20389415885234 13.800359973747819 6.884527111376207 2.2967340376934753 0.798999165971643 0.8070520253555967 0.7481234361968306 0.7353076363121006

all Q|L>=53 1614 178 279.64881859114763 96.01108483065973 8.92268568482905 2.2758376306755963 1.6007561787354596 0.7410161090458488 0.7565984934871254 0.7038413878562577 0.7108378604578207

## Selected immediately preceding discussion from one perspective, subject to audit. The new opposing commentary is at the start.

## 一　固定两臂、按组改选、逐窗改选
设 $J$ 为误差，$X=J(C)-J(S)$，$Y=J(C)-J(N6)$，$d=X-Y$。C 是各格原有校准，S 是单对象替换，N6 是同信息的一次前向修正。两臂均包含其实际出手门和回退。记 $W=E d$（登记 W2），$P=E d_+$，$N_-=E(-d)_+$，$L=P+N_-$，$b=W/L$。除明确标作总体命题的段落，E 按原样本层级取平均。逐颗先算正负部，再等权平均。
| 正式格 | W2 与原带 | 相对固定 S 的逐窗事后余量 | 保留的判读 |
|---|---|---:|---|
| AutoBot WOMD | +1.209，95% [−0.573, 3.070]，另一带 [−0.986, 3.466] | 26.611 | 方向未定，两项原判均为丁。 |
| Wayformer WOMD | +1.445，95% [0.829, 2.086] | 4.895 | 高于零，上端低于本格的预设幅度。 |
| AutoBot nuPlan 留出 | +3.794，日带 [1.981, 5.607]、聚类带 [1.755, 5.833] | 16.318 | 两条名义 98.75% 带均高于零且包含 Δ。 |
未做架构间正式差异检验。下文的“余量”一直以固定 S 为比较对象。它是知道每个种子、每个窗口的实际胜负后才有的 $N_-$。它与从整个替换菜单取最优所得的 H、将该菜单赢家迁移到其他种子的 T 是三个不同的量。
### 可以贯穿理论和实证的一条式子
如果选择器只能用信息 $\mathcal I$，令 $m=E[d\mid\mathcal I]$。条件均值为负时改用 N6，其他时候保留 S。相对两条固定规则中更优者的最大期望增量为
$$
G(\mathcal I)=\tfrac12\{E|m|-|W|\}.
$$
比较两个层级时，设 $\mathcal F$ 比 $\mathcal I$ 更细，$u=E[d\mid\mathcal F]$。在每个粗组内把细组的正负金额相抵，可得
$$
G(\mathcal F)-G(\mathcal I)=
E\min\{E[u_+\mid\mathcal I],E[(-u)_+\mid\mathcal I]\}.
$$
这是把 $|a-b|=a+b-2\min(a,b)$ 用在正、负金额上。**损失恰是同一粗组内两边都赢过的、能被抵掉的金额。** 若一组内胜者一直相同，粗化没有代价。若只在汇总后看见接近零的差，不知道是两臂一直相仿，还是组内反复换赢家。这个恒等式既适用于总体的条件决策，也适用于固定样本上按组看完结果的择优上限。后者允许偷看组内均值，不能当作泛化成绩。
### 从登记的车日方差直接算出上限
留出共 4,817 窗，243 个车日，先在录制内平均，再在车日内等权平均录制，最后车日等权。给某个训练种子或三颗的共同选择，记各车日差为 $z_i$，其均值为 $W>0$，方差 $v=n^{-1}\sum_i(z_i-W)^2$。知道当天全部结果也只能额外取回
$$
E_i(-z_i)_+=\tfrac12(E_i|z_i|-W)\le \tfrac12(\sqrt{v+W^2}-W).
$$
我核了原计算。双向聚类输出的第三项是按车日身份分组的方差分量 $c_3$，每组恰好一项，因此 $v=(n-1)c_3$。这里没有把聚类总方差直接当成车日方差。合并的 $c_3=0.5086573195$，得到 $v=123.0950713$ 平方毫米。对每颗也能分别算。全程只用原汇总。
| 可用信息，允许事后选臂 | 相对固定 S 的额外改善上界 | 相对逐颗逐窗改选，至少损失的份额 |
|---|---:|---:|
| 每颗逐窗，原参照 | 16.318 | 0%  |
| 每颗每车日一项 | 6.299 | 61.4%  |
| 每车日三颗共用一项 | 3.966 | 75.6%  |
| 仅按登记的城市层，三颗共用一项 | 0.339 | 97.9%  |
上界按千分之一向上取整，比例保守向下取至一位小数。三颗各自的车日上界依次为 6.499、6.580、5.818，对应的逐窗余量为 18.169、17.967、12.817。即使固定种子 08，仍至少有 54.6% 的余量消失在车日内部。共享车日上界和逐颗车日上界之差不能解读为种子效应，两个上界不能这样相减。
城市层一行还用了另一份原始方差信息。令 $s_c^2$ 为各层的样本方差，$n_c$ 为层内车日数。登记的城市分层日标准误满足 $n\,s_{\rm day}^2=\sum_c(n_c/n)s_c^2$。五层含未认证组，最小层 19 个车日。层间方差满足
$$
v_{\rm between}=v-\sum_c \frac{n_c}{n}(1-1/n_c)s_c^2
\le v-(1-1/n_{\min})n s_{\rm day}^2=5.586979.
$$
把这个上界代回同一公式即可。脚本也按可能的层大小枚举，略得更紧的界，正文沿用简单式。这个数约束的是只按原城市层选一条规则的样本政策。它不限制城市内还能看道路、车速、预测等特征的规则，更不能用它指认误差来源。
**可证伪的含义。** 如果有人主张只凭这些城市层就能在原权重下比固定 S 再提高 1 mm，上述汇总已经排除这个说法。是否存在能在同一天内细分场景的有效规则，仍是开放问题。没有为此重开留出，也没有新增一组登记检验。
## 二　精度争议，补上出手与全窗之间的那一步
**我修正上一轮的证据权重。** 当时的弱相关合成例说明只给正负金额还决定不了区间，但它没有拟合出手部分的已公布带。你指出的旧带对现实样本很有用。它们让我们能做更有针对性的敏感性分析。
WOMD 的 $n=5858$，各颗共用场景索引，20,000 次百分位重抽。下文 $\tilde s=(u-l)/3.92$ 只是把 95% 端点换成正态等效尺度。重抽时不重新训练或拟合，$\tilde z$ 是描述性比值，原带和原判读保持优先。
| 范围 | 单颗等效尺度 06／07／08 | 合并尺度 | 协方差置零后的尺度 | 匹配口径的均值除以后者 |
|---|---|---:|---:|---:|
| AutoBot，$Ad$ | 1.142／1.110／1.651 | 0.908 | 0.765 | 1.492  |
| AutoBot，完整 $d$ | 逐颗带未在已用汇总中 | 0.930 | 条件范围 0.765–0.898 | 1.346–1.581  |
| Wayformer，完整 $d$ | 0.295／0.334／0.744 | 0.321 | 0.289 | 5.001  |
**为什么修正仍得到接近 1.58。** $A$ 是各颗自己的 S 出手标志，$D_A=E[Ad]=1.140733$，完整 $W=1.208618$。直接除以 0.764502，分别得到 1.492 和 1.581。前者口径一致。要让后者成为完整差值的条件上界，用到的是二阶矩关系，不能凭出手部分占净值 94.38% 就替代。
对任意一颗，设 $O=(1-A)d$，$w_o=E O$，$t_o=E|O|$，$p_o=(t_o+w_o)/2$，$n_o=(t_o-w_o)/2$。令 $s_*$ 表示从原经验分布独立抽 $n$ 次所得均值的真实重抽标准差。因为 $Ad$ 和 $O$ 逐窗不同时非零，精确地有
$$
 n s_*^2(d)= n s_*^2(Ad) + E O^2 + D_A^2-W^2.
$$
已知可替换场景数为 4,972，$O$ 的非零比例最多 $f=(4972-\sum A)/5858$。按 Cauchy 不等式与正负两侧分别集中在一个窗的极端上界，有
$$
 t_o^2/f \le E O^2 \le n(p_o^2+n_o^2).
$$
将逐颗 $Ad$ 的宽度代理代入，完整 $d$ 的逐颗等效尺度分别落在 1.142–1.155、1.110–1.162、1.652–2.137 附近。按方差相加、开方、再除以三得到表中范围。仅在这个模型里，若三颗 $Ad$ 的实际标准差同时缩至宽度代理约 80.6% 或更低，零协方差下最有利的比值才可能到 1.96。百分位带不保证这种近似误差的大小，负协方差也不受这个零协方差设定约束。**可以说观察到的跨零不需要强跨颗相关来解释，不能说样本设计必然使它跨零。**
### 近乎抵消，究竟解释了什么
单颗有 $\operatorname{Var}(d)=4PN_-+\operatorname{Var}(|d|)$。在 $Ad$ 上须用出手部分自己的金额，$L_A=L-T_{\rm off}$。按相应带宽代理，AutoBot 三颗第一项的份额约为 27.94%、33.93%、26.41%，Wayformer 完整 $d$ 约为 13.06%、14.64%、7.39%。AutoBot 的分歧大小本身确实很分散。不能把“净均值被抵消”和“方差主要由正负相反造成”合成一句。
比较两个完整 W2，不混用 $Ad$。把 $L$ 固定为逐颗先取绝对值再平均的金额，$R=\tilde s_{\rm pool}\sqrt n/L$，有 $\tilde z=b\sqrt n/R$。
| WOMD | $L$ | $b$ | $R$ | $\tilde z$ |
|---|---:|---:|---:|---:|
| AutoBot | 54.430 | 2.221% | 1.307 | 1.300  |
| Wayformer | 11.236 | 12.862% | 2.184 | 4.507  |
AutoBot 的净比例为 Wayformer 的 0.173 倍，按单位分歧金额折算的波动只有 0.598 倍，后者反而有利。两个比值相除恰是 0.289 倍的标准化均值。这支持你的比较方向。$R$ 的分子来自先跨颗平均再重抽，分母则是各颗分歧质量的均值。因此 $R$ 同时受幅度离散和跨颗配对的影响。这是算术解释，不能独立归因于训练随机性或判断模型的信息量。
**为何二阶矩不能删。** 记 $Z_i=\sum_jd_{ij}/3$。实际均值重抽方差可给出 $E Z^2=n s_*^2+W^2$，两个分位数只给了近似的宽度，无法精确还原 $s_*^2$。若只问三颗同选一臂能保留多少，确实只缺 $E|Z|$。若问跨颗平均后的方差由多少均值抵消和多少幅度变化构成，则还需要 $E Z^2$ 或等价的准确二阶量。留出车日已有这个量，WOMD 的已交摘要没有给出。
## 三　复现的是动作、收益金额，还是赢家？
### 能定量支持的部分
若 $\sigma_j$ 为同一内积下每颗中心化向量的长度，$\sigma_m$ 为三颗平均后的长度，可识别
$$
r_w=\frac{9\sigma_m^2-\sum_j\sigma_j^2}
{2\sum_{j<k}\sigma_j\sigma_k}.
$$
这是以每对长度的乘积加权的相关均值。它不能辨认每对各自的相关、胜者一致率、共同信息的比例或重训随机种子总体的方差分解。WOMD 以带宽代入时只作近似。留出集可直接用分层日标准误，也可以用第三个聚类分量恢复全体车日等权、总均值中心化的相关，两者的权重略有不同。
| 范围 | $X$ | $Y$ | 差值 |
|---|---:|---:|---:|
| AutoBot WOMD，等效宽度 | 0.394 | 缺 | 0.217，仅 $Ad$  |
| Wayformer WOMD，等效宽度 | 0.310 | 0.385 | 0.153  |
| AutoBot 留出，按分层日标准误反算 | 0.457 | 0.487 | 0.221  |
| 同一留出，车日直接中心化 | 0.463 | 0.486 | 0.224  |
最后两行是同一数据的两种计算。第一行 $X=AX$，$Ad$ 包含各自出手集合的变化。即使把 AutoBot 的全部宽度都当成精确标准差，上一节弃权项的保守范围也只把完整 $d$ 的 $r_w$ 限在约 0.042–0.252。表里的 0.217 不能直接填过去。
**可以进一步测到两臂一起涨落的部分。** 同一颗内的 $\langle X,Y\rangle=(\|X\|^2+\|Y\|^2-\|X-Y\|^2)/2$。合并行也一样。先中心化，固定比较同向均值 $(X+Y)/2$ 与差值 $X-Y$，计算三颗平均后的平方长度除以单颗平方长度的平均。
| 量 | 留出车日直接中心化 | Wayformer WOMD 宽度近似 |
|---|---:|---:|
| 两臂平均 | 68.21% | 56.76%  |
| 两臂之差 | 47.97% | 41.05%  |
同一车日上，两臂相对校准的收益常一起升降，平均掉种子后两臂之差的起伏收缩得更多。共享校准、共同的场景难度以及动作重合都可能产生共同变化。**可写的是差值的金额共变较弱。** 这些百分比是特定中心化下的平方长度比。即使各颗正交，平均也保留三分之一的平方长度，不能拿它当作选择器可兑现的比例。
### 不用带宽也能确认的跨颗共同性
AutoBot WOMD 原程序对三颗出手集合取并集。三颗大小分别为 4,230、3,733、3,513，并集 4,354。大位移组按每颗 S 出手位移严格高于该颗第 80 百分位定义，大小 846、747、703，并集 1,516。
对任意三组，设大小之和 $s$、并集 $u$、三重交集 $k$。三个两两交集大小之和为 $s-u+k$，且 $\max(0,s-2u)\le k\le\min(\min_j s_j,\lfloor(s-u)/2\rfloor)$。所以
- 至少 2,768 窗三颗 S 同时出手。随机等概率挑一个实际出手的“种子、窗”组合，再随机选另一个种子，它也出手的比例在 86.18%–92.67% 之间。原出手率就高，不能只凭此证明信号强。
- 大位移组的两两交集之和至少 780，最多 1,170，同样定义的复现率在 33.97%–50.96% 之间。若在每颗原出手集合内独立均匀选等量的窗，两两交集之和的期望为 $\sum_{j<k}|A_j\cap A_k|(|G_j|/|A_j|)(|G_k|/|A_k|)$，至多 425.885。观察到的重合至少是该期望的 **1.83 倍**。
这个比较固定了出手集合与各颗配额，未控制速度、道路或其他尺度。它是用原计数算的事后参照，没有做显著性检验。大位移要先计算 S，不能据此宣称已有廉价门。**不同训练实例会在部分相同场景里产生大位移，这个结论可以保留。谁的 ADE 更好仍须另问。**
## 四　即使知道全部配对差的边际分布，跨颗照搬也能从赚变亏
令 $j$ 为供体训练实例，$k$ 为目标实例。供体的 $d_j<0$ 时给目标用 N6，否则用 S。并列时以一半概率改用 N6。按所有不相同的有序种子对等权计算，定义相对固定 S 的改善
$$
T_{\rm arm}=-E_{i,j\ne k}[\{1(d_{ij}<0)+\tfrac12 1(d_{ij}=0)\}d_{ik}].
$$
这是事后迁移诊断。供体的真实胜者需要同一场景的真值，不能当部署输入。把它和替换菜单的原登记赢家迁移量 T 分开。
### 一个可以手算的反例
在每组中取以下两行各自的三次循环移位，得到六个等权场景。每列对应一颗，括号内就是该场景三个 $d$ 值。
| 构造 | 前三行的母行 | 后三行的母行 | 两颗胜者相同的比例 | 照搬增量 |
|---|---|---|---:|---:|
| 甲 | (−6, −1, 3) | (1, 1, 2) | 2/3 | +1/12  |
| 乙 | (−6, 1, 1) | (−1, 2, 3) | 1/3 | −7/12  |
每一列的取值集合相同，每一行的和相同，各对协方差也相同。两组都给出同样的逐颗金额、合并后的金额、任意单列均值的理论重抽分布和合并均值的理论重抽分布。只有把一个训练实例的符号与另一个实例的金额交叉相乘，才看出照搬收益方向相反。三颗均值的绝对值和二阶矩也不能替代这个交叉量。
### 按 AutoBot 的量级和支持再核一次
我用同一变换在完全合成的 5,858 行表上复核。两张表都保留 886 个结构零、三颗出手和大位移组的计数与并集、逐颗 W2 与绝对金额、出手及大位移组净贡献、弃权绝对金额。还把三条出手带、合并出手带和合并完整带的五个宽度代理作为合成均值重抽标准差目标。两张表中每列的取值分布、完整差值协方差、每行的三颗均值都逐一相同。
| 合成结果 | 甲 | 乙 |
|---|---:|---:|
| 可替换窗上的平均两两同胜率 | 64.64% | 46.06%  |
| 可替换窗上三颗同胜率 | 46.96% | 19.09%  |
| 逐颗逐窗最优相对固定 S | 26.611 | 26.611  |
| 逐窗三颗共选的最优增量 | 19.650 | 19.650  |
| 照搬另一颗赢家的增量 | **+4.025** | **−4.177**  |
**这两行迁移收益没有在 AutoBot 上实测。** 数值构造有意选择一组共同底表以展示反号。它没有拟合原数据的所有臂级联合约束或每条分位带端点，也没有重建轨迹。独立的 20,000 次合成重抽只检验量级，最大端点偏差约 0.10 mm。合成设计之间的不可区分性由排列证明，不依赖模拟近似。现有论文里最安全的用法是给出六行证明，大构造留作复核材料。
### 一个更有用的可证伪关系
设 $H_{\rm one}=N_-$ 是每颗每窗自己看完结果再选的额外金额，$H_{\rm common}=E_i(-Z_i)_+$ 是每窗三颗必须用同一臂的额外金额。均以固定 S 为参照。先均匀随机挑一颗供体，再把该颗赢家给全部三颗共用。它在供体自己身上取得 $H_{\rm one}$，在另外两颗平均取得 $T_{\rm arm}$。逐窗最优共同选择不会更差，故
$$
H_{\rm common}\ \ge\ \frac{H_{\rm one}+2T_{\rm arm}}{3}.
$$
由此，假如共同事后余量真的只有逐颗余量的 20%，直接照搬赢家至多得到逐颗余量的 **−20%**。反过来，只要测到平均照搬不亏，就可排除共同事后余量低于三分之一。这不能把相关系数代入，也不能把共同事后余量等同于实际可预测收益。
**建议按问题选补算。** 问共同选择最多能保留多少，取 $E|Z|$。问能否照搬，取 $T_{\rm arm}$ 并另报两两同胜率、并列率和有效分母。问精度构成，取 $E Z^2$。问部署能否取到，需在独立数据上评价使用合法信息的明确选择规则。原有逐颗带只能帮助其中一部分。本轮不追加任何读取。
## 五　正文理论怎样组织
### ADE 的逐帧可加性值得作为第一条引理
对给定事前信息、候选轨迹及不依赖未来的可行性约束，任一事前动作的条件期望 ADE 等于每帧条件期望距离的平均。即使轨迹受动力学约束，也只需每帧未来位置的条件边际分布来比较固定动作。若每帧误差在当前预测周围条件中心对称，凸性使每帧的移动都不能降低期望距离。允许保持原输出时，最优期望改善是零。
整轨迹事后先算每条候选的总误差再取最小，最大化在帧平均之外，通常要看误差怎样跨帧共同变化。若各帧允许完全独立拼接，事后最优也能逐帧分开。换成非逐帧可加的目标，前一条引理也需重新检查。这两点限定了理论的外推范围。
沿用三帧构造，给定 $h_+\ge h_-\ge0$，令 $r=6h_+-2h_-$、$c=8h_+-4h_-$，误差每帧为 $\pm r$，符号为 $+++,+--,-+-,--+$ 各四分之一。动作可保持或每帧移 $-c$。正号占比为 $f$ 时改善 $2rf-c$。所以原世界的事后值为 $(2r-c)/4=h_+$，镜像为 $3(4r/3-c)/4=h_-$。两世界逐帧边际相同。仅改变帧间耦合就能对调原值和镜像值。重复帧块仍成立。
此外，保持同一未来分布和两项事后量，用与未来独立的开关以概率 $\lambda$ 在选之前透露赢家，其他时候一无所知。最优决策收益就能遍历 $[0,h_+]$。这一步改变可用信息的结构，只是说明两个事后量不能识别决策价值，不能声称真实模型获得了未来信息。逐帧边际引理、上述构造、再到二选一的 $G(\mathcal I)$，可以组成审计论文的理论主线。
### 关于收缩、N6 位移和投影
- **收缩。** 你指出了证据重复的风险。能找到 $t$ 使 $tV_S>V_N$ 且 $tM_S<M_N$，在两臂收益为正、$V_S>V_N$ 的条件下与效率比较相联系。三颗共用同一个 $t$ 还要求各自的可行区间有交集。真实确定性收缩满足 $V(S_t)\ge tV_S$，有时严格更好。例如一帧误差为 1、移动 −2，原增益为零，移一半后改善 1。留出共用 $t=0.65$ 的保证有说明作用，不作为独立实验，也不产生可省前向的策略。
- **AutoBot WOMD 的可判门槛。** $M_S=67.978$ mm，按合并均值，要用线性下界证明存在既少移动又超过 N6 的收缩，需 $M_N>M_S V_N/V_S=63.033$ mm。现有 $M_N\ge E|Y|=54.187$ 只给出效率比至少 0.860。不能写“WOMD 不成立”。07 的原始 S 已略输 N6，单补 $M_N$ 也无法让每颗都满足同一条线性充分条件。
- **逐次位移公式正确，现有导出不够。** 在同一颗、同一外折和速度层内，合法非零出手位移为 $\kappa_f m_{fk}$。所需总量为 $\sum_{f,k} n^{\rm act}_{fk}\kappa_f m_{fk}/5858$。$m_{fk}$ 由该折拟合残差的中位数给出。程序按折保留选择参数，同时另记总出手数。只凭这些字段无法恢复各格乘积。若旧件已有步长表及分格计数或真实修正向量，可不再取评估真值。若需重建折内残差，必须另核用途。
- **旧带的成本低于重算。** AutoBot WOMD 阅读器在各颗的汇总对象中写入 W1、W2、W4 的描述性 A95。当前已准许的联合读数和事后汇总没有给出每颗完整 W2 带。若审稿确实需要，先请原端确认历史版本和这几个已存字段能否窄范围投影。它比重放评分更有针对性。这里仅查了源码和旧范围，没有开该类原件。
- **投影。** 冻结 v0.10 针对删除动作和相应最佳模态，规定零误差帧单位向量取零。把基点换到投影后的输出，令该点残差为 $e$，横向位移为 $b_\perp$，$F(t)-F(0)=E[\|e\|-\|e+tb_\perp\|]$，沿用同一长度单位。$g(t)=-tE[\hat e\cdot b_\perp]$，逐帧余项上界取 $\min(t^2\|b_\perp\|^2/(2\|e\|),2|t|\|b_\perp\|)$，在零误差帧用第二项。可复用不等式的数学推导。具体实验、基点和原消融的适用范围要分开。
在零误差帧，$g$ 取零，但实际变化是 $-|t|\|b_\perp\|$。右导数为 $-\|b_\perp\|$，左导数为 $+\|b_\perp\|$。所以写 $g=tF'_+(0)$ 需要零误差帧的横向步长也为零等条件。做开发集机制分析时优先保留投影净值、镜像和曲率的区分。该项排在正式多架构比较之后。
## 六　怎么影响下一次读取
### DenseTNT 的预测保留原文，先说明可判条件
首读仍用既有八项主表和 33 列补表，沿用同一场景、同一过门集合的正式合并规则。按申请三颗须全部收货，科学上通过的颗数可以少于三颗。交付后先报身份、分母、W2、原带和原判读，随后在同一份汇总上做下列事后核对。以下是对负责人自述预测的操作解释，本次未核私人台账的封存时刻。
1. **差值的推算相关严格低于两臂，原概率 0.70。** 对 $K\ge2$ 颗同样使用 $\tilde s=$ 同级带宽除以 3.92。上文相关公式中的 9 改为 $K^2$，比较 W2 是否严格小于 W1、W4 的两个值。缺必要带、成员或支持不一致、分母无定义时不计分。若代理超出合法相关范围，照报失配并标为不可用，不截到边界。该事件即使命中也只涉及金额的近似共变。
2. **每颗通过者的方差抵消份额均不超过 40%，原概率 0.75。** 从直接配对正、负金额和该颗 W2 的等效带宽算 $4P_jN_{-,j}/(n_j\tilde s_j^2)$。核实 $P_j-N_{-,j}=W_j$、总金额与补表一致，$n_j$ 用实际共同场景数，不能乘种子数。零颗不算预测成功，缺必要量不作全体命中判读。它衡量的是宽度代理下的份额，不能冒充已知真实方差。
第二条还要对照结构零。如果 $d$ 仅能在占比 $f$ 的场景非零，那么 $E d^2\ge L^2/f$。因此在真实经验方差非零时，抵消份额至多 $(1-b^2)/(1/f-b^2)\le f$。如果有效比例本身不超过 40%，这条预测对精确矩几乎没有区分力。用带宽代理时会有近似误差。两条概率各只有一次检验机会，不能据此评定概率校准优劣。
### 我会怎样排论文工作
- 正文先报已登记的模型级直接比较。理论用逐帧边际与整轨迹择优、按信息分组的二选一价值。把留出车日上界放在这两个命题之后，作为不用新增访问即可检验的实证例子。大位移重叠作为对“完全不复现”的纠偏。
- 附录放跨颗协方差、合成反例、弃权补救上限和共同收缩系数。前一轮的 98.48% 说明 N6 胜出金额主要在哪些窗口，0.405 mm 则排除了只在 S 弃权时补救这一条路线。两者是同一证据的相对和绝对表达，择一作主句。
- 不为本轮增补 DenseTNT 首读字段。若以后只能取一个新的配对量，想检验“谁赢能否跨颗复现”就优先取有序跨颗照搬净值及并列定义。只想量化共同事后上限，则优先取 $E|Z|$。只有协方差仍不足以恢复任一项。以现有资料，两项均没有实测。
### 最值得采用的实证建议，再多走一步
外审第 21 节建议保留大位移组内已有 S 输出，其余全部回到 C。记为 $S_G$。相应地再构造 $N_G$，组内保留原 N6 的实际输出，组外回 C。G 严格用 S 相对 C 的位移定义，留出对应原表 $G'$。两个截断都没有强制原来弃权的 N6 出手。三个量都可由原汇总得到。下表是全体分母的贡献，绝非组内每窗均值。
$$
V(S_G)-V(N6)
=\underbrace{E[1_Gd]}_{\text{同组比较 }S_G-N_G}
+\underbrace{(E[1_GY]-E[Y])}_{\text{N6 在组外改回 C 的效果}}.
$$
| AutoBot | 同组比较 06／07／08 | 同组合并 | 组外 N6 改回 C | $S_G$ 相对完整 N6 |
|---|---|---:|---:|---:|
| nuPlan 留出 | +2.415／+1.390／+0.356 | +1.387 | +0.847 | **+2.234**  |
| WOMD | +2.116／+1.228／+1.906 | +1.750 | −5.607 | **−3.857**  |
**六个逐颗点值均朝同一方向。** 在 S 的大位移组内，保留两臂原有门时，S 相对 N6 的净贡献为正。对照完整 N6 出现的域间反号，由组外那一项改变了合计方向。另一个有用对照是 S 出手但未入大位移组的窗口。留出三颗分别为 +2.399、+2.418、+1.417，WOMD 分别为 −0.126、−1.253、−0.449。这部分在两个域内均逐颗同向，跨域换号。它比只讲相关大小更能指导下一步检验。这里没有组间交互的正式区间，不能把六颗当独立试验。
外审关于位移的数值也成立。留出 $S_G$ 相对 C 改善 4.764，N6 改善 2.530。$S_G$ 平均位移 25.537，N6 至少 38.830，差的下界约 13.293 mm。分别看三颗，$S_G$ 的收益都更高、移动都更少。它说明在这批数据上，不必保留 S 的全部移动预算才能超过原 N6 点值。即使限制在已选动作或回退轨迹里也能做到。该结论不要求推断收缩轨迹的收益。
**它仍然用到了完整菜单计算，且分点来自每颗整批出手窗。** 不等于廉价可部署的门，也没有等同两臂的出手率。要问现象是不是速度或场景尺度带来的，才需要开发集同折、同资格和同配额的廉价门。就现有结果，下一项有区分力的机制对照是在大位移组和其余出手组内区分双方都出手与仅 S 出手，而非新增全套模型前向。
### 对精度，同意比较方向，保留原毫米尺度
外审第 5 节提供了更短的验证。直接从完整带左、右两侧到点值的距离计算，不必换算标准误。
| WOMD | 左距／右距，mm | 各自除以直接分歧金额 L | 净比例 |
|---|---:|---:|---:|
| AutoBot | 1.782／1.862 | 3.274%／3.420% | 2.221%  |
| Wayformer | 0.616／0.641 | 5.485%／5.702% | 12.862%  |
按毫米，AutoBot 带宽是 Wayformer 的 2.899 倍，两个点值都小于前者的左距，都大于后者的左距。按分歧金额归一，AutoBot 两端的波动反而较小，两个净比例却分居两组归一左距之外。两种说法同时为真。正文只需这张表支持“按每单位分歧衡量，AutoBot 均值抵消更强”，没有必要把精度差唯一归因给抵消或噪声。
**原答第 6 节及技术附记的非正态论证。** 我重新推了关键界，并用原始未舍入端点复算。以下仅是固定样本的重抽分布诊断。原场景带继续作为统计结论。
- 把某列的理想重抽均值标准化为 T，记 $w_i=(z_i-\bar z)/(n s_*)$，则 $\sum w_i^2=1$，$T$ 为从这些权重独立抽取 $n$ 次之和。$r=ET^3=\sum w_i^3$，$E(T^2-1-rT)^2=2-3/n+\sum w_i^4-r^2\le2.5-3/n$。最后一步取概率 $w_i^2$，利用数值跨度至多 $\sqrt 2$。原答对 AutoBot 完整带的两侧尾概率取至少 0.021，若 $s_*\le0.620$，残差二阶矩至少 2.550，超过 2.4995。由此 $W/s_*<1.950$。不需要对三对协方差另作假设。
- 出手三列另用支持数和绝对金额限制大跳跃。复核了原答技术附记的三、四次幂和、特征函数实部及大参数界、辅助平滑尾积分。若标准差分别不超过 0.90、0.96、1.36，则根据各列较近端点，绝对尾概率上界依次为 0.03993、0.04182、0.04178，均低于 0.044。在线性分位和独立蒙特卡罗解释下，每列观测到至少 1,000 个这样的偏差，三列误排除的合并 Chernoff 界约为 0.000816。可用固定阈值事件或第 1,000 大顺序统计量处理随机端点。共同抽样矩阵不妨碍用并合界。
- 由第二节逐颗不交支持公式，完整三颗的协方差之和非负时，重抽均值尺度大于 0.631 mm，比值小于 **1.92**。这比把宽度直接当标准差得到的约 1.58 更保守。这里的模拟限定以常规独立随机重抽解释登记程序，不是对固定伪随机序列的逻辑必然结论，也没有给选择过的论文假说提供新显著性水平。原答关于 Wayformer 的反向界也核过，保守比值大于 2.14。长证明留在技术材料。
### 理论上采纳与不采纳的意见
1. **迁移只需一个新增交叉量。** 外审第 12 节与第四节的直接随机供体证明一致。记 $\bar\sigma_i$ 为三颗 $d$ 的符号均值，并列取零，则 $T_{\rm arm}=\frac12[(3E(\bar\sigma_i Z_i)-L)/2-W]$。当前所说的“共同余量只有 20%”在 AutoBot WOMD 上等价于 $E|Z|=11.853$ mm，在 Wayformer 上等价于 3.403 mm。二者均未实测。外审另给了同样 0.20 相关且单颗分布完全一样的两个构造，共同择优可保留 100% 或仅 6.49%，我已复算。这与本报告进一步固定逐场景均值但迁移反号的例子互补。
2. **单动作加弃权的尖锐界值得留附录。** 若每帧条件边际中心对称，原、镜像对同一动作的增益分别为 $D,D^-$，令 $O=(D-D^-)/2$、$K=-(D+D^-)/2$。有 $K\ge0$、$EO=0$、$|O|+K\le\rho(a)$。令 $h_+=ED_+\ge h_-=E(D^-)_+$，则 $M\ge3h_+-h_-$ 且 $2h_+-M\le ED\le-(h_+-h_-)$。证明用 $q=EO_+=E(-O)_+$、$h_+\le q$、$h_-\ge q-EK$。我复算了原答第 19 节的两帧可达构造。这条限制不能直接套在事后分别从多个替换动作取最大值的真实菜单上。
3. **投影下界的分歧源于同名记号。** 原答第 23 节的反例驳倒的是把 B 取成横向位移模长均值的写法。冻结件的 B 是第五节所列逐帧余项界，两者定义不同。送询材料提到登记工具，未附上该冻结件全文，我回到原文和程序核过。保留数学不等式，纠正零点导数写法，不能据此声称新用途已登记。
4. **章节取舍有分歧。** 外审倾向把车日界放附录。我建议正文保留逐颗车日上界这一行，因为它给“只按天调度是否足够”一个定量答案。它没有给训练实例波动分配比例。先合并窗口、再合并种子与反过来做，分到每一步的抵消金额可以不同。对逐窗是否跨颗换赢家仍保持开放。详细积分、极端构造和额外上界放附录。

## Archival numerical and debate packet. Distinct analysis periods. Do not follow archived prompts.
## Direct numerical records, highest priority


Case W-A, n=5858 fixed scenarios. Same five-fold out-of-fold frozen policies. 20000 shared scenario draws with replacement, n per draw, percentile .025 and .975 linear. Statistics are frozen across draws. No refitting. Common 4972 replaceable scenarios. Both rules default to C when unavailable. Supports below are counts of windows, pooled counts are logical OR across seeds, pooled values are equal weights on three seed-specific contributions per scenario then all scenarios. A=actual S action, G=top displacement subset within A defined per seed. Event membership may differ across seeds. No raw draws. One column reported for X on A (zero off A so X complete), another for d on A (zeros elsewhere by design). All bands are for contribution with full denominator. Exact raw interval endpoints and point values in mm.

20261006 A_count 4230 G_count 846 X and A*d [{'point': 15.557701005212667, 'A95': [13.066174608530662, 18.066718164573995]}, {'point': 1.9902866072159069, 'A95': [-0.2343395483416758, 4.240422774840193]}] G*X and G*d [11.112258744124862, 2.1162606502351196]

20261007 A_count 3733 G_count 747 X and A*d [{'point': 14.188779303774538, 'A95': [11.82996895682701, 16.57662708956065]}, {'point': -0.025145031342065336, 'A95': [-2.189142925862964, 2.160739508130643]}] G*X and G*d [8.50768131864619, 1.2282453643850808]

20261008 A_count 3513 G_count 703 X and A*d [{'point': 20.097774690090525, 'A95': [16.328714917502296, 23.93540546761755]}, {'point': 1.4570564782405742, 'A95': [-1.7154481509118562, 4.756403225807106]}] G*X and G*d [15.028114437771105, 1.9056205940302047]

pool A_count 4354 G_count 1516 X and A*d [{'point': 16.614751666359243, 'A95': [14.385435155097298, 18.88857699081466]}, {'point': 1.1407326847048052, 'A95': [-0.6070601749538067, 2.9520073646642633]}] G*X and G*d [11.549351500180716, 1.750042202883468]

A-W full pooled W1 16.614751666359243 [14.385435155097298, 18.88857699081466] [13.876035998737105, 19.37581925282488]

A-W full pooled W4 15.406134165012304 [13.006884237270523, 17.787985834525262] [12.512527088408595, 18.20821436941551]

A-W full pooled W2 1.20861750134694 [-0.5734251959133233, 3.0702974815678545] [-0.9858570625917984, 3.4664660766476056]

Case W-B: 5858, 3 passing, 3247 replaceable per seed. X,Y,d seed and pooled point, .025 and .975 percentile, same resampling design. Compare endpoint types carefully.

[[20261006], 'W4', 0.7384591624353599, 0.16646338239966585, 1.309116717428778]

[[20261006], 'W2', 0.821394036138886, 0.23828533515388994, 1.395069280897627]

[[20261006], 'W1', 1.5598531985742463, 0.7961047839607397, 2.31628603814557]

[[20261007], 'W4', 0.4978884842379534, 0.08844576244063809, 0.9012313579867736]

[[20261007], 'W2', 1.1775891798054332, 0.5204794202623281, 1.830153413752942]

[[20261007], 'W1', 1.6754776640433864, 0.8778314732992775, 2.4800794235536965]

[[20261008], 'W4', 0.526430619823241, 0.020408252077829998, 1.0167082907190912]

[[20261008], 'W2', 2.336259443849596, 0.914105622984889, 3.8286314476461003]

[[20261008], 'W1', 2.8626900636728365, 1.3044301490266461, 4.478532336895182]

[[20261006, 20261007, 20261008], 'W4', 0.5875927554988514, 0.20385689922465605, 0.9619173117394414]

[[20261006, 20261007, 20261008], 'W2', 1.4450808865979718, 0.8288016987250114, 2.08576663196448]

[[20261006, 20261007, 20261008], 'W1', 2.0326736420968237, 1.24521882240382, 2.8301382553041097]

Case D-heldout A: 4817 windows, nested within recordings within vehicle-day. Use equal weights of 243 days, equal recordings within day, equal windows within recording. A day order and resampling signature common to all 12 rows; separate support from W. day.se is an actual reported analytical SE, not computed from the endpoints: square equals sum across cities (n_c/n)^2 times sample variance within city of paired day means divided by n_c. Day CI nominal 98.75% via studentized bootstrap, common bundle, 10000 draws. Cluster components are by vehicle, date and individual day key respectively; for grouping into k cells, each component is k/(k-1) times sum over cells of squared sums of deviations from global mean divided by 243^2. CGM variance component1+component2-component3 unless fallback. Use a component only at its legitimate aggregation level. Original X=S-C-med, Y=N6-C-med, d=S-N6. Average row is average across members at each day, then same computations.

S-C-med 20261006 point 6.587884971617644 day band 3.757916761131155 9.417853182104134 day SE 1.1171697596193042 cluster SE 1.1663999572740034 components [1.2517870875423085, 1.3571756626470615, 1.2484738898605732]

S-C-med 20261007 point 7.41079714153129 day band 4.1058320117653375 10.715762271297248 day SE 1.2834665778180885 cluster SE 1.5367651093283843 components [1.9243347677738687, 2.095190669859591, 1.657878436384379]

S-C-med 20261008 point 4.972824819908704 day band 2.2097645968337134 7.735885042983696 day SE 1.0895432238035134 cluster SE 1.5170477464143237 components [2.211982457455684, 1.2703563802278839, 1.1809049727827896]

S-C-med average point 6.323835644352546 day band 3.972577987387632 8.675093301317458 day SE 0.9299224952653414 cluster SE 1.131665417506124 components [1.1127576556871295, 1.0388196409345356, 0.8709106794423549]

N6-C-med 20261006 point 1.587364582100396 day band -1.415687927726003 4.590417091926795 day SE 1.198317005948769 cluster SE 0.8466564999602284 components [0.8223858934438, 1.3129504592778747, 1.4185091237967704]

N6-C-med 20261007 point 2.8658553220712446 day band -0.09716388728689918 5.828874531429388 day SE 1.199068502913999 cluster SE 0.9640724584826866 components [0.9569765847998836, 1.4005834489401274, 1.4281243285351595]

N6-C-med 20261008 point 3.1357973266342287 day band 1.1903515618634781 5.081243091404978 day SE 0.7553840396501519 cluster SE 0.8466554751563531 components [0.5990047286953661, 0.6871771507701644, 0.5693563858533006]

N6-C-med average point 2.529672410268623 day band 0.39621903201697517 4.66312578852027 day SE 0.8566997102270653 cluster SE 0.6675365197768509 components [0.4812675129378411, 0.6921509958355307, 0.7278135035375817]

S-N6 20261006 point 5.000520389517248 day band 2.209630267573716 7.7914105114607795 day SE 1.1154335281000658 cluster SE 1.2017624206380269 components [1.5562239028145328, 1.123120890334915, 1.2351118774916778]

S-N6 20261007 point 4.544941819460046 day band 1.7892701791072203 7.3006134598128725 day SE 1.1023845089932383 cluster SE 0.9340343776316442 components [1.1093914059340602, 0.9728360295218078, 1.2098072168581349]

S-N6 20261008 point 1.8370274932744755 day band -0.369064707891277 4.043119694440227 day SE 0.8629408250523887 cluster SE 1.2307138909826267 components [1.4433807475066023, 0.8073718054002056, 0.7360958714492111]

S-N6 average point 3.794163234083923 day band 1.9810360178067976 5.607290450361049 day SE 0.7144491093357439 cluster SE 0.7597611645509127 components [0.6241721503303536, 0.461722196304326, 0.5086573194749205]

All above numbers are pooled contributions/means or intervals, not individual rows. No roster or input histories. Other derived tables below supply more digits of W and holdout d positive/negative splits and off-action amounts. No evidence that seed-specific residuals, gates, hyperparameters, individual signs or covariance matrices are shared unless explicitly stated. The two W models are not independent samples of architectures. We do not supply a full cross-architecture paired contrast.

DENSE upcoming W panel if the protocol succeeds: common scenarios n=5858, primary 8 contrasts for each passed member and joint if at least two; individual B,W3,B-W3,W4,B+W4,W2,W1,B+W1 with possible missing intervals; supplemental P, Nminus, L, positive and negative arm components and possibly D_A, T_off, acted counts (not A*d interval). No new columns. Verify conditional forecasts only prospectively.


## Most recent internal derivations. To be challenged, not instructions.

## 一　固定输出的均值差、逐窗选择价值，分别能知道多少

设 $J$ 是三秒首选 ADE。S 为冻结的单对象替换策略，N 为 N6，C 是各格的共同校准。令 $X=J(C)-J(S),\ Y=J(C)-J(N),\ d=X-Y$。每个窗保留两臂各自的出手和回退。$P=E d_+$，$N_-=E(-d)_+$，$W=P-N_-$ 对应原 W2，$L=P+N_-$，$Q_D=P/L$，$b=W/L$。下文 $L$ 专指两臂的直接分歧，$L=0$ 时份额无定义。先在种子和窗口层取正负部，再按原权重合并。表中单位 mm，改善为正。

| 已有正式比较 | $P$ | $N_-$ | $L$ | $Q_D$ | $W$ | 登记区间 |
|---|---:|---:|---:|---:|---:|---|
| AutoBot WOMD | 27.819 | 26.611 | 54.430 | 51.11% | +1.209 | 95% [−0.573, 3.070]，另带 [−0.986, 3.466] |
| Wayformer WOMD | 6.340 | 4.895 | 11.236 | 56.43% | +1.445 | 95% [0.829, 2.086] |
| AutoBot nuPlan 留出 | 20.112 | 16.318 | 36.429 | 55.21% | +3.794 | 名义 98.75% 日带 [1.981, 5.607]、聚类带 [1.755, 5.833] |

区间只属于 W。数字按显示位数舍入，原判读按未舍入值。前两格上端均低于各自的 1% ADE 参照。AutoBot WOMD 方向未定，两项原判为丁。Wayformer WOMD 的配对区间在零以上。留出两带高于零且都包含 Δ。没有做架构间差异检验。留出按车日、录制、窗的原层级权重，不能用下文的场景独立公式替代。

### 我对上一轮的纠正

我把两格样本上“事后改选余量和固定差的排序相反”放得过重。它能提醒读者，单独看 $N_-$ 会漏掉另一方向。两边同时给出，固定使用 S 比固定使用 N 多多少已经算定。原始差还满足 $L\le E\rho(S-N)$，只能为输出距离提供下界。两模型在尺度和净比例上都不同，原始点值不足以判断信息优势或策略失效。

这里的分界取决于**待识别的量和手里的统计量**。已定策略即使从上百个候选中选过，最终两路输出一旦固定，直接配对的 $P,N_-$ 仍识别 W。反过来，只给两条预测，若要知道事先能否逐窗挑出较好的一条，就已经有非识别。镜像残差的两个菜单上界又是另一种摘要，沿用上一轮反例，不同于正负分解。

### 能给正文的命题

令 $I$ 是选择器可以使用的事前量，$m(I)=E[d\mid I]$。允许从现成两路输出择一，保留两臂原出手门、动作和支持。若无额外切换成本，并允许所有可测的二选一规则，最优规则在 $m>0$ 时取 S。它比更好的固定臂额外取得 

$$
G(I)=E[m(I)_+]-(E d)_+
     =\frac{E|m(I)|-|W|}{2},\qquad
0\le G(I)\le\min(P,N_-).
$$

这里的固定策略指全体选用同一臂，臂内可以逐窗采取不同动作。第一式对条件均值逐点最大化，第二式用 $z_+=(|z|+z)/2$。上下界来自条件期望缩小绝对值。若选择器看到更多信息，$E|m|$ 不减。**严格增加的充要条件，是在正概率的一部分旧信息下，细分后的条件均值以正概率分居零的两侧。** 只改变并列如何处理没有收益。 例如初始分组每组都偏向 S，加细分组后必须有一部分严格偏向 N，才能超过始终用 S。这个命题允许零和并列，也适用于可以随机化的选择器。

**同一个反例覆盖整个闭区间。** 取一维不随帧变化的两输出 $S=+L/2,N=-L/2$，C 为零。一个可见二值特征 R 和另一个不可见二值量各自独立，以概率 $P/L$ 取正。事前再看到一个独立均匀数 U。若 $U<t$，真值取 R 所指端点，否则由不可见二值量指向。改变 $t$ 不改事前特征的分布、不改两预测、不改真值边际，也不改 $d=\pm L$ 的完整边际分布。可择优的额外收益恰为 $t\min(P,N_-)$。当 $t=0$ 时即使两臂差很大，也不能靠这些特征改善固定策略。取 $t=1$ 时全额可得。这里匹配的是两臂正负金额，未拟合真实轨迹，关键变化是事前特征和胜负的关联。

### 让 $Q_D$ 回到它最有用的位置

在 $\lvert d\rvert$ 加权的样本上，用 $\mathcal A(\pi)$ 表示选中较好臂的份额。并列权重为零。直接展开有

$$
V(\pi)-V(N)=L\,\mathcal A(\pi)-N_-,\qquad
V(\pi)-V(S)=L[\mathcal A(\pi)-Q_D].
$$

因此 $Q_D$ 是始终用 S 的分数。它不是逐窗胜率。它直接告诉我们多选对多少**分歧金额**才值得切换。公式用真值给决策打分，不能拿 $|d|$ 当作部署时可用的输入。

| WOMD | 始终选 S | 假想组合达到原 Δ 点值所需的加权份额 | 还差 | 须取到尚余事后空间的比例 |
|---|---:|---:|---:|---:|
| AutoBot | 51.11% | 55.85% | 4.74 个百分点 | 9.70% |
| Wayformer | 56.43% | 67.62% | 11.19 个百分点 | 25.67% |

用 $(N_-+\Delta)/L$ 和 $(\Delta-W)/N_-$ 即可算。这里对一个假想目标作量级换算，未给新规则套用登记检验。**AutoBot 的 26.611 mm 说明机会的最大金额很大，达到给定点目标所需的份额相对小。能否找到足够可预测的部分仍要另证。** 这比把两行的反序当作一般证据有用。 第 132–136 行。


### 进一步推导　要把哪些窗区分到什么程度

从上面的选择命题，我再推出一对能分别取到等号的界。它提供一个可以被数据否定的必要条件，不作为新的主指标，也不主张一般数学结论的首创性。

设 S 的固定均值较好，$P\ge N_->0$。只看事前特征 $I$，分别按 S 占优金额和 N 占优金额给窗口加权。下式只用双臂差给特征加权。两种特征分布在集合 $B$ 上的质量是

$$
\mu_+(B)=\frac{E[1_{\{I\in B\}}d_+]}{P},\qquad
\mu_-(B)=\frac{E[1_{\{I\in B\}}(-d)_+]}{N_-}.
$$

记 $t=\sup_B|\mu_-(B)-\mu_+(B)|$，即两分布的总变差。这里比较的是用不同胜负金额加权后的事前特征分布，和第四节残差的镜像总变差是两个对象。以全取 S 为起点，在 $B$ 上换成 N，增益为 $N_-\mu_-(B)-P\mu_+(B)$，所以

$$
\boxed{\max(0,Pt-W)\ \le\ G(I)\ \le\ N_-t.}
$$

这里先用 $P\ge N_-$ 排序，反向时可交换两臂。上界把增益写成 $N_-(\mu_--\mu_+)-W\mu_+$。下界在 $\mu_--\mu_+$ 最大的集合上用 $P(\mu_--\mu_+)-W\mu_-\ge Pt-W$，也始终可不换。两概率分布的总质量相同，正向最大差等于最大绝对差。在两点特征上，若 $\mu_+=(1,0),\mu_-=(1-t,t)$ 就取到上界，交换两分布就取到下界。二者都可用前述等幅正负差输出实现，令 $I$ 在两种胜负下分别按对应分布生成即可。

**读这个界的方法。** 若条件最优选择要相对 N 达到 $\Delta>W$，必须有 $t\ge(\Delta-W)/N_-$。若 $t\ge\Delta/P$，则在无切换成本、允许任意可测选择器的数学问题里，最优值必然够大。只知道 $t$ 落在两者之间仍不能决定。用样本金额代入作量级说明：

| WOMD | 低于此分离度一定不够 | 达到此分离度则理想最优值足够 |
|---|---:|---:|
| AutoBot | 9.70% | 13.62% |
| Wayformer | 25.67% | 42.61% |

例取 AutoBot 的金额并假设 $t=10\%$。即使分离度给得很准，最优选择相对 N 仍可分别只有 2.782 或达到 3.870 mm，恰跨过 3.789 mm。**少数可以单独认出的 N 胜窗，与少数可以单独认出的 S 胜窗，对已经默认使用 S 的人价值不同。** 这解释了为什么仅增加一项无方向的区分能力指标仍不够。

两行里的 $t$ 都没有实测。若把场景编号或高维连续特征的每个样本当成单独类别，经验总变差会轻易达到 1。若以后验证，应使用预定低维分组或外折评价明确的选臂规则，在样本外直接报告 $E[g\,d]$。一个训练出来的分类器表现差也不能给全部特征的总变差作上界。故不为估这个量另开数据。

### 镜像菜单上界为什么比直接正负部少了一条等式

外部原答第 9.2–9.4 节有一条值得保留的加强。我按原公式复算了两组数字、端点和中间情形，结论成立。

设 $e$ 为预测减真值，移动 $a$ 的改善 $D_e=\rho(e)-\rho(e+a)$，$\rho$ 为逐帧欧氏范数的均值。即使只有一个动作外加弃权，也有 
$$
D_{-e}=-D_e-2K_e,\qquad K_e=\frac{\rho(e+a)+\rho(e-a)}{2}-\rho(e)\ge0.
$$
所以 $E(D_{-e})_+\le E(-D_e)_+$。左边动了评分未来，右边在原未来下把两臂对调。只给实际与镜像的事后均值 $h_+,h_-$，再给平均位移 $M$，单一非零动作的固定执行净值只能保证在 $[2h_+-M,h_+-h_-]$ 内。给定 $M\ge h_++h_-$，该区间可达，见原答第 9.2 节及独算。多个动作分别重新选优时不能照搬此区间。

**更强的非识别构造。** 给定任意 $h_+\ge h_-\ge0$，设 $r=6h_+-2h_-$、$c=8h_+-4h_-$。三帧残差每帧大小 $r$，符号组合 $+++,+--,-+-,--+$ 等概率，按整块重复十次。菜单为不动或每帧移动 $-c$。因 $r\le c\le4r/3$，正号帧比例为 $f$ 时移动的净值是 $2rf-c$。

- 在原残差上，事后可获 $(2r-c)/4=h_+$。在镜像残差上，事后可获 $3(4r/3-c)/4=h_-$。
- 无信号时，每帧边际都正负对称，任意事前固定逐帧动作均不可能有正的期望改善。三帧联合分布却不要求中心对称。**镜像事后差可以来自跨帧关联，而逐帧相加的 ADE 仍没有可供固定动作利用的改善。**
- 事前给一个可见均匀数 U 和一个均匀模板。若 $U<t$，真实模板与可见模板一致，否则另取独立模板。选择器知道哪部分可以信任。两个事后上界和候选损失边际全保持，最优菜单期望改善连续地取 $t h_+$。若拿掉可见的揭示标志，一般不能沿用这条线性结论。

| 用作示例的 AutoBot 同批菜单上界，mm | 实际 | 镜像 | 构造 $r$ | 构造 $c$ |
|---|---:|---:|---:|---:|
| nuPlan 开发 | 63.899 | 45.371 | 292.652 | 329.708 |
| WOMD | 75.106 | 51.398 | 347.837 | 395.251 |

这里只匹配两项均值，未匹配真实轨迹、位移预算或信息结构。原始比较从原生预测出发，不能同前表相对 C 的贡献混作一个效应。与上一轮相比，这个证明去掉了 $h_-\ge h_+/3$ 的限制，正文保留这一版就够了。镜像上界仍有几何意义，任意两动作都满足 $D_e(a)+D_{-e}(b)\le\rho(a-b)$，分别选优再平均得到 $h_++h_-$ 不超过平均菜单直径。证明只需对 $2e=(e+a)+(e-b)+(b-a)$ 用三角不等式。

## 二　已有分组能把可择优的空间收窄到哪里

不重访真值。定义 $A$ 为 S 实际出手，$G$ 为 A 内相对 C 的输出位移严格超过该颗出手窗的第 80 百分位，$R=A\setminus G$，$O=A^c$。分点沿原代码，贡献保留全体分母。另用留出已有的 $G''$，把排序距离换为 S 与 N 的输出距离。N 保留原门。以下用已有分组交叉解读，全部是次要、事后描述。

### 一条可算的上界

记 $w_h=E[1_h d]$。只允许根据组名 $h$ 选臂，甚至允许看完整批收益再替每组指定赢家，这批样本上相对 N 也至多取得 $\sum_h(w_h)_+$。任意随机分配也不能超过它，因为对每组分配概率收益是线性的。相对全取 S 的上限是 $\sum_h(-w_h)_+$。**这是给定分组下样本内的最优值。** 换一批测试场景、重拟合门或看更多特征，该界不能照搬。

| AutoBot 的 W2 对全体贡献，mm | 大位移 | 其余出手 | 弃权 | 按组事后选臂相对 N 的最大值 | 比固定 S 多得 |
|---|---:|---:|---:|---:|---:|
| WOMD，按 S 与 C | +1.750 | −0.609 | +0.068 | 1.818 | 0.609 |
| nuPlan 留出，按 S 与 C | +1.387 | +2.078 | +0.329 | 3.794 | 0 |
| nuPlan 留出，按 S 与 N | +2.041 | +1.424 | +0.329 | 3.794 | 0 |

- **WOMD。** 最大值用大组和弃权组取 S，其余出手组取 N 得到。S 在弃权组本来就回退到 C。即使在样本内如此指定，额外取得的也只占 26.611 mm 的 2.29%。若连种子身份也给选择器，允许逐颗逐组分别按样本符号选，最高仅 1.840 mm，仍低于 3.789 mm。两种策略在别的分组上会有怎样的结果，未识别。 第 22–27、99–104、125–136 行。
- **留出。** 两种分法的三个组内，三颗的净贡献分别都为正。因此把任一整组切到 N 都会丢掉点收益。组内部仍可存在大量有利于 N 的窗口。没有证据可把上界的零解释为不存在更好的部署规则。
- **一个容易混淆的细节。** WOMD 里若只在 G 取 S，所有其余场景包括 S 弃权处都取 N，相对 S 增加 0.541 mm。若只改 R，增加 0.609 mm。两者差异来自 O。此前“原 N 只留在 G，别处回退 C”又是另一条规则。

### 把最有利的弃权补救也让给选择器

这是我在外部审阅第 3.4 节上继续推的一步。$O$ 内 S 弃权、N 保留本身的出手门。令 $w_O=W-D_A$，从旧表可得 $T_{\rm off}=E[1_O|d|]$。若在 O 内逐窗知道未来，改用 N 相对全取 S 也至多多得

$$
N_O=(T_{\rm off}-w_O)/2.
$$

AutoBot WOMD 的 $N_O$ 为 **0.404814 mm**，即 N 反向占优的全部 26.611 mm 中，**98.48% 在 S 已出手的窗里**。这说明只补弃权处不足，不能据此判定这部分有多少真能被事先辨认。留出的对应额外空间为 1.287 mm，主要来自 07，不能沿用 WOMD 的比例。

再把规则放宽，G、R 各自可看完本颗全组结果挑赢家，O 内可逐窗事后择优。则相对 N 的最高样本均值为

$$
W_{\mathrm{cap}}=\frac13\sum_j
\left[(w_{Gj})_+ +(w_{Rj})_+ +\frac{T_{{\rm off},j}+w_{Oj}}2\right]
=1.208618+0.609310+0.404814\simeq2.222741\ {\rm mm}.
$$

三颗分别是 2.230、1.448、2.991 mm。因为 G 的净值逐颗为正、R 逐颗为负，知道种子在这两组没有另加好处。离原 Δ 还差 **1.566540 mm**。在仍只使用这两条已算好的输出、保持原支持的设定下，若想达到该点目标，**必须在至少一个出手组内部进一步区分胜负**。这个差额只约束此种组合策略，不约束新动作、变步长或重训。它也没有把 Δ 变成新假设的显著性线。

### 比较两种挑窗准则，须把配额和退回谁写清楚

以留出为例。在 S 出手的范围里，只准选约两成窗用 S，其余用 N。若分别按 S 相对 C 的位移、S 相对 N 的距离选窗，原始窗数每颗相同，按原层级权重计的份额 $\pi$ 略有差别。对每颗把较重一组以概率 $\min(\pi',\pi'')/\pi$ 保留，求随机稀释的期望。它配平了选用 S 的**期望加权份额**，不要求两个集合相同，也没节省取得两个输出的成本。

| 留出，相对全取 N 的贡献，mm | 06 | 07 | 08 | 三颗等权 |
|---|---:|---:|---:|---:|
| 按 S 与 C 的位移 | 2.415 | 1.390 | 0.356 | 1.387 |
| 按 S 与 N 的距离 | 4.022 | 1.598 | 0.487 | 2.035 |
| 后者减前者，未舍入计算 | +1.607 | +0.207 | +0.131 | **+0.649** |

原始差为 +0.654 mm，其中 06 占 82.5%。配平后只看 07、08 为 +0.169 mm。没有该差的配对带。本表只说明在给定稀疏份额下，两臂直接距离比相对校准的位移排到了更多净收益。把份额限制拿掉后，留出两组的其余出手窗仍分别贡献 +2.078 和 +1.424 mm。**能优先排出收益更高的一组，不代表应把其余整组切走。** 这是本轮最值得保留的实证区别。 第 105–127 行。

**必须保留的限制。** G 和 $G''$ 要先知道 S 选了什么，分点也用到了整批出手窗。它们无法替代低成本的决策前门。这也没有固定两臂在同一子集上强制执行动作，仍未分离换对象、择时和步长。真实部署还需独立确定分点和选臂方式。不能从两个边际分组的读数还原它们的交叉格。

登记的比例参照按位移份额 $\sigma$ 而非窗份额 $\pi$ 比较。留出 $V''=+0.374$，名义 98.75% 日带 [−0.489, 1.237]，聚类带 [−0.536, 1.284]，方向未定，覆盖率对该对比未验证。WOMD 虽然比例参照的点值为 +1.028，S 出手贡献 $D_A=+1.141$ 的 95% 带 [−0.607, 2.952] 仍跨零，按登记只保留“出手场景的超出修正净贡献尚未确立为正”。这里的配额比较不能继承这两项的带或改变判读。


### 留出还能排除一种解释

原答第 10.4 节提出一个比随机删掉部分出手更有用的反事实。对整条 S 输出作 $S_t=C+t(S-C)$，令 $0\le t\le1$。由 ADE 关于输出的凸性，逐窗有
$$
J(C)-J(S_t)\ge t[J(C)-J(S)],\qquad
M(S_t)=tM_S.
$$
随机在 S 和 C 之间二选一只得到等号的期望。缩短每一条轨迹保留了所有窗口，可能因减少过冲而更好。

我对三颗同时解不等式。要求每颗都有 $tV_X>V_Y$ 且 $tM_S<L_Y\le M_N$，其中 $L_Y=E|Y|$。较保守的充分范围是 **$0.630587<t<0.695307$**。取原答的 $t=0.65$，结果如下。全部为对原批样本的代数保证，不是新评估或新置信带。

| AutoBot nuPlan 留出，mm | 06 | 07 | 08 | 合并 |
|---|---:|---:|---:|---:|
| 收缩输出相对 N6 的优势下界 | 2.695 | 1.951 | 0.097 | 1.581 |
| 相对 N6 少移动的下界 | 2.070 | 22.443 | 2.477 | 8.997 |

合并的平均位移为 29.833 mm，N6 至少 38.830 mm。相对 C 的平均改善下界约为 4.1105 mm，N6 为 2.5297 mm。**在这批输出上，要保持相对 N6 的正差，S 无需移动得比 N6 更多。** 这是输出层的充分条件，不能声称原始 S 一定移动得更少。仍然要先算出 S，收缩轨迹也不一定在纯输入替换菜单中，不能当成节省前向的部署方法。08 的保证仅约 0.097 mm，尤其不能转成跨样本结论。

原答第 10.5–10.6 节另有两个可复算结果，我建议只放附表。

- 让 S 仅保留 G，其余回 C，留出比原 N6 高 2.234 mm，WOMD 低 3.857 mm。这个策略与第二节的“其余用 N”相差很大。即使同一批排序也必须说清回退策略。
- 令 $l_G=E[1_G|X|]$，$L_X=E|X|$，用 $|X|\le\rho(S-C)$ 可得 $\max(|V_{X,G}|,L_X-M_{S,R})\le l_G\le\min(M_{S,G},L_X-|V_{X,R}|)$。再把 $Q_{X,G}=(1+V_{X,G}/l_G)/2$ 和 R 的对应式代入。留出合并时，G 内 S 相对 C 的改善金额份额下界约 59.327%，R 上界约 57.381%，差值下界约 1.946 个百分点。06、07 的单颗界也能分开，08 不能，WOMD 合并亦不能。留出 G 内的 S 负贡献幅度对全体仍至少 5.492 mm。这些是矩不等式界，不能据此声称 G 内相对 N 的改善份额也一定更高。

## 三　抵消与精度，最强能说到哪一步

### 单一观测单位上，命题成立，可以写得更精确

对一个具有有限二阶矩的有符号变量 $d$，

$$
\operatorname{Var}(d)=L^2-W^2+\operatorname{Var}(|d|)
=4P N_-+\operatorname{Var}(|d|).
$$

所以在同分布、独立、等权、样本量为 $n$ 的前提下，均值标准误不低于 $2\sqrt{P N_-/n}$。取等需要绝对分歧恒定。有正概率的零分歧场景时，非平凡情形下不能取等。若不同场景同分布且协方差总和非负，该下界对样本均值仍然成立。用总体矩时，$|W|/\mathrm{SE}\le |b|\sqrt n/\sqrt{1-b^2}$，要求 $0<L$ 且 $|b|<1$。负点值时要界绝对值，不能把带符号的负数称为上限。样本矩代入可精确描述经验分布的重抽方差，不能直接给未知总体标准误作置信下界。

**一个直观读法。** 同一独立抽样设计、固定 $L,W,n$ 时，绝对分歧的方差越大，均值越难估。$b$ 只给出了其中一项。零效应区间和检验统计量的分布还取决于估计设计。

### 正式两格的统计单位是场景

令 $d_{ij}$ 为场景 $i$、种子 $j$ 的配对差。设 $k$ 颗过门，$g_i=k^{-1}\sum_j d_{ij}$，$u_i=k^{-1}\sum_j |d_{ij}|$。记 $L_g=E_i|g_i|$。表中 $L=E_i u_i$，通常 $L_g<L$。WOMD 冻结补充 04 第 400 行要求共用场景重抽索引，AutoBot 的 readings.py 先跨颗求每场景差，Wayformer 的 joint.py 第 50 行也是如此。DenseTNT 所核候选的 ws 函数采用同样顺序。不能把三颗各自的 5,858 条当不同场景。

对这组固定评分向量，给定样本、从经验场景分布有放回重抽 $n$ 次的理想标准差满足

$$
n\,\mathrm{SE}_*^2=E_i g_i^2-W^2
=L_g^2-W^2+\operatorname{Var}_i(|g_i|).
$$

等式指重抽分布本身。有限 20,000 行抽样有蒙特卡罗差异。通常样本方差的无偏估计另有 $n/(n-1)$ 校正。这里没有增加模型重训、重新调参、重新过门的不确定度。嵌套拟合与同场景复用也不让所有行变成独立的新训练样本。

**同一个缺失量还关系到论文问题。** 假设知道未来，允许各颗各自选臂，比要求同一场景所有种子统一选 S 或统一选 N，额外可取得 $(L-L_g)/2$。因为两种选择相对 N 的价值分别为 $(L+W)/2$ 与 $(L_g+W)/2$。这项差精确衡量了先合并种子损益会抵消的事后择优空间。它与另一颗模型实际能否迁移赢家不同。现表缺 $L_g$，不能替它填数。

### 怎样加强你的界

对每颗令 $r$ 为可替换场景比例，$a$ 为 S 实际出手的全体比例，$t=E[1_{A^c}|d|]$。不可替换场景上两臂回到同一校准。分别在出手、可替换但未出手两组用平方均值不等式，有

$$
E d^2\ \ge\ \frac{(L-t)^2}{a}+\frac{t^2}{r-a}\ \ge\ \frac{L^2}{r}.
$$

空组按其贡献为零处理。AutoBot 可替换数据第 11 项和三颗间配对支持为 4,972，$t$ 取旧表补算。Wayformer 的 2,611 个空菜单在描述程序中单列，取 $r=3247/5858$。若只知道各颗空菜单数而不知是否逐场景相同，单颗界仍成立，涉及共同零行的合并界仅作同位置的条件情景。

Wayformer 没有交 $t$。S 弃权时 $X=0$，若 $d>0$ 全部归到避损正向分量，若 $d<0$ 全部归到改善反向分量。因此 $t$ 不超过补表的 q_mm 加 cost_improve_mm。在这个区间上最小化上式，取 $t_*=\min\{(r-a)L/r,\mathrm{q\_mm}+\mathrm{cost\_improve\_mm}\}$。这是为下界选的最宽容数值，不能叫实测。

| 单颗均值重抽标准差的下界，mm | 仅用正负部 | 再用空菜单 | 再用出手与弃权 | 绝对信噪比上限  |
|---|---:|---:|---:|---:|
| AutoBot 06 | 0.607 | 0.659 | 0.710 | 2.77 |
| AutoBot 07 | 0.653 | 0.708 | 0.810 | 0.086 |
| AutoBot 08 | 0.873 | 0.948 | 1.097 | 1.57 |
| Wayformer 06 | 0.107 | 0.144 | 0.164 | 5.00 |
| Wayformer 07 | 0.128 | 0.172 | 0.197 | 5.96 |
| Wayformer 08 | 0.202 | 0.273 | 0.383 | 6.10 |

上表为单颗描述，未重新做显著性判读。若另加**各颗场景差的协方差之和非负**，把逐颗方差下界相加、除以颗数平方再开根号，AutoBot 的 0.416 升到 0.512 mm，Wayformer 的 0.087 升到 0.154 mm。对应合并均值绝对信噪比至多约 2.36 和 9.40。AutoBot 的上限仍允许超过常用正态参照 1.96。即使上限小于这个参照也不能替百分位区间判符号。颗间同一批场景并不自动保证协方差非负，单颗已知均值和正负金额不同，也不能当作三颗完全相同。 第 10–39 行。

**能把“抵消影响精度”写成一个可反驳的问题。** 若三对种子的场景差相关系数都大于 0.2361，把表中三个标准差下界代入 $\mathrm{Var}(\bar d)=(\sum \sigma_j^2+2\sum_{j<k}\rho_{jk}\sigma_j\sigma_k)/9$，AutoBot 的经验 $|W|/\mathrm{SE}_*$ 就会低于 1.96。这是充分条件，未实测相关性。也可从另一侧问，假定 886 个共同零场景，若要达到 1.96，必须 $L_g\le |W|\sqrt{r(1+n/1.96^2)}=43.495$ mm。原来的 $L=54.430$ 不等于 $L_g$。两个阈值均服务于解释方差，不能替代原带的判读。

### 保留所有列记录，只改跨颗配对，足以改变是否跨零

下图前两行完全是合成数据。构造时取 AutoBot 每颗的 $X,Y$ 均值、两臂负部、正反分量、结构零数、S 出手数、大位移组数与两项贡献、$D_A,T_{\rm off}$。另外检查 S 的位移总预算和分点必要条件。把每颗按自身的正、负分歧金额拆为若干组，按 $X,Y,0$ 的次序分段，在段内解线性约束。随后每颗的整列合成记录只作置换，结构零对齐。弱相关例从合成排列中按相关条件挑选，强相关例将分歧同序对齐。所有配对相关系数均为正。

Numerical values below are synthetic.

| 同一组合成记录 | 颗间相关范围 | 理想重抽标准差 | 合成 20,000 次百分位区间 |
|---|---:|---:|---:|
| 弱正相关 | 0.0038 至 0.0055 | 0.515 mm | [0.192, 2.219] mm |
| 强正相关 | 0.924 至 0.974 | 0.858 mm | [−0.465, 2.885] mm |

两例同为 $W=1.209$、$Q_D=51.11\%$，保留了每颗的整个合成边际分布。**推翻的是由这些边际量推出“区间必然跨零”的推理。** 两例没有拟合真实区间、真实逐窗数据、各折策略、所有条件分层或真实相关性。真实数据只有原登记带。无须假定任何一个合成世界就是实测世界。 第 64–80 行。

不限制协方差符号时，我还构造了第二对合成表。将非空场景的 $g_i$ 设成同一常数，空场景为零，达到共同支持给出的 $\lvert W\rvert\sqrt{(1/r-1)/n}$。AutoBot 在 0.0067 和 1.6314 mm 两种标准差之间只改跨颗配对。Wayformer 的相应合成值为 0.0169 和 0.5300 mm。高端是可行例子，不声称最大。这一组没有匹配单颗已报区间。它说明用“独立至完全相同”括出无条件合并精度范围并不成立。 第 40–63 行。

**外部附录的限制。** 原答 A.1–A.4 另给了一对常和与尖峰反例。原答明确是部分矩匹配，但不能将其当成符合 AutoBot 全部支持约束的例子。其四种出手组合数相加为 5,858，每行至少一颗出手。登记中不可替换时两臂都回到基准，三颗同一动作菜单的共同可替换支持仅 4,972 窗。若其余 886 场景为结构零，每场景的三颗平均差就不可能恒为同一个正数。另一个限制是 A.3 自行分配各颗共同亏损，而它其实能由 $h_N-\mathrm{q\_mm}$ 取回，06、07、08 分别为 6.790、6.997、9.099 mm。上图的本机反例保留这些约束，足以支持较窄的结论。

### 原有区间究竟给了什么

用 95% 带宽除以 3.92，AutoBot 和 Wayformer 为 0.930、0.321 mm。仅为正态等效尺度。它们除以未分层的独立颗参照，得到 2.235 和 3.673。改用刚才更强的参照就变为 1.814 和 2.085。没有证据能把前两个数外推为 MTR 的样本精度系数。

不假定正态也能从已经给出的分位数得到极弱的约束。对 20,000 个有限重抽均值，从每端至少各取 500 个值配对，每对间距至少等于 95% 带宽 $w$，关于任何共同均值的平方和不小于 $w^2/2$。AutoBot 再把最外各 167 个替换为原 AF 带宽。得到该批**有限模拟均值**的标准差至少约 0.440 和 0.141 mm。它既不能反解精确方差，也不等于总体标准误。 第 152–153 行。


## 四　几何预检值得保留，但要把要测的差值问准

**第一项纠正。** 对称关于原生预测或共同校准，要先选明中心。若在所用信息条件下误差中心对称，任何以该中心为起点的事前动作期望改善非正。它不是“条件均值为零”的同义词。对平均位移 $M>0$，从中心移动一臂的正**总体**效率 $V/M$ 下界的是按位移加权的条件镜像总变差。理由是两镜像分布的共同部分上，凸性使正反动作平均增益非正，剩余部分单次收益至多为位移。它不量出新信息的比特数，也不能用于任意两条输出相减后沿用原中心。上轮已核的留出合并效率比下界 2.115 不变，不能用该下界归因。

**角度的换算。** 在 S 出手窗内，$d_f$ 为帧步长，$\theta$ 是相对朝向负预测残差方向的夹角。$M$ 取全体分母上的步长平均。设 $s$ 为 S 的位移，$\ell$ 为其轴向投影，$f$ 为逐帧同长径向位移。$C_f,B,U$ 分别为 S 到径向、S 到投影、投影到径向的平均距离。在退化帧沿上轮约定保留原动作并对差距记零。非退化帧的距离依次为 $2d_f\sin(\theta/2),d_f\sin\theta,d_f(1-\cos\theta)$。

以步长为权，令 $x=C_f/M$，退化帧可按上述约定设有效角零。由正弦的凹性和弦线下界，

$$
2\arcsin(x/2)\ \le\ E_{d_f}\theta\ \le\ \pi x/2,\qquad
C_f^2/(2M)\ \le\ U\ \le\ C_f.
$$

后一个下界是二阶矩不小于一阶矩平方。取假设值 $M=45.9$、$C_f=1.25$ mm，所有角一样给出 1.56° 和 $U=0.017$ mm，约 1.36% 的位移质量完全反向、其余同向给出 2.45° 和 $U=1.25$ mm。两者的 $C_f$ 完全一样。若只知 $C_f\le1.25$，平均角可以更小。$U/C_f$ 是以逐帧弦长为权的半角正弦平均，只有主导弦长的角也在 10°–20° 左右时，约 9%–17% 才有依据。开发集真实 $M,B,C_f,U$ 本轮均未测。 第 154–160 行。

**实验取舍。** 开发集原 $W=2.501494$ mm，若只问同长径向能否保留一半点值，$C_f\le1.25$ 确实足够，反向不成立。若目的是问横向分量整体有无净价值，直接评价投影更清楚。令 $s^R=2\ell-s$，$T=(V_s-V_{s^R})/2$，$K=V_\ell-(V_s+V_{s^R})/2\ge0$。则 

$$
T-K=V_s-V_\ell,\qquad
|(V_s-V_f)-(T-K)|\le U,\qquad
|T|+K\le B.
$$

- 只要 $V_s-V_f>U$，即可判横向净值为正。若 $|V_s-V_f|\le U$，不保证能判定。$U$ 小也不能把 $T$ 与 $K$ 分开。即便不用真值，若 $B$ 很小，横向净值也不可能很大。
- 若以后确需获准做开发集同一次评分，问“横向整体是否有用”就优先取 $V_\ell$。问“同样长度的预测方向能否替代”才需要 $V_f$。区分方向符号与曲率成本才需要额外的反射值。能同遍得出就不要为一个符号判断反复开件。所有这些对照都继承了 S 的出手和部分步长信息，不能直接当成无需菜单的廉价算法。
- 主张提示窗有额外价值，还须和同资格、同速度层、同原权重配额的廉价排序比较。现阶段先用总表现有字段，保留开发集例外为备选。位移预检本身需要找回动作和预测方向，同样不能默认已获新用途许可。留出不重开。

### 若只再问一个几何问题

我同意原答第 12.4 节的方向导数建议。令 $b_\perp=s-\ell$，在轴向分量固定时定义
$$
F(t)=E[\rho(e)-\rho(e+\ell+t b_\perp)].
$$
这里以该次比较的共同基准为残差中心，保持已选动作、出手窗和原折。$F$ 凹，故 $F(1)-F(0)\le F'_+(0)$。逐帧写 $z=e+\ell$，右导数取 $-\langle z,b_\perp\rangle/\|z\|$，$z=0$ 时取 $-\|b_\perp\|$，再按原权重平均。若 $B$ 有限，逐帧差商受 $\|b_\perp\|$ 支配。

| 同一次评分可以区分的情形 | 允许的解释 |
|---|---|
| $F'_+(0)\le0$ | 任何全局非负倍率都不能比只留投影更好。逐窗自适应倍率仍未回答。 |
| $F'_+(0)>0$，$F(1)\le F(0)$ | 部分缩短能改善，原幅度没有净增。不能断言横向方向无用。 |
| $F(1)>F(0)$ | 在这批固定选择上，横向分量有净贡献。不能断言廉价输出策略一定模仿不了。 |

例如合成的单帧 $z=(-1,-0.2)$，$b_\perp=(0,1)$，右导数为 +0.196，照原量执行损失 0.261，缩到 0.2 则改善约 0.020。这个反例说明，不能用一个满幅动作的符号推断方向是否可用。此处的方向导数须用真实残差，不能算作无标签预检。

### 比完整的交叉实验更先回答的问题

若研究实际预算，建议把“先算两条再选”与“先决定是否值得花替换计算”分别报告。对一个只看廉价特征的门 $g(F_0)\in\{0,1\}$，开门才算 S，否则用 N。比始终用 N 多得 $E[g d]$，多付 $E[g c]$，$c$ 是该窗实际的额外前向成本。若成本随菜单大小变化，只配平出手数仍可能有成本差。在同折、同资格和同加权成本下，先和随机、速度及已有廉价残差规则比较，按原外折评价。没有单窗成本就用声明清楚的动作数量代理，不混称墙钟或显卡时长。

我不建议为此扩充主读。开发集已有小菜单保留约 89.4% 的相对校准收益，但仅保留约 67.8% 的相对 N6 增量。两种分母恰好说明需要先明确比较对象。若要讨论择时与动作，优先用原出手标志分开两臂同时出手、仅 S、仅 N 三组。若要声称菜单与打分具有互补性，现有本窗、本窗预测配供体菜单、供体预测配本窗菜单这三项仍缺一个同设计的双移植格。暂不为这句话添加实验。

## 五　怎样记录后续预测，又不影响 DenseTNT

按用户本轮贴文保留原概率和顺序。以下给出在不知道本轮目标值的前提下可执行的计算解释。没有为最新外部台账做独立时间认证，也不更改预先记录。

1. **合并 $Q_D$ 落在 [50%,60%]。** 概率按低、中、高依次为 0.20、0.65、0.15。$L>0$ 时中段等价于 $0\le W\le0.2L$。这同时押了净差方向及幅度比例，不能算成两个独立预测。原表 N6_positive_mm 对应 $P$，N6_abs_mm 对应 $L$，可与 $p_{\rm mm}+q_{\rm mm}$、$2P-W$ 互核。取相同成员的合并金额之比，非逐颗比例平均。原行缺失或分母为零则不判。
2. **宽度比落在 [1.5,4.5]，概率 0.70。** 用户给的 2.91 与 16.6 对应逐颗计算的参照 $s_0=\sqrt{\sum_j(L_j^2-W_j^2)/(9n)}$。沿用 $(U_{95}-L_{95})/(3.92s_0)$ 作为带宽比，保留原措辞及这个核算说明。若原意确指重抽均值的真实标准差，只有百分位端点时该预测无法直接计分，代理量单列。三颗条件未满足、缺任一列或 $s_0=0$ 时不评分，不以别的基准替换。按合并 $L,W$ 直接除以 $\sqrt{3n}$ 会给 2.94 与 17.19，和用户贴表不符。
3. **开发集 $C_f>1.25$ mm，概率 0.85。** 这是 AutoBot 开发集的几何预测，等号算触发捷径。真实预检没有获准并产出时保持待验，与 DenseTNT 结果分开。
4. **不增列、不延迟。** 仍按原 T1 首读和交付范围执行。若日后允许从同一批合格结果追加纯汇总，最有用的是 $E_i|g_i|$ 和 $E_i g_i^2$。前者量出跨颗抵消，后者给出理想重抽方差。若要另给 $Q_D$ 的区间，需对 $(g_i,u_i)$ 一起重抽再取比。只给 W 的端点不能除以固定 $L$ 充当新带。若只想报告方向，$Q_D>1/2$ 与 $W>0$ 等价，不需要第二次检验。


## 六　论文怎么写

建议保留审计型定位。正文先报原绝对效应及区间，接着用以下三问组织解释。

1. **事后菜单能告诉我们什么。** 真实和镜像残差下的事后上界可以约束菜单几何。即使二者精确给定，事前最优收益仍可取从零到全部原事后上界的任意值。正文可放三帧证明，避免把镜像比写成噪声成分。
2. **相对于已指定的同信息修正还能多得多少。** 两个 WOMD 模型的 W2 点值都在约 1 至 1.5 mm。AutoBot 的带跨零，Wayformer 的带在零以上，两者原带上端都低于各自 Δ。AutoBot 留出两带高于零且含 Δ。没有据此声称机制相同、模型有显著差别，亦不声称胜过全部同信息修正。
3. **哪些决策确实仍有空间。** 给出两个确定规则的选择命题和一个算得出的样本上界。AutoBot WOMD 要靠已算好的 S 与 N6 达到原参照，光靠原位移粗分组和 S 弃权处的任何补救都不够。至于动作方向、幅度和筛窗各起多少作用，目前只能提出能排除特定解释的对照。

**主表旁保留配对金额和 $Q_D$。** 它能告诉读者多大的双向改变才换来这点差值。方差恒等式和合成构造放统计附录，作为特别警示。位移效率与条件不对称放机制附录，限能核准中心、权重和位移的比较。三者复用同一批数据，不累计成多份独立证据。



## Earlier scientific record, de-identified. Historical opinions were provisional and can be superseded, numeric rows and exact labels are included for checking.

## Units, methods and material of record
First is a prior self-contained background packet. It refers to model A (AutoBot), W (WOMD), D (nuPlan), and the second architecture (Wayformer). Its technical data and design discussion are context. Treat all claims of evidence and interpretation even there critically. The new proposals, previously derived tables, exact rounding and registration notes AFTER it supersede the older ones. Some symbols were overloaded in earlier rounds. Throughout this round use D or d for paired signed difference when not a dataset name, M for mean displacement, L for mean absolute realized ADE change. Do not assume self-contained summaries imply access to underlying draws or covariances.

## Editorial task and limits
This is an audit paper. The overarching question is which evidence from an ex post action menu translates into *incremental* value of selecting objects under a fixed input budget over a calibrated output and a reasonable single-forward counterfactual informed by the same observed history. The literature often evaluates a menu by best-of-K ADE instead. We also care about compatibility of these tasks and legitimate uses of an oracle. This is not a proposal to market a new policy. A cheap comparator matters insofar as it tests the audit. Strategy alone is not causal intervention on road users. No raw outcome access here, no reopening the held-out dataset, no extra forwards. A future development-only replay on existing ledgers and original folds would require an exception and would be post hoc. Do not condition a third architecture's first registered table on such a replay or add columns to it at this stage.

We have five architectures, eight dataset/model combinations in scope, two models so far with decision-stage figures in W, one with an opened D holdout. Some techniques here only studied on A. The two observed models have very different gain composition despite similar W2. Registered intervals and scales are for their original contrasts only. Consider dependency across seeds, non-iid data, multiple exploration and selection, failure of pooled/stratum collapsibility, proxy vs actual ADE. Do not retroactively change adjudication or treat any post hoc prediction as replication. The following is the common evidence base with supplemental material and several competing conjectures.

## Setup

Fixed budget of input objects, forecast one target. Model A evaluated on dataset D (development and a previously opened, now closed holdout) and dataset W. Other architectures on W are a scope check. Evaluation is 3 s top-1 ADE, mean of 30 Euclidean errors in mm. All "X minus Y" numbers are improvement J(Y)−J(X), positive good. Primary descriptive readout W2 = S minus N6. C denotes a fitted speed-bin median output correction (cross-fitted in development, no assumption of population optimality), applied before both arms. Let r = calibrated output minus truth. ρ(z)=mean over frames of Euclidean norm. The action gain above C of adding δ is ρ(r)−ρ(r+δ). Absence of a feasible replacement or an abstention gives exactly zero incremental gain above C. Paired comparisons average over ALL windows with original hierarchy, then equally over three trained seeds 06,07,08. Seeds are not independent evaluation samples. On D, windows equal within recording, recordings equal within vehicle-day, days equal. D-dev 2915 windows, 2455 replaceable, 40 days, original 5 outer folds, inner choice, out-of-fold evaluation. D-holdout 4817 eligible windows in 243 days, one recording each, 4081 replaceable. Parameter fits on full development precede holdout. No new access to holdout or new model forward is planned. Any post hoc D-dev experiment would need one scoped exception and must not delay the next architecture's frozen first read. We can propose analyses from existing action banks on dev. This is not a priority to roll out a new tuned method.

In A on D-dev, S and N6 start with the same F0 features and same ridge prediction of r, called rhat, with alpha=0.1 on both arms in all 15 seed-folds. On holdout alpha and fit arrays are stored separately; numerical equality not verified. The two arms use the same historical information but S consumes many model actions. S considers 14 L legal single object replacements, L outside candidates. For the top output trajectory per action let δ_a be displacement vs unmodified top output. The S score is the best predicted ADE gain g_S = max_a [ρ(λ_S rhat)−ρ(λ_S rhat+δ_a)]. The maximizing action is used if score > threshold τ_S, one frozen tie rule. Else C. λ_S and τ_S selected jointly within training data. 14 of 15 dev fits choose λ_S>=1.5, one 0.7. One fit uses threshold −infinity. Direct correction C(F0) in contrast chooses λ=.1 in 12 and 0 in 3 (checking opportunity), CG with gate mostly .2–.5. These are different objectives. The ordinary C baseline here is C-med, not C(F0).

N6 gate is |<rhat,v_k>| in flattened 60D, larger than a fitted threshold. Zero projection or no trained layer prevents action. v_k is the first right singular vector of training residuals in speed stratum k, rescaled to ρ(v_k)=1. k indexes one of ten speed strata P10, specific to fit. m_k=median training ρ(r) in k. The action is to subtract c=κ m_k sign(<rhat,v_k>) v_k from C, with κ and threshold selected jointly. κ grid .05, .1, .2, .3, .5, .75, 1.0. One dev threshold is −infinity. M1 shares the exact N6 act mask and step magnitude but subtracts κ m_k rhat/ρ(rhat) (fallback N6 if zero). N1–N4 gate on ρ(rhat), N1 uses rhat direction and fixed step, N2 clips magnitude, N3 smooth projection and N4 native subspace projection normalized; N5 is longitudinal clipped with its own gate. Separate fit choices. D speed report P3 is v0<.5, .5≤v0<5, v0≥5 m/s anchor ego speed.

## Evidence, all supplied numbers rounded

D-holdout S vs C 6.324, N6 vs C 2.530, W2 +3.794. Nominal 98.75% day [1.981,5.607], vehicle/date [1.755,5.833]. Operational Δ=3.185. Per seed W2 5.00052/4.54494/1.83703, N6-C 1.58736/2.86586/3.13580. Compared to the uniform mean over legal actions on S-active windows only (other windows both C), S gains 7.076 over all. Compared to forced choice using a predecision difficulty score with matched counts, own timing gains S 1.989, N6 3.600. Switching N6 to a stricter registered threshold moves N6 by +.331 overall. N6−M1 +.1263, day [−.305,+.557], cluster [−.327,+.580]. M1 uses no substitution. A,W: N1–N5 vs C +9.44 to +9.69, N6 +15.406, M1 +15.926, N6−M1 −.520, paired 95% [−.780,−.258], S +16.615, W2 +1.209 [−.573,+3.070]. Other model W2 +1.445 [.829,2.086], N6 only +.111 vs a different training calibration reference. Do not extrapolate A's mechanics to all models.

The following D-holdout P3 table includes L=0, conditional means with weights recomputed WITHIN each speed bin (equal days with at least one such window, then equal matching windows each day). No joint table with J or P10, no within-day counts by band supplied. Each row is (seed, speed, n, days, rS, rN, N6-C, W2), r=day-weighted rate.
06 low 1639 240 .31028 .34980 .99650 1.58366
06 mid 1190 243 .85397 .35164 −.87268 4.87924
06 fast 1988 243 .82083 .20013 1.20070 7.25449
07 low 1639 240 .07556 .65354 −.65058 2.78748
07 mid 1190 243 .62779 .65606 6.50650 .99063
07 fast 1988 243 .62799 .58760 3.92176 6.08857
08 low 1639 240 .30405 .67868 −1.05627 −.81790
08 mid 1190 243 .85711 .66695 2.45987 1.69296
08 fast 1988 243 .81702 .56828 6.33635 2.70009

Separate J strata are seed-specific realized native ADE quintiles within replaceable windows only. Each has 816 or 817 windows. AUC is hierarchical weighted P(J_active > J_inactive)+half ties, for actual act flag, not for gain. S .920/.799/.915, N6 .510/.545/.530. Replacing J with a decision-time predicted difficulty score gives S .671/.623/.657, N6 .495/.517/.483. For 07 raw S counts by increasing J are 6,271,565,591,623, N6 609,534,564,601,663. Within-bin day-weighted W2 +.492,+16.417,+19.122,−3.000,−4.889. N6−C −.885,−28.712,−36.596,+10.715,+64.524. 06 and 08 raw S counts Q1 130 and 196. All three S and N6 incur avg losses vs C in J bins 2 and 3, gains in 4 and 5. W2 in bin 1 +.246/.492/−1.030. Raw count AUC coarsened to J bin (ties within bin), restricting to Q3–5 gives S .478/.540/.477 and N6 .583/.571/.547. N6 in Q3 conditional on acting loses 104.736/52.543/17.696 mm on avg. The physical step is constant per seed-fit-P10 when on. From a triangle inequality, if y is mean gain vs C and p act rate in a bin, |y|/p ≤ conditional mean step ≤ (2 mean J(C)−y)/p. E.g. seed 07 N6 Q1 upper 7.20, Q5 lower 77.00. No matching of P3 with J inferred.

D-dev vs C: N1–N5 +2.01 to +2.12, N6 +5.11846, M1 +5.38, N6−M1 −.27 [−.82,+.29], S +7.61996, W2 +2.50149 [.630,4.373], S_rand58 +6.81543 (subsample up to 58 replacements and redo S scoring and inner selection, 48.94 vs 566.35 mean all forwards, N6 1). A separate fixed native mixture adjustment compared gates ranking by mean substitution displacement vs native mixture displacement on eligible windows. At quotas 2/5/10/20 percent, paired differences −2.118/−2.588/+.193/+3.704 mm, last descriptive interval [1.560,5.849], no test of the change with quota. Distinguish timing, action, eligibility.

D-dev oracle single replacement gain H vs native top using true residual and allowing no-op 63.899. Matched donor residual H' 49.609: same speed tier, different day, similar actual error norm, rescale to exact native error norm of recipient, 20 donors, reoptimize and score under EACH donor pseudo-target. Sign flip retains .710, 90 degree rotation .173 (mean of seed ratios .174). At k≤5 greedy replacements H +12.883 extra vs k=1, H' +12.361 extra. S_5−S −.046 [−2.441,+2.348]. On W increases +18.645 and +16.907, actual +.351 [−1.230,+1.916]. D-holdout S_k−S for 2/3/5 −.358/−.606/−1.123 both bands include zero. D-dev S_perm (same window menu but another same-fold, same P3 window's predicted residual) −.445 [−1.214,+.324] vs C. S_donor (own predictor, another day same P3 nearest speed window's full displacement menu) +4.381 [1.814,6.949] vs C. S−S_donor +3.239 [.856,5.622]. Both redo inner fitting as separate policies. They are different constructions from H'. Prior idea was that accurate timing and menu identity are complementary. Competing views: one input is dispensable or the comparison is driven by scaling, tuning or opportunity rather than conditional complementarity.

## Supplement A. Earlier independent checks and open issues

1. In D-holdout, grouping J into quintiles with equal raw weights, the S-minus-N6 difference in coarse AUC is .3758, .2612, .3715. Contributions from pairs involving Q1 are .3528, .2076, .2642. Those from pairs both in Q3..5 are negative. Q1 W2 conditional contrast is small, so it is tempting to say the AUC and W2 come from different windows. Each active window participates in many pairs. The two statistics do not have the same support. No within-day proportions needed for combining P3 bin means are released. In fact every common nonnegative mix of the three conditional speed means must miss at least one seed's total by .278265 mm. High speed gives the largest within-stratum W2 in each seed. On D-dev P10 bins independently formed by all replaceable speeds for description (not each fit), replacing contributions outside last four bins by zero gives W2 +1.53754 of +2.50149. Distinguish descriptive weighting from prevalence or a causal effect.

2. Fitted thresholds are not invariant across seeds. Holdout N6 chosen gate grid nominally 35%,75%,75% in training, actual on eligible replaceable windows 33%,73%,74%. No evidence an intervention that changes the original gate to some other rate corrects a "failure." D-dev S acts on 1840/1451/1360 windows, N6 on 1525/1529/1668 out of 2915. N1,N2 match step and threshold and predictor hyperparameters. In 14/15 outer fits, the gate threshold is at least the step, so N1=N2 on actives by construction. Only one fit allows a step difference up to 4.791 mm. S_dir, a direction-only limiting prediction score, minus S is −5.317 [−8.737,−1.898], yet it acts 1117/417/11 times. S with extended scale grid minus S +.021 [−1.205,1.247]. Different policies redo inner tuning. D-dev N6 vs M1 −.2660511 [−.817,.285]. D-dev S minus another window's predicted residual reranking policy +8.065 [4.974,11.156]. Also a separate experiment: add a prestored displacement bank to N6, +.155 [−1.182,1.492]. Add an option for own-window menu to override that policy, another +1.363 [−.033,2.758]. The latter compares two concrete policies. Costs and baseline matter. These do not form a balanced factorial across all designs.

3. Original comparator facts. On W, A: calibration C vs native +6.53584439, training-fold calibration vs native +6.82134159, N6 above C +15.40613417, M1 +15.92610586, S +16.61475167, S above N6 +1.20861750. The 95% paired interval crosses zero and both registered upper limits are below the practical reference 3.78928. W, model B: +2.08784906, +2.56423329, +.58759276, M1 not reported here, +2.03267364, W2 +1.44508089 [.829,2.086], reference 2.70185. On D-holdout A: native to C +14.26386259, step to N6 +2.52967241, step to S +3.79416323. On W model A, aggregate difference in positive parts of S and N6 gains above C is +.198, difference in avoided negative parts +1.011. On B those are +2.924 and −1.479. The means of absolute paired S−N6 realized changes are about 54.430 and 11.235 respectively. The ex post comparator S vs best per window of C and N6 is −18.182 and −2.146. Negative does not imply only loss avoidance. No mechanism evidence may be generalized automatically. No label-free displacement D published in that W decision table. On D holdout the three multi-swap W2-like increments above N6 are 3.43653,3.18827,2.67119, all lower limits above zero, all intervals include 3.185. Their differences from S all include zero in both bands.

4. Action-menu oracle measured relative to *native* output, no-op allowed. For clarity, H+, H− are expected per-window optimized improvement with actual residual e, and with its negative, keeping menu unchanged, re-optimizing separately. In D dev single swap H+ = 63.898981, H− = 45.371021 mm. W A H+ = 75.105675, H− = 51.398496 mm. On D dev *native* six trajectories H+ = 194.369, H− = 149.110 across all windows, matched donor = 160.488. Restricting to replaceable windows and renormalizing yields H+ 191.084, H− 146.196, matched donor 158.677. Keeping original total weights with zeros for nonreplaceable windows yields H+ 165.908. Only compare supports exactly. With matched eligibility, a native-mode reranker minus swap under a speed prior is −4.715 [−10.057,.627] using median and −6.061 [−9.975,−2.146] using mean. Swap with median prior vs calibration C-med −4.758 [−9.447,−.068]. These arms precede the calibrated S(F0) policy and use another baseline. Matched donor pseudo-target norm uses the observed error size; it is not available at decision time. W A sign retention .68435 as ratio of means and .69347 as mean of ratios. At fixed label-aware optimized action across a sign change G_e(a)+G_{−e}(a)≤0. With two actions a,b the sum G_e(a)+G_{−e}(b)≤ρ(a−b). Other evidence in W A: near .98 retention for self oracle winner under small perturbation and ~.41 when transferring a winner to an independent seed. Procedure differences matter, gaps do not identify noise fractions or components. Our existing audit forbids interpreting H−H' or sign/transfer ratios as deployable headroom, fractions of noise, or causal decompositions.

5. Development concentration test. For each window average the three seeds' N6 vs C gains, take the original hierarchical contribution (multiply by its original weight), then among 2206 nonzero windows zero out the 67 largest signed contributions (top 3%, ceil) without changing weights. Mean +5.118462728 falls to +.264281670. Precommitted sensitivity flag if ≤0, not met. 33/40 positive day means, retaining 38 days after removing best two gives .8795 of original, largest day .0833 of total. W2: 27/40 positive, remove best two days gives .7735, largest day .1440. Only N6−C got the 3% diagnostic. No registered discount criterion fired. A skeptic: this same top share ~94.84% is possible with 2206 iid equal-weight Normal gains, mean ~6.76, sd 90 mm, plus zero windows, so cannot evidence rare special scenes. Another phrasing was “mean is difference of two large tails.” D-dev individual-seed conditional loss *rates* averaged over seeds among acting windows: N6 ~.4993, S ~.4380 by raw count. These are not full-distribution gains, nor for per-window seed average. For W2 a symmetric trim, sign-specific gross shares, absolute changes or influence diagnostic are possible. Distinguish which summaries are already known from what is identified.

## Supplement B. Measurement facts, including often overlooked aggregates

Use V_X = E[realized G_e(δ_X)] over all windows, above C, abstentions zeros; e here calibrated residual. Let D_X=Eρ(δ_X), η_X=V_X/D_X when meaningful. E represents fixed weights and equal-seed pooling (sum weights to one). Nominal changes in predictions are measured on the same 30 output frames. Floating error negligible for these aggregate magnitudes. An earlier D-dev prior-only S-PI-med WITHOUT calibration relative to native output had acted_U=8.89886709, acted_per_mm=.23177024 pooled, top displacement fifth contributes 6.37560551 at .27348809 and carries .60716395 of displacement. This comparison does not report D for current S(F0) on D-dev.

For model A on D-holdout we have ALL the following aggregates already on disk, same eligible windows and same weighting. Compute whatever is possible with them. No raw rows. A_i and B_i = original S and N6 act flags (letter A overloaded with architecture A only in this notation). On A_i=1, output of S equals calibrated baseline plus selected raw top swap trajectory minus native raw top trajectory. The same calibration is subtracted from both trajectories. Else S=C. N6=C when B_i=0. Define X,Y = signed gains of S,N6 above C. V_X=E X and V_Y=E Y, h_S=E[(-X)_+], h_N=E[(-Y)_+], D_A=E[A_i(X−Y)] (legacy label for a **gain**, not a displacement), T_off=E[(1−A_i)|Y|]. A separate preregistered table reported R1=E[A_i X]/E[A_i ρ(selected raw−native raw)] and R2=E[A_i(X−Y)]/E[A_i ρ(S output−N6 output)]. All use original total weights. The second denominator excludes windows where S abstains. No separate Euclidean displacement of N6 supplied. The following seed rows are in order V_X V_Y h_S h_N D_A T_off R1 R2
06 6.587884972 1.58736458 14.630467211 15.090660721 4.813811754 .64140189 .14418626424757 .091770060928624
07 7.410797142 2.86585532 14.81924142 25.06239691 3.808206028 7.65450319 .15769064372843 .08863801862681
08 4.972824820 3.13579733 15.22436050 14.29691666 1.773098893 .41325789 .11049895724644 .0494835328640

There is also an exact descriptive partition. On S-active windows, define high displacement as strictly exceeding seed-specific 80th percentile of raw S displacement. Original total weights, zero outside. Contributions to V_X from high group per seed 5.56963903,5.18093190,3.54037073. Contributions to D_A from same group 2.41450494,1.39048164,.35614614. Shares of S displacement .5959558924,.5116476954,.5629977233. Non-high among actives is the complement. The table is descriptive. An act flag, step, ADE gain and gain on a selected subset have distinct denominators. Also independently, for held-out S minus N6 on A_i=1, group by two changes (closest native trajectory to the selected output; original top-number switching). Neither flag changes +2.590 to all-window W2, only closest changes +.230, both change +.628, number-only small suppressed. No identity of true semantic mode is available. 


## Current numerical design and two earlier technical notes
On W, 5,858 aligned scenarios, same cases for three passing fitted seeds 06,07,08, per-seed equal-case statistics. Paired W2 positively oriented toward S. For intervals the registration uses a common n-out-of-n scenario bootstrap matrix (20,000 draws of n, PCG64, quantile by linear interpolation, fixed predictions and same sample indices for all three seeds, seed weights 1/3). Pool each contrast linearly across seeds within a scenario/draw. This is explicitly how the second model computes its point and paired interval. It is not an experiment with three disjoint evaluation sets. First model 95% W2 paired interval [-0.5734251959133233,3.0702974815678545], a second wider band [-0.9858570625917984,3.4664660766476056]. Second model 95% by seed and pool (point,low,high): (0.82139403614,0.23828533515,1.39506928090), (1.17758917981,0.52047942026,1.83015341375), (2.33625944385,0.91410562298,3.82863144765), (1.44508088660,0.82880169873,2.08576663196). These are not analytic normal intervals. Models are actually fixed in the conditional reanalysis, not retrained per bootstrap. Fitted evaluation rules use cross-fitting. No full bootstrap draws available here. AutoBot W T_off = all-scenario E[|d| 1{S off}] = 0.24846869771,0.48335033162,1.90072073567. D holdout T_off = .64140189,7.65450319,.41325789. Off-S signed means are in the tables. For Wayformer W S acts 1015/1446/965 out of 5858 respectively, no T_off reported, no guarantee that d=0 if S abstains. Do not assume marginal act rates give joint rates. Do not transfer a support condition across architectures. In particular whether no available swap forces N6 to be zero would require verification. No within-window cross-seed sign or covariance records supplied. Nominal vs stricter reference thresholds and heldout units matter.

Here are current derived aggregate tables with more digits (pair+ and pair- are both magnitudes), followed by a prior mathematical argument and an internal analysis. Sections are from different rounds, may conflict or be challenged. No data-generation facts may be inferred just from a file name or a proposed design.

1 tag VS VN W2 LS LN QS QN diff_pp amount balance Lpair Qpair pair+ pair- common_abs_eachArm betaS/betaN
Hold20261006 6.58788497 1.58736458 5.00052039 35.84881939 31.76868602 0.59188427 0.52498316 6.69011029 0.47683470 4.52368569 41.33771295 0.56048376 23.16911667 18.16859628 13.13989623 3.67784749
Hold20261007 7.41079714 2.86585532 4.54494182 37.04927998 52.99064914 0.60001270 0.52704114 7.29715594 -2.02541222 6.57035404 40.47868720 0.55613994 22.51181451 17.96687269 24.78062096 3.69853839
Hold20261008 4.97282482 3.13579733 1.83702749 35.42154582 31.72963064 0.57019492 0.54941434 2.07805783 0.44158721 1.39544028 27.47186195 0.53343471 14.65444472 12.81741723 19.83965725 1.42053743
Holdpool 6.32383564 2.52967241 3.79416323 36.10654840 38.82965527 0.58757187 0.53257397 5.49978915 -0.32716996 4.12133320 36.42942070 0.55207554 20.11179197 16.31762873 19.25339148 2.68839978
simple-mean/seed Hold 0.58736396 0.53381288 -0.36899677 4.16316000 0.55001947
Hold-omit20261006 6.19181098 3.00082632 3.19098466 36.23541290 42.36013989 0.58543867 0.53542040 5.00182686 -0.74022882 3.93121347 33.97527457 0.54696040 18.58312962 15.39214496 22.31013911 2.41213161
Hold-omit20261007 5.78035490 2.36158095 3.41877394 35.63518261 31.74915833 0.58110461 0.53719124 4.39133689 0.45970052 2.95907342 34.40478745 0.54968457 18.91178070 15.49300675 16.48977674 2.18074504
Hold-omit20261008 6.99934106 2.22660995 4.77273110 36.44904969 42.37966758 0.59601541 0.52626979 6.97456220 -0.72522681 5.49795791 40.90820007 0.55833465 22.84046559 18.06773448 18.96025860 3.65497446
WOMD20261006 15.55770101 13.58921916 1.96848185 46.26276946 47.66840839 0.66814494 0.64253905 2.56058894 -0.43670951 2.40519135 46.47712790 0.52117689 24.22280487 22.25432303 23.72702498 1.17964123
WOMD20261007 14.18877930 14.25844644 -0.06966714 46.99125388 50.24600038 0.65097255 0.64188638 0.90861725 -0.95318160 0.88351447 49.95163816 0.49930265 24.94098551 25.01065265 23.64280805 1.06403837
WOMD20261008 20.09777469 18.37073690 1.72703779 66.86738917 64.64658684 0.65028084 0.64208590 0.81949394 0.64928874 1.07774906 66.86090276 0.51291515 34.29397028 32.56693249 32.32653662 1.05767595
WOMDpool 16.61475167 15.40613417 1.20861750 53.37380417 54.18699854 0.65564519 0.64215711 1.34880795 -0.24217115 1.45078865 54.42988961 0.51110252 27.81925355 26.61063605 26.56545655 1.09488150
simple-mean/seed WOMD 0.65646611 0.64217044 -0.24686746 1.45548496 0.51113157
WOMD-omit20261006 17.14327700 16.31459167 0.82868533 56.92932153 57.44629361 0.65056632 0.64199864 0.85676763 -0.15124792 0.97993325 58.40627046 0.50709415 29.61747790 28.78879257 27.98467234 1.06033632
WOMD-omit20261007 17.82773785 15.97997803 1.84775982 56.56507932 56.15749762 0.65758608 0.64227822 1.53078528 0.12221920 1.72554062 56.66901533 0.51630309 29.25838758 27.41062776 28.02678080 1.10759098
WOMD-omit20261008 14.87324015 13.92383280 0.94940735 46.62701167 48.95720439 0.65949167 0.64220412 1.72875478 -0.70300935 1.65241671 48.21438303 0.50984569 24.58189519 23.63248784 23.68491651 1.12156854
WF20261006 1.55985320 0.73845916 0.82139404 9.93165195 8.77475597 0.57852939 0.54207862 3.64507776 0.13953092 0.68186312 8.20205521 0.55007245 4.51172462 3.69033059 5.25217635 1.86625421
WF20261007 1.67547766 0.49788848 1.17758918 11.25525632 6.86392016 0.57443090 0.53626852 3.81623753 0.48611837 0.69147081 9.85512746 0.55974500 5.51635832 4.33876914 4.13202451 2.05221753
WF20261008 2.86269006 0.52643062 2.33625944 15.33148184 7.66910483 0.59335986 0.53432152 5.90383454 0.97834286 1.35791658 15.64977521 0.57464195 8.99301733 6.65675788 3.67540573 2.72015549
WFpool 2.03267364 0.58759276 1.44508089 12.17279671 7.76926032 0.58349247 0.53781523 4.56772350 0.53418286 0.91089802 11.23565263 0.56430783 6.34036676 4.89528587 4.35320220 2.20790573
simple-mean/seed WF 0.58210672 0.53755622 0.53466405 0.91041684 0.56148647
WF-omit20261006 2.26908386 0.51215955 1.75692431 13.29336908 7.26651249 0.58534646 0.53524108 5.01053716 0.72676381 1.03016051 12.75245134 0.56888575 7.25468782 5.49776351 3.90371512 2.42178861
WF-omit20261007 2.21127163 0.63244489 1.57882674 12.63156690 8.22193040 0.58752959 0.53846085 4.90687339 0.55557203 1.02325471 11.92591521 0.56619311 6.75237097 5.17354423 4.46379104 2.27580986
WF-omit20261008 1.61766543 0.61817382 0.99949161 10.59345414 7.81933806 0.57635212 0.53952853 3.68235967 0.32146637 0.67802523 9.02859134 0.55535147 5.01404147 4.01454986 4.69210043 1.93157018
2 group mass, S,N,W2 full contributions; S,N,W2 conditional densities; M_S, V_S/M_S
Hold 20261006 Top 0.12855510 5.56963903 3.15513409 2.41450494 43.32491750 24.54304909 18.78186842 27.22928490 0.20454592
Hold 20261006 Rest 0.51746685 1.01824594 -1.38106087 2.39930681 1.96775106 -2.66888762 4.63663869 18.46081607 0.05515715
Hold 20261006 Off 0.35397805 0.00000000 -0.18670864 0.18670864 0.00000000 -0.52745823 0.52745823 0.00000000 -
Hold 20261007 Top 0.08559671 5.18093190 3.79045026 1.39048164 60.52723324 44.28266410 16.24456914 24.04529013 0.21546556
Hold 20261007 Rest 0.34167810 2.22986524 -0.18785915 2.41772439 6.52621651 -0.54981326 7.07602976 22.95050472 0.09715975
Hold 20261007 Off 0.57272519 0.00000000 -0.73673579 0.73673579 0.00000000 -1.28636875 1.28636875 0.00000000 -
Hold 20261008 Top 0.12873800 3.54037073 3.18422459 0.35614614 27.50058884 24.73414729 2.76644155 25.33679160 0.13973240
Hold 20261008 Rest 0.51632373 1.43245409 0.01550134 1.41695275 2.77433324 0.03002252 2.74431072 19.66657263 0.07283700
Hold 20261008 Off 0.35493827 0.00000000 -0.06392860 0.06392860 0.00000000 -0.18011188 0.18011188 0.00000000 -
Hold pool Top 0.11429660 4.76364722 3.37660298 1.38704424 41.67794294 29.54246185 12.13548109 25.53712221 0.18653814
Hold pool Rest 0.45848956 1.56018842 -0.51780623 2.07799465 3.40288757 -1.12937408 4.53226166 20.35929781 0.07663272
Hold pool Off 0.42721384 0.00000000 -0.32912434 0.32912434 0.00000000 -0.77039719 0.77039719 0.00000000 -
per-seed mean conditional S,N Hold 0 43.78424653 31.18662016
per-seed mean conditional S,N Hold 1 3.75610027 -1.06289279
per-seed mean conditional S,N Hold 2 0.00000000 -0.66464629
WOMD 20261006 Top 0.14441789 11.11225874 8.99599809 2.11626065 76.94516752 62.29143834 14.65372918 36.88908641 0.30123432
WOMD 20261006 Rest 0.57767156 4.44544226 4.57141630 -0.12597404 7.69544940 7.91352149 -0.21807209 21.36668405 0.20805485
WOMD 20261006 Off 0.27791055 0.00000000 0.02180476 -0.02180476 0.00000000 0.07845964 -0.07845964 0.00000000 -
WOMD 20261007 Top 0.12751792 8.50768132 7.27943595 1.22824536 66.71753302 57.08559012 9.63194290 32.19160368 0.26428262
WOMD 20261007 Rest 0.50973028 5.68109799 6.93448838 -1.25339040 11.14530208 13.60423072 -2.45892865 26.03592532 0.21820227
WOMD 20261007 Off 0.36275179 0.00000000 0.04452211 -0.04452211 0.00000000 0.12273435 -0.12273435 0.00000000 -
WOMD 20261008 Top 0.12000683 15.02811444 13.12249384 1.90562059 125.22716128 109.34789322 15.87926805 55.14468630 0.27252153
WOMD 20261008 Rest 0.47968590 5.06966025 5.51822437 -0.44856412 10.56870810 11.50382859 -0.93512049 32.30548036 0.15692880
WOMD 20261008 Off 0.40030727 0.00000000 -0.26998132 0.26998132 0.00000000 -0.67443520 0.67443520 0.00000000 -
WOMD pool Top 0.13064755 11.54935150 9.79930930 1.75004220 88.40082895 75.00568885 13.39514010 41.40845879 0.27891286
WOMD pool Rest 0.52236258 5.06540017 5.67470968 -0.60930952 9.69709614 10.86354553 -1.16644940 26.56936324 0.19064816
WOMD pool Off 0.34698987 0.00000000 -0.06788482 0.06788482 0.00000000 -0.19563919 0.19563919 0.00000000 -
per-seed mean conditional S,N WOMD 0 89.62995394 76.24164056
per-seed mean conditional S,N WOMD 1 9.80315319 11.00719360

4 On A. LS, LN_on, QS, QN_on, difference pp, amount, balance, paired L_on, Qdiff_on, Qdiff_off; L_S/M_S; min eff ratio
Hold 20261006 35.84881939 31.12728413 0.59188427 0.52849708 6.33871899 0.56838476 4.24542699 40.69631105 0.55914310 0.64554731 0.78460801 2.88566862
Hold 20261007 37.04927998 45.33614595 0.60001270 0.53973200 6.02807055 -1.15804557 4.96625160 32.82418401 0.55800915 0.54812434 0.78835309 2.91575416
Hold 20261008 35.42154582 31.31637275 0.57019492 0.55108711 1.91078059 0.49788370 1.27521519 27.05860406 0.53276405 0.57734710 0.78708662 1.11808600
Hold pool 36.10654840 35.92660094 0.58757187 0.53978663 4.77852362 0.02291784 3.44212105 33.52636638 0.55167633 0.55668587 0.78669640 2.11495443
WOMD 20261006 46.26276946 47.41993970 0.66814494 0.64305601 2.50889316 -0.36011247 2.35039908 46.22865920 0.52152654 0.45612172 0.79413196 0.93679080
WOMD 20261007 46.99125388 49.76265005 0.65097255 0.64281720 0.81553584 -0.81420779 0.78906276 49.46828783 0.49974585 0.45394427 0.80702813 0.85870890
WOMD 20261008 66.86738917 62.74586610 0.65028084 0.64854140 0.17394340 1.23160277 0.22545371 64.96018203 0.51121500 0.57102077 0.76463421 0.80873522
WOMD pool 53.37380417 53.30948528 0.65564519 0.64513382 1.05113642 0.01934577 1.12138691 53.55237635 0.51065063 0.53868022 0.78516496 0.85966259

## Earlier general oracle argument (review as a conjecture)

## 3　反号命题可以放正文，最强的一句是它不能识别什么

### 3.1　命题及其精确边界

令 $e$ 是当前被评分输出减未来，$a$ 是选定后的输出位移，$G_e(a)=\rho(e)-\rho(e+a)$。假定可积。$\mathcal I$ 包含选择前可用信息，包括可查到的菜单。策略选择的轨迹位移必须对该信息可测，附加随机数须在给定信息后独立于未来。允许保持原输出。由范数凸性，

$$
G_e(a)+G_{-e}(a)=2\rho(e)-\rho(e+a)-\rho(e-a)\le0.
$$

所以你的条件对称命题成立。给定 $\mathcal I$，若 $e$ 与 $-e$ 同分布，**任何这样的策略在该基准之上的条件期望收益至多为零，弃权达到零**。可能还有其他最优动作。联合中心对称是充分条件，对可加的 ADE，甚至每帧二维残差边际各自中心对称就够。不能在切换到真值后才选中的轨迹上偷偷放进同一个前提。

还有一个量化版本。记给定信息后的残差分布为 $P$，反号分布为 $P^-$，$W_{1,\rho}$ 表示按 $\rho$ 距离计算的一阶 Wasserstein 距离。对任意固定动作有

$$
E_P G_e(a)\le \tfrac12\{E_{P^-}\rho(e+a)-E_P\rho(e+a)\}
\le \tfrac12 W_{1,\rho}(P,P^-).
$$

第一步来自上述反号不等式，第二步来自任意耦合中距离函数的 1-Lipschitz 性再取下确界。每一帧可分别用自己的距离再平均，避免把帧间依赖差异也算进来。按第 4.2 节的奇偶分解，$O$ 对 $e$ 也是 1-Lipschitz，右端还能再减去 $E_PK$。 常数 $1/2$ 可由非零确定残差、可完全抵消的动作取到。此处利用的是总体条件分布。每窗一次观测不能给出这个距离，不建议把它当成新实测列。

**对 ADE，更准确的“没有可赚收益”的充要条件**是在允许任意逐帧变化时，每帧零点是条件几何中位数。令 $b_t=E[e_t/\|e_t\|\cdot1_{e_t\ne0}\mid\mathcal I]$，零残差项按零处理，$p_t=P(e_t=0\mid\mathcal I)$。沿 $a$ 的条件期望收益在原点的右方向导数为 

$$
\frac1{30}\sum_t\{-b_t^\top a_t-p_t\|a_t\|\}.
$$

若每帧 $\|b_t\|\le p_t$，任何方向都不能改善，凹性把局部结论推到全局。若某帧满足 $\|b_t\|>p_t$，只在那一帧沿 $-b_t$ 移动足够小的一步便有正期望收益。有限替换菜单未必包含那一步。对它，恰当判据是所有合法动作条件期望增益的最大值是否大于零。轨迹可行性约束会改变反方向推论。

三个不能省的限定如下。

1. **中心对称足以推出零均值和坐标中位数包含零，逆推不成立。** 残差 $+1,-9$ 以 0.9、0.1 出现，均值零，移动 −1 仍平均赚 0.8。改成各一半，均值 −4，零点已是绝对误差中位数。更贴近代码的反例是六个等权二维残差 $(1,0),(1,0),(-1,3),(-1,-3),(0,1),(0,-1)$。每个坐标的边际都对称，均值和唯一坐标中位数都为 0，向左移 0.5 仍改善 0.06338。开发集校准代码确实按逐帧逐坐标中位数构造，不能据此断言消尽 ADE 可修正项。（第 128–130 行）（第 22–25 行）
2. **正总体收益**指相对于正在讨论的对称中心。若此收益严格为正，则处处条件中心对称不可能成立。样本点值为正不能直接推出总体。$W2$ 比的是两种变化，完全可能在两者都比原点差时仍为正。C 相对原生、N6 相对 C、S 相对 N6 是三种比较。没有证明它们都在修正同一种速度偏差。
3. **事后上界也不等于散布。** 对同一种双点残差分布，菜单只给原点，改善为零。允许正反两个可完美匹配的动作，放大残差与匹配动作后改善可任意大。容量、目标和两者的几何关系共同作用。对称情形允许大的事后空间，并不要求它大。

### 3.2　即使两边的事后最优完全相同，决策价值仍可取遍整个区间

一个比单个对称世界更有力的例子如下。取三条候选，每帧坐标为 0、+100、−100，原生首选为 0。令 $Z$ 及另一份独立抽样均以 0.4、0.3、0.3 取这三个位置。先给决策者看均匀随机数 $U$ 和 $Z$。若 $U\le q$，未来取 $Z$，否则取独立抽样。$q$ 是已知世界参数。（第 138–151 行）（第 67–73 行）

对所有 $q$，输入信号的边际、未来边际、候选位置、**整组逐候选损失的边际分布**以及正反号事后上界都相同。选中真实未来可改善 60 mm。决策时无信号的部分以 0 为中位数，有信号的部分可全取，所以最优收益正好 $60q$ mm。取 $q=0$ 时，把首选和真实最优的差全归为决策失误，便会把表现最优的决策者也判错。取 $q=1$ 时，同样的差又真能全部追回。这个小例子适用于重复帧的 ADE 和终帧 FDE。它没有假定各个世界的置信度都已经按信号条件校准。

在同一基准、同一含弃权动作集、同一信息下，可以用下面的恒等式组织全文。令 $H=E\max_a G_e(a)$，$V^*=E\max_a E[G_e(a)\mid\mathcal I]$，$V_\pi$ 是被审计策略的期望收益。

$$
H-V_\pi=(H-V^*)+(V^*-V_\pi).
$$

第一项衡量知道未来多出的价值，第二项衡量该规则相对同信息最优规则的差距。两项非负。没有另行识别 $V^*$，不能拿 $H-V_\pi$ 解释其中任何一项。尤其不能把相对原生的 H 减去相对校准的 S 或直接减 W2。若另有合规同菜单策略实际胜过当前规则，那个正差才给第二项提供下界。输出修正可能不属于纯输入菜单，要先说清动作集。

#### 还可以精确匹配本项目不相等的两项上界

外审第 764–812 行分别给出非对称数值和逐帧对称的例子。我把这两件事合到一起，对本项目的实际均值做了验算。 给定 $H_+=a,H_-=b$，其中 $a/3\le b\le a$。取三帧幅度

$$
m=\tfrac32(a-b),\qquad z=\tfrac34(a+b),\qquad (m,z,z).
$$

三帧符号等概率取乘积为正的四种组合，沿同一坐标轴，整个三帧块重复十次。固定菜单为这四条残差的相反数和弃权。每一帧的边际正负完全对称，任何固定动作的期望收益不大于零。原事后赢家可消除全部误差，取到 $(m+2z)/3=a$。反号后至少错一帧，错最短那一帧可达到下界，故反号上界为 $a-2m/3=b$。这套构造还可沿用上一段的信号，让最优决策值从零连续变到 $a$。此处的逐帧对称指无额外信号的端点。

| 匹配对象 | $m$ | $z$ | $H_+$ | $H_-$ | 无信号最优 | 完整信号最优 |
|---|---:|---:|---:|---:|---:|---:|
| nuPlan 开发集替换 | 27.792 | 81.953 | 63.899 | 45.371 | 0 | 63.899 |
| WOMD 替换 | 35.561 | 94.878 | 75.106 | 51.398 | 0 | 75.106 |

这比只看公平反号后的新均值更接近审稿问题。**即使原上界和反号上界相差很大，且两项数字都精确给定，仍可能没有任何逐帧可兑现的信号。** 事后挑一整条轨迹能利用帧间联合结构，固定动作的期望 ADE 却逐帧相加。例子只匹配指定的两项均值，未拟合真实菜单和其余经验事实，当然也没有否定已测到的 S 与 N6 收益。


## Subsequent discussion of descriptive shares and transverse action tests (review as proposals)


图左标种子，右为等权合并。均为三秒首选 ADE。正负贡献是全体分母上的量，图中没有置信区间。

## 1　三种分母，三个问题

令 $J$ 为 ADE，$C$ 为本格共同校准，留出取 C-med，WOMD 取 C-eval。$X=J(C)-J(S)$，$Y=J(C)-J(N6)$，$D=X-Y$。改善为正，单位 mm。以下的 $E$ 表示原窗口权重和通过种子的等权平均。各臂原有弃权逻辑保留，$D$ 在 S 弃权时仍可能非零。先在每个种子每个窗取正部或绝对值，再聚合。

对任意一个增量 $Z$，定义

$$
V_Z=E Z,\quad L_Z=E|Z|,\quad h_Z=E[(-Z)_+],\quad
Q_Z=\frac{E Z_+}{L_Z}=\frac{V_Z+h_Z}{V_Z+2h_Z},\quad b_Z=2Q_Z-1.
$$

改善份额写成大写 $Q$，避免与原表中名为 q_mm 的有量纲分量混淆。$L=0$ 不定义份额。$Q$ 是按绝对改变量加权的正收益份额。把它解释成改善的窗口比例、预测正确概率或场景命中率都不成立。对 $L>0$，允许回退的事后择优相对其回退基线有 $Q=1$。对以条件对称中心为基线的固定事前规则，总体 $Q\le 1/2$。若另换基准或两项动作相互比较，须另证条件。样本份额不直接证明总体条件分布。

### 1.1　相对共同校准，各自改善了多少

| 评估格 | $V_S$ | $V_N$ | $L_S$ | $L_N$ | $Q_S$ | $Q_N$ | 改变量项 | 净比例项 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| AutoBot nuPlan 留出 | 6.324 | 2.530 | 36.107 | 38.830 | 58.76% | 53.26% | −0.327 | +4.121 |
| AutoBot WOMD | 16.615 | 15.406 | 53.374 | 54.187 | 65.56% | 64.22% | −0.242 | +1.451 |
| Wayformer WOMD | 2.033 | 0.588 | 12.173 | 7.769 | 58.35% | 53.78% | +0.534 | +0.911 |

上述表采用先汇总 $V,h$ 再求比的口径，恰与合并 W2 对账。若先算每颗份额再等权平均，会得到另一个量。以留出为例，N6 后一口径为 53.38%。两项对称分账为 $A_L=(L_S-L_N)(b_S+b_N)/2$ 和 $A_b=(b_S-b_N)(L_S+L_N)/2$，和为 W2。它们等价于原有正负部的另一种展示。不得把净比例项写成信息的因果效应。 第 12–36 行。

| 逐颗 $Q_S-Q_N$，百分点 | 06 | 07 | 08 |
|---|---:|---:|---:|
| AutoBot nuPlan 留出 | +6.690 | +7.297 | +2.078 |
| AutoBot WOMD | +2.561 | +0.909 | +0.819 |
| Wayformer WOMD | +3.645 | +3.816 | +5.904 |

九行同号值得披露，但同一模型训练颗共享测试场景，两架构的 WOMD 场景也有重叠，不能当作九次独立成功。AutoBot WOMD 07 的改变量项为 −0.953，净比例项为 +0.884，合成 −0.070。包含基准的差还可能受基准选择影响。

**一个反例。** 两个等权场景的 S 损失为 (3,7)，N6 为 (5,6)。共同校准由 (4,9) 换成 (8,5)，两种校准均值相同。两臂实际损失、相对校准的平均收益与 W2 一字不动。$Q_S$ 却从 100% 变为 71.43%，$Q_N$ 始终为 75%。净比例项从 +0.875 变为 −0.196 mm。这是重选记账原点的例子，不涉及重拟合策略。 第 137–139 行。

### 1.2　直接比较 S 和 N6，能把事后与实得放在同一把尺上

建议正文先给直接配对的量。$L_D=E|X-Y|$，$Q_D=E[D_+]/L_D$。因为同一窗的两项共用校准，固定两臂输出后，这里共同原点已完全抵消。$Q_D$ 高于一半与 W2 为正等价。它增加的是比较尺度，不是第二次方向检验。

| 评估格 | S 胜出的正贡献 | N6 胜出的正贡献 | $L_D$ | $Q_D$ | W2 | 原带 mm |
|---|---:|---:|---:|---:|---:|---|
| AutoBot nuPlan 留出 | 20.112 | 16.318 | 36.429 | 55.21% | +3.794 | 日 [1.981,5.607]，聚类 [1.755,5.833] |
| AutoBot WOMD | 27.819 | 26.611 | 54.430 | 51.11% | +1.209 | [−0.573,3.070]，另一带 [−0.986,3.466] |
| Wayformer WOMD | 6.340 | 4.895 | 11.236 | 56.43% | +1.445 | [0.829,2.086] |

保留原登记判读。留出两条名义带均高于零且包含操作参照 3.185 mm。AutoBot WOMD 方向未定，两带上端均低于 3.789 mm。Wayformer WOMD 区间为正，上端低于 2.702 mm。这里的带只属于 W2。新增量是描述性重算，未增加置信度。所有差额用未舍入值计算。

**为什么值得两张表。** 两窗等权，令 $X=(4,-2)$，$Y=(3,-2)$，另一个世界把 $Y$ 对调为 $(-2,3)$。两臂各自的 $L,Q$ 和 W2 完全相同，$L_D$ 却从 0.5 变成 5.5，$Q_D$ 从 100% 变成 54.55%。两张边际表不会告诉我们两条策略是否在同一批窗上赚亏。现有四项配对分量已经保留了这个有用差异。 第 98–100 行。


### 1.3　一个不用重访真值的事后对照

在每个窗口只允许从两臂**已经实际给出的输出**中择一。两臂都保留各自的门、回退和步长。取公平硬币选臂、固定用 S、知道未来后选较好的输出，三者相对共同校准的平均收益分别是

$$
V_{\rm mix}=\tfrac12(V_S+V_N),\qquad V_S,\qquad
U_{SN}=E\max(X,Y)=V_{\rm mix}+\tfrac12L_D .
$$

于是 $U_{SN}-V_S=E[(-D)_+]$。固定 S 相对公平随机选臂的优势，占事后择优相对同一随机规则优势的比例正好是 $W2/L_D=2Q_D-1$。对照不需要两种策略的成本相同才在损失上成立，但不能从中推出同成本部署效率。 第 123–136 行。

| 评估格 | 固定 S | 公平随机选臂 | 事后择 S 或 N6 | 比固定 S 多得 | 再允许回到 C 时的事后值 | $2Q_D-1$ |
|---|---:|---:|---:|---:|---:|---:|
| AutoBot nuPlan 留出 | 6.324 | 4.427 | 22.641 | 16.318 | 30.263 | 10.42% |
| AutoBot WOMD | 16.615 | 16.010 | 43.225 | 26.611 | 50.854 | 2.22% |
| Wayformer WOMD | 2.033 | 1.310 | 6.928 | 4.895 | 8.708 | 12.86% |

三选一可由原表算得 $U_{CSN}=E\max(0,X,Y)=V_N+h_N+p_{\rm old}$。它比二选一多出的恰是两臂同时受损时，回到 C 所避免的较小损失。注意原表 R 比较的是 S 与逐窗较好的 C、N6，参照不同。这两个事后量也都不同于替换菜单 H。不能把它们的余量归给可识别的场景，不能把 $2Q_D-1$ 称为最优选择能力的兑现率。

我认为这比写“事后策略的份额必为满分”更有内容。AutoBot WOMD 在 S 与 N6 之间逐窗改选的余量很大，但固定选择 S 的增量方向尚未确立。Wayformer 的逐窗改选余量小得多，固定 S 的净增反而有正区间。这是同一批已给出的预测上做的比较，不能证明两个架构在总体上存在显著差异。

### 1.4　把 S 弃权处的两臂都置零，会怎样

记 $A$ 为 S 实际出手，$D_A=E[AD]$，$T_{\rm off}=E[(1-A)|D|]$。S 弃权时 $X=0$。由此 $E[AY]=V_S-D_A$，$E[A|Y|]=L_N-T_{\rm off}$。这保留了 N6 原门，不是强制 N6 每窗出手。

| 对全体的贡献 | $L_S$ | $L_{N,A}$ | $Q_S$ | $Q_{N,A}$ | $D_A$ | 改变量项 | 净比例项 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 留出 | 36.107 | 35.927 | 58.76% | 53.98% | 3.465 | 0.023 | 3.442 |
| WOMD | 53.374 | 53.309 | 65.56% | 64.51% | 1.141 | 0.019 | 1.121 |

**有意思的是两域的合并绝对改变量都已近乎配平。** 逐颗看，留出两臂差依次为 +4.722、−8.287、+4.105 mm，WOMD 为 −1.157、−2.771、+4.122 mm。所以不能解释为每颗、每窗都已经配平。两域六行仍全部有 $Q_S>Q_{N,A}$。这些量只说明损益如何相抵，不能证明物理位移、出手次数或方向相同。AutoBot WOMD 按原规则仍须写“出手场景的超出修正净贡献尚未确立为正”。 第 76–84 行。

## 2　更正跨域表述，定位到哪一批窗

**上一轮的“反转”应限定在截断操作。** 对每颗，$G$ 为 S 出手且相对 C 的输出位移严格超过该颗出手窗第 80 百分位，$R_0=A\setminus G$，$O=A^c$。只保留 G 内原 N6 的改变量为 $-E[1_{R_0}Y]-E[1_O Y]$。它不能单独说明大位移对收益的排序方向反转。

留出大组的原权重可精确恢复。原程序中的 pi 是组内权重与出手权重之比，故逐颗取 $P_w(G)=\mathrm{pi}\cdot P_w(A)$，第二项取 action_rates 的 day_equal_rate。权重依次是车日等权、该车日内录制等权、该录制内窗口等权。分点本身按原脚本未加权取。WOMD 每颗用实际组数除以 5,858，三颗大组为 846、747、703 个场景。 第 35–41 行。 第 65–79 行。 第 104–123 行。 第 233–251 行。

表中组内均值为三颗先分别给每个种子与窗原权重、再合计组贡献除以合计组权重。它是原权重条件均值，不能换成组内重新给录制和车日等权。与三颗各自条件均值再算术平均也有区别，后者另见复算。标为 S 其余出手的一组含最低到第八十分位，不能直接叫中等误差或中速窗。 第 37–67 行。

| AutoBot | 组别 | 原权重占比 | S 组内收益 | N6 组内收益 | 组内 W2 | 对全体 W2 的贡献 |
|---|---|---:|---:|---:|---:|---:|
| 留出 | 大位移 | 11.43% | 41.678 | 29.542 | 12.135 | +1.387 |
| 留出 | 其余出手 | 45.85% | 3.403 | −1.129 | 4.532 | +2.078 |
| 留出 | S 弃权 | 42.72% | 0 | −0.770 | 0.770 | +0.329 |
| WOMD | 大位移 | 13.06% | 88.401 | 75.006 | 13.395 | +1.750 |
| WOMD | 其余出手 | 52.24% | 9.697 | 10.864 | −1.166 | −0.609 |
| WOMD | S 弃权 | 34.70% | 0 | −0.196 | 0.196 | +0.068 |

两域每颗都是大位移组的 N6 组内均值最高。只保留该组对 N6 的效果在留出为 +0.847，在 WOMD 为 −5.607。这里 S 与 N6 的组内均值都把本组内 N6 的弃权保留在分母中。留出 08 的其余出手组 N6 仍有 +0.030 mm，不能说三颗都亏。

### 2.1　差别是否主要来自 N6

留出减 WOMD 的 W2 差为 **+2.586 mm**，由大组 −0.363、其余出手 **+2.687**、弃权 +0.261 组成。只看其余出手，S 的全体贡献低了 3.505，N6 低了 6.193。该块是两臂同时下降，N6 下降更多。对称拆分组质量与条件均值变化，合计 +2.687 中有 −0.107 来自权重变化，+2.795 来自组内差值变化。后一项又分成 S 的 −3.087 和减去 N6 的 +5.882。各项独立四舍五入。 第 68–75 行。

跨域没有将同一批窗口随机分配，数据和权重、拟合、菜单、分点都可能不同。前述分解定位到了描述性差额，无法单独把差额归于 N6 的设计缺陷。即使 S 位移只是速度代理，也可能出现上述结果。开发集已有最高四个速度十分位的 N6 贡献约 3.996 mm，原总量约 5.118 mm。要写菜单位移有超出速度的择窗价值，至少要固定 N6 的拟议动作和资格，再在同折、同速度层配平原加权配额，比较位移排序与同信息残差模长或组内随机排序的净差。仅比较全体速度排序可能还混入层内差异。若稿件只描述上表，暂不增加这一实验。

留出和 WOMD 原位移表的超比例量仍按各自登记。这里不把大组每窗收益较高写成“每毫米必然更有价值”。留出原 S 对 C 的超比例量日带排零而聚类带含零，原双带判断保持。


## 3　改善份额能否量出信息

我同意把 $L,Q$ 放到跨模型解释的前排。它们能从已有正负部统一派生，对于主表所用的每个共同校准便于比较。**但要保留位移 $M$，尤其不能让 $Q$ 单独承担关于信息或几何的结论。**

### 3.1　两种效率分开讨论

在输出位移 $M=E\rho(a)>0$ 时，令 $u=L/M$。每窗反三角不等式保证 $0\le u\le1$。所以

$$
\eta=V/M=(2Q-1)u,\qquad
\eta_S/\eta_N=(b_S/b_N)\,u_S/u_N .
$$

留出 S 的 $u_S=0.786696$，AutoBot WOMD 为 0.785165。两域相对差约千分之二，合并 S 位移效率差异几乎全随净比例变化。留出 $b_S/b_N=2.6884$，乘 $u_S$ 后得到 2.11495，这是用 $u_N\le1$ 得到的**下界**。真实比值还要除以未知的 $u_N$。不应从下界倒推真正效率差异的来源。WOMD 同法下界为 0.860，不能定效率赢家。Wayformer 缺原位移，不外推。

同意随机保留与配平频率应作为现有数据的变换。对 $V_S,V_N,M_S,M_N>0$ 及 $0<t\le1$，存在 $tV_S>V_N,\ tM_S<M_N$，恰需 **$V_S>V_N$ 且 $\eta_S>\eta_N$**。若 S 收益只有 1、位移 1，N6 收益 2、位移 4，S 效率更高却不能靠少出手赢过 N6。原留出三颗均满足第一个条件，逐颗等价的简写在那里成立。一个共同的 t 还需多个可行区间相交。原共同例子可作直观说明，宜移附录。频率配平后的条件均值差仍涉及不同窗口。 第 145–147 行。

### 3.2　为什么同样的改善份额可以对应相差很大的不对称程度

取 $P_I$ 为给定事前信息的残差分布，$P_I^-$ 为其镜像。把策略使用的独立随机数纳入信息，给定信息后动作固定。对条件对称部分，固定动作平均收益非正。对其余部分，每次至多赚取动作位移。由此得到总体上界

$$
V\le E\big[\rho(a)\,\mathrm{TV}(P_I,P_I^-)\big].
$$

证明用两分布的共同子测度，其关于反号对称，剩余质量正好是总变差距离。除以 $M$ 得到的是位移加权的不对称程度下界。对 ADE 可逐帧用同一证明，再以帧位移加权。此界不能由观测的反号事后比代入，也不能把样本效率直接当成总体分布距离的置信下限。这是沿用上轮外审共同部分论证后的推导。 第 733–743 行。

一个专门检验 $Q$ 的反例。取两帧一维，固定动作 $(-d,-d)$，残差 $(d,d)$ 与 $(-d,-d)$ 的概率为 $0.6/d$、$0.4/d$，剩余概率均分给 $(d,-d)$ 和 $(-d,d)$，其中 $d\ge1$。前两类分别得 $d,-d$，后两类逐帧抵消后收益为零。每个世界都满足 $V=0.2,L=1,Q=60\%$。但 $M=d$，效率与总变差距离都等于 $0.2/d$，可任意小。可把两帧重复十五次得到三十帧的例子。这个构造不拟合交通样本。 第 140–142 行。

因此 $Q$ 能讲清损益平衡，不能量出信息有多少。原生或校准输出分别是哪一个对称中心必须写明。非识别构造继续保留。共同历史经额外前向可以产生原特征没有直接提供的决策输入；是否有超出可部署修正的价值，仍要做相应的同信息比较。

## 4　DenseTNT 首读不变，如何兑现两条预测

以本轮用户提供的两条读前预测为准。两项主观概率均为 0.7，第二项附带 W2 为正的条件。我没有把本机较早台账快照当作今天 19:27 的时间戳，也不以此次复算改动预测口径。建议主看原合同允许的联合行，同时列每颗和实际通过数。若原台账明确为逐颗事件，应照原文计，不能见结果后更换。

1. **两个改善份额均在 50%–70% 之间。** 对每臂 $L>0$，等价于 $V\ge0$ 且 $h\ge0.75V$。下端检验净收益方向，上端检验有无足量反向损失。若 $L=0$，份额缺失，不能填入 50%。
2. **若 W2 为正，净比例项至少占一半。** 对 $L_S,L_N>0$，无需除以小 W2。直接检验 $V_SL_N^2\ge V_NL_S^2$，因为 $A_b-A_L=V_SL_N/L_S-V_NL_S/L_N$。当 $V_S>V_N\ge0$ 且 $L_S\le L_N$，此项必成立。若 $V_S>0>V_N$ 也必成立。最有辨识力的是两臂为正且 $L_S>L_N$ 的情形。若 W2 非正，按条件不触发。联合行出现较大变化时，保留逐颗的抵消情况。

历史三格的联合点值都满足两个条件。AutoBot 两格在第二项的自动成立区，Wayformer 才是上述需要辨别的情形。不能把这三格当成事先预测的独立验证，或把预测二和 W2 的方向算作两份独立成果。 第 85–97 行。

**逐列核对后的最短做法。** 取原主表相同成员的 W1、W4、W2。按 $L_S=W1+2h_S$、$L_N=W4+2h_N$ 和 $L_D=2(p_{\rm old}+q_{\rm old})-W2$ 计算。原补表 p_mm、q_mm 均是以 mm 计的成分。尤其注意，原代码 paper24 里的 N6_abs_mm 按 $2(p_{\rm old}+q_{\rm old})-W2$ 生成，实际是 **S 相对 N6** 的绝对改变量 $L_D$，不能拿来当 N6 相对 C 的 $L_N$。同理 N6_positive_mm 为 $E[D_+]$。这在导出后的论文制表说明里明确即可。 第 7 项。 第 6–14 行。 第 7–29 行。

我核了逐窗量进入 T1 汇总的代码、按门合并、制表和最终投影。补表若缺或未获准提取，对应派生项留空。主表按原规则交付，保留原通过种子和区间。**不改首读、不增加列、不要求额外真值，不将新分析变成开跑条件。** MTR 和 NDPNet 等其余模型仅在有同义字段和合格输出来时纳入，这次未核准其生产链。


## 5　开发集先看动作距离，有些问题可以直接得到界

### 5.1　先决定要回答的差值

对两个在同一支持上定义的动作 $a,a'$，记 $\rho$ 为逐帧欧氏距离的平均。两臂在 A 外相同，则

$$
|V(a)-V(a')|\le C(a,a')=E[1_A\rho(a-a')].
$$

界来自反三角不等式。在不约束未来轨迹的情形，令每窗未来恰落在其中一臂上便能取到任一端点。界小可以排除大的净差；界大不能证明有用。把它叫作收益差上界比叫容量更准确，避免与事后菜单空间混淆。

**可以在不接新真值前回答一部分问题。** 开发集 CL259 的 $W2=2.501494$ mm。只要逐帧同长径向对照 $f$ 的距离界 $C_f$ 可按同一基底和支持得到，就有
$V_f-V_N\in[W2-C_f,W2+C_f]$。若 $C_f\le1.25$ mm，$V_f-V_N\ge1.251494$ mm，超过该样本原 W2 的一半。这里的 1.25 只沿用讨论中的关心量级，精确半值约为 1.250747。它既非登记 Δ，也不替代等效检验。若换支持、回退或配额，要重做同口径的锚点，不能沿用这个差。

### 5.2　横向符号、横向成本和径向差可以联合约束

固定实际 S 门和逐帧步长。令 $s=\ell+b$，其中 $\ell$ 是向预测残差轴的投影，$b$ 垂直于它。反射动作 $s^R=\ell-b$。$f$ 在原长度下指向负预测残差。记 $\theta$ 为 $s$ 与该径向的夹角。所有界在原全体分母上求，先逐帧算几何再平均。

- $B=E[1_A\rho(b)]$。比较 S 与反射本身的收益差要用 $2B$。比较其半差 $T=(V_s-V_{s^R})/2$ 或 S 与去横向投影的差才用 $B$。
- $C_f=E[1_A\rho(s-f)]$。单帧距离为 $2d\sin(\theta/2)$，$d$ 为 S 当帧步长。
- $U=E[1_A\rho(\ell-f)]$。单帧距离为 $d(1-\cos\theta)$。对应的横向距离是 $d\sin\theta$。

令 $K=V_\ell-(V_s+V_{s^R})/2\ge0$。一个可额外利用的约束为

$$
|T|+K\le B,\qquad
\left|(V_s-V_f)-(T-K)\right|\le U .
$$

第一式因为 $K+|T|=V_\ell-\min(V_s,V_{s^R})$，两个端点距投影都只有 $B$ 的平均距离。第二式因为 $T-K=V_s-V_\ell$。**如果将来 S 胜过逐帧同长径向的数值超过 $U$，便能断定横向符号的净价值在这个样本上足以抵偿横向损失。** 只看一个正差没有这个保证。反过来，若横向上界很小，径向上界仍可很大，例如动作恰好沿反方向。不能仅因反射无法拉开就删掉径向问题。27,225 个二维合成组合核对成立，证明如上。 第 143–144 行。

当预测向量恰为零时，各对照保留原 S 当帧动作，相互差为零。若把小向量也判为不可用，须提前按量纲和数值分辨率定规则，不能看收益选阈值。令 $M_\epsilon$ 为这些帧原 S 步长对全体的贡献。只在这些帧改变方向且不伸长，任何一个对照相对 S 的差值偏移至多 $2M_\epsilon$。先看这项上限，再决定是否需要设额外阈值。旋转的是评估残差，反射用的是事前预测轴。前者的事后比例不能给出后者的上限。

### 5.3　对实验顺序的意见

1. 维持 DenseTNT 主线和留出关闭。把本报告的直接配对和共同校准两张表用已有汇总离线生成即可。
2. 若获准做开发集新用途，先核 CL259 旧表可用性。代码保存了每臂总收益和出手位，旧汇总只见胜率等，不足以恢复收益正负金额。以前生成的逐窗收益属于含真值信息的派生量，仍须保留用途边界。可优先做双方同时出手、仅 S、仅 N6 的贡献。当前没有打开这些文件。 第 532–536、645–656 行。
3. 若能恢复原动作、同折预测残差与合法支持，再算 $B,C_f,U$。仅有收益和出手位无法生成这三个界。重建时如需标签或重新拟合，明确更改成本口径。若只问能否保留原增量的一半且界已回答，就停止这一问题。若仍要区分符号、代价或真实方向，才考虑原开发集同次评分例外。正式留出不重开。
4. 只有要主张菜单提供额外择窗信息时，再加入同速度层、同配额的廉价对照。该问题不能由反射或 $Q$ 替代。没有把它列为全模型准入条件。





## 本轮实际问题（只按本章与开头研究提要作答）

，以下均请检验
1. 留出 6.9 主分层是 P_diff（以开发集原生误差拟合的难度分）五档 × L（槽外对象数）三档。原表只规定点值，禁止把原生 H 当成校准后收益的分母。有人从格均值另算 H/J，认为 3×5 条均随 L 严增，H 仅 10/15。按难度边际 H/J 相对稳定，按 L 则近翻倍，而两种动作在 C 上的增益归一化后没有稳定的梯度。研究者想把它作为第一问的核心证据，过去也有人主张重点展示 Q5 反例。前者预言 Wayformer nuPlan 至少 13/15 个高 L 比低 L 大，主观概率 0.80，且每颗五难度边际全在该颗均数的 ±25% 内，概率 0.65。两模型 L 切点、动作数、合格池可不同。哪些预言可评分，如何定义才不会移动球门？如何用已有格表分辨分母或分组、尺度效应、事后机会和实际收益？请给出你认为最有区分力的反证，不作独立 15 次二项检验。
2. S 是以预期收益选动作再过门，N6 用速度层轴和固定层内幅度，按预测投影符号走，绝对投影决定是否出手。两者残差预测用同一组可见特征，数值未必相同。难度门沿用各自的去门动作，重新分配同样数目的出手。有人认为 N6 相对难度门多受益是凸性必然，有人认为信息更强。请检验两种读法与证据。W-S 与原 N6 的差只有点值，未登记直接带。三颗整批约 +2.913/+1.216/+1.286，录制内 +3.394/+2.071/+1.094。有人将两个边际 SE 之和用作任意相关保守 SE，再以 2.50 判断。请区分日带、双向聚类和实际估计方法，检查能否用现有方差分量推出更有用的界。08 整批的 W 两臂共前缀 3015 窗，额外 85 窗若独自解释 2.334 则需约 132.43 mm/窗。各格原策略条件均值最高约 31.4。哪些论证允许关于共同窗下结论？
3. Wayformer nuPlan 第二次复制尚未开读。是仅保留点值比较，还是事前补一小组同次直接配对带，或有更值得的一项？候选包括 W-S(系统或录制)−N6、A-S−N6（全策略差与仅 S 原门上之差要区分），以及不增加前向的其它合理比较。可以得出哪些论文句子，是否要处理多重比较，增量证据值得什么代价？留出 AutoBot 不重开。
4. 新模型的时间优先级高于旧结果润色。MTR 逐动作 e(a) 能否给出真值无关界，是否足以分开 Top1 主读与其他读数？尤其要检查哪些选择固定、哪些未知、是否有不需事前确定实际动作也可用的包络，能否直接推出对区间、判句、Delta 或门的保证，何时应继续科学锁。请区分数学可行、已有字段和登记权限。DenseTNT 在正控成功前把 T1 一次权限预批、之后按已定条件核实再启动有什么实质科学风险？NDPNet 缺旧环境证据时如何精确界定可推断的命题？哪些问题不能被小样本或上界解决？
5. 请结合三个新模型的具体技术结构，提出能区分、能失败、可在现有读数范围打分的预测或判读表，明确机械恒等、无从判定、过门/缺格/多重性。哪一种观测会使论文改主句？如跨架构与跨域不同，请分开。列出三条主线下一步最值得做和不值得做的事。请选最有价值的几条数学和实证意见深入证明，不限于上述设问。避免夸大已有结果或按事后表现改终点。


请围绕实际研究优先级分配篇幅，给出可复核的关键数字、必要的论证及哪些不能推出来。不要在旧的聚合量上无休止扩展。
