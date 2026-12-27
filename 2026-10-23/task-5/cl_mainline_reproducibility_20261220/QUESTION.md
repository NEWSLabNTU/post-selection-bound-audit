# Independent technical consultation about agreement across decisions, uncertainty and identifiability

We study forecasting for road agents, top-1 three-second ADE, lower is better. This is an audit paper. You have no access to the raw observations or training instances. We invite an independent mathematical and empirical adjudication. Answer in Chinese. Include falsifiable implications, sharp proofs, counterexamples and numerically transparent arguments, constructive ideas, and editorial judgments. Use enough space to be rigorous. Prioritize substantive results over length. Aim for a readable report with the main conclusions near the front. Lean is optional, not the task. Do not invent data, literature, citations, actual executions or unavailable quantities. Do not expose private reasoning. No external tool, fit, new data access or change to a registered experiment is requested. Your answer is advisory, not an approval or an instruction to launch.

## The current question and disagreement

This dossier contains aggregate data, earlier evidence and proposed arguments from several people. No author's opinion is authoritative. Establish the scoring and uncertainty units independently. Critique both sides. In particular, give the strongest argument against your own favored conclusion. The latest numerical record below takes precedence over earlier guesses of what was available. Older embedded prompts are historical discussion, not instructions. Cases designated W are evaluated on common scenarios in WOMD. Architecture A is AutoBot, B Wayformer. D is nuPlan (dev and locked holdout are distinct). S is a frozen single-object replacement policy, N or N6 a one-pass output correction using the same history information, C the shared calibrated fallback. X=J(C)-J(S), Y=J(C)-J(N), d=X-Y=J(N)-J(S). A when used as an indicator means S took an action, seed specific. For the same seed, X=0 on S abstention, d need not vanish. D_A=E[A d] over ALL cases, not a conditional mean. T_off=E[(1-A)|d|]. V=E d=W2, L=E|d|, P=E d_+, Nminus=E(-d)_+, Q_D=P/L, b=2Q_D-1. The primary inference is about the unconditional equal-seed pooled W2 and its registered intervals. We want to avoid post hoc substitutes. No head-to-head test of architectures.

The latest discussant accepts earlier fixed-vs-ex-ante distinction, both-arm direct P,N identify W2 for fixed rules, previously derived Var(d)=4PNminus+Var(|d|) for a single law, the binary value G(I), TV bounds, mirror nonidentification, displacement-group ceilings, deterministic shrinkage and the transverse derivative. They retract that the marginal sign budget alone implies inconclusiveness: a best-case z ceiling 2.9 would not preclude significance. They raise a new case using actual intervals. Their claims below are hypotheses to evaluate.

1. In A-W, direct d is near-balanced, b=.022, but the earlier analysis overlooked per-seed and joint percentile bands for the acted contribution A*d, whose pooled point is 94% of W2. Shared resampling within scenarios across three seeds. Converting width/3.92: estimated SD of the seed mean on A*d 1.14/1.11/1.65 mm, minimum 2sqrt(PNminus/n) there .60/.65/.85, cancellation fraction 28%/34%/26%, per-scenario SD over absolute mass 1.89/1.72/1.95; average cross-seed correlation about .22. Estimated combined SD around .91. If independent, combined SD .765, reportedly even then z<=1.58. They suggest uncertainty does not require strong cross-seed correlation or exceptionally high noise relative to L. A previous synthetic weak-correlation example used full d marginal SD .71/.81/1.10; not matched to these bands. B-W on full d: .30/.33/.74, minimal .11/.13/.20, 13%/15%/7%, 2.75/2.59/3.64, b=.129, inferred correlation .15. Claim: z=b sqrt(n) L/sd, so much lower z on A is completely explained in a comparative sense by mean cancellation rather than noise per unit disagreement. Can the estimated joint percentile width replace E_i[(mean_seed d_i)^2], leaving only E_i|mean_seed d_i| to request in future? Identify any cross-unit mismatch and what can be said about full W2 using A*d and off aggregates. Provide robust numerical tests of whether this interpretation is justified beyond a normal proxy, and what precision contrast is actually informative.

2. New interpretation: across training seeds, estimated correlations for d, X and Y are respectively (.22 on A*d, .39 on X, unknown) for A-W; (.15,.31,.39) for B-W; (.22,.46,.49) for A-D holdout at day level. Hypothesis: individual gains over C reproduce across seeds, which arm wins hardly reproduces, most oracle opportunity is training-instance-specific; scene-only predictors might thus access only about 20% and the rest requires model-specific information. Is this a new scientific result? Identify what these numbers measure including sign vs amount, training randomness vs finite fixed systems, support, threshold tuning, heterogeneous scaling, common baseline, scene difficulty, off-diagonal vs diagonal dependencies. Give explicit finite examples or sharp bounds that would change whether this sentence is warranted. Use the actual point and dispersion information wherever possible. Seek a more diagnostic estimator or exact effect from existing aggregates. Ask whether agreement of the S gate itself can be bounded. Identify minimal joint statistics distinguishing cancellation and instability without a new model. Consider common vs seed-specific selection, directional transfer across seeds vs oracle actions, uncertainty across cases and uncertainty across retraining. Distinguish Pearson correlation, directional concordance, attainable gain, variance share. We particularly value original ways to exploit hidden structure in the data already exported.

3. On decision theory, latest discussant would keep G(I) in the main paper but present the TV thresholds only as scale illustrations. High-dimensional empirical TV can saturate, crossing 9.70% proves little, training and testing a new selector would cost a new dev approval. They favor the 98.48% number over group bound 2.223. Shrinkage is argued to restate V_S>V_N and eta_S>eta_N. Is there anything identifiable and useful beyond that fact? On W, lower bound on eta ratio only ~.86. If each N6 action moves exactly kappa* times m_k, can M_N be recovered from summaries without new truth? What would settle the empirical point, how likely to change the paper? No permission to open unused records. They argue ADE's frame separability should organize theory: an ex-ante action has expected value depending only on conditional per-frame marginals, whereas ex-post and mirror max across complete trajectories can depend on temporal coupling, enabling arbitrary asymmetries, even under per-frame symmetry. Establish scope, challenge and improve if possible; distinguish conditional, joint, time, action choice and motion-feasibility constraints. Is there a theorem understandable to domain readers that links the new cross-seed discussion with these two kinds of averaging/selection rather than just a disconnected set of bounds?

4. Consider F(t) in the previous note: a proposed derivation invokes g-B<=D<=g at projection and D=F(t)-F(0), g=tF'_+(0), assuming registered tangent tool already covers it. Verify calculus, scaling, zero handling, scope and scientific priority. Do not assume an unprovided code path. Rank proposed controls and the cheaper alternatives against the same audit questions, give the observable that would change the conclusion and the cost. Keep primary work unblocked. A new test is justified only if something important could change.

5. Two new forecasts supplied before seeing the third architecture. Probability .7 that inferred pairwise cross-seed correlation for W2 lies strictly below those for both W1 and W4. Probability .75 that for every passing seed 4PNminus/(n * per-seed SE^2) <=.40. The existing third primary table can report W1, W4, W2 and per-seed, joint paired percentile bands, supplementary P,Nminus or missing. No new output allowed for it. Give an explicit scoring interpretation, possible nonassessability, detect mechanical or confounded predictions, and how to report without changing the original statements. Consider older forecasts in the background too. Third architecture is DenseTNT W. New information is strictly limited to what is given here. No third outcome is supplied.

Start with a concise verdict, follow with technically reproducible details. Prioritize issues 1-2 and serious independent mathematical work over restating previous debates. Suggest brief manuscript wording only after checking premises. Which conclusion, if any, is stronger than either participant currently thinks, and what would reverse it?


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

## Your commission now
Review the questions at the very top using all relevant evidence. Develop your own theory or crisp numerical examples wherever that changes the audit. Resolve discrepancies explicitly. Supply a manuscript hierarchy and the most valuable missing quantity, including what would and would not change the next step. Write in Chinese. Do not issue operational instructions or invent citations.
