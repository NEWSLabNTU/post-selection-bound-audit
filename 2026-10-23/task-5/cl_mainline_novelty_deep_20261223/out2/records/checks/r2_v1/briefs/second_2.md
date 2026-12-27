You are second reader 2 of 7. 7 papers are already saved on this computer. The first reader's notes below may be wrong in any direction. "It holds" and "it does not hold" are equally useful; report what the text shows.

## Task
Reader 1 found an input-side arm and an output-side arm in each paper below. Your work is to attack that finding from both directions, with the text of the paper:
 (i) try to show it is NOT a comparison under the criteria: the arms are not reported together, one arm is only an ordinary baseline, the 'output side' is really a separate model or the 'input side' is really architecture, the information differs, the arms are nested, or the thing predicted is not motion at all;
 (ii) then try to show that a condition reader 1 may have marked too low is met: is the predictor in fact kept fixed between the arms, does the paper in words ask whether the gain can be had without changing the input, is the side information the same?
Then give your own c1..c5, verdict and level. Check every number that reader 1 noted against the lines; list wrong ones.

## Frozen criteria (do not change them)
# 收录与定级口径 v1（检索开始前写定；依据派发第 3、5、7、8 节，不增不减级别）

## 五个条件（每张卡片逐条标 是 / 否 / 部分 / 原文未明说）
- c1 同一篇工作里两侧都做了，并放在一起报告数字。
- c2 预测器固定：两侧比较时，主预测器的参数与结构不变（物理或水文模型标定后不再改，也算固定）。
- c3 输入侧：选择、替换、删减或改动送进预测器的输入；输出侧：不改输入，直接改预测结果，或不经过预测器直接作答。
- c4 两侧用同一份决策时可得的信息，或同一个打分器（是 / 部分 / 否）。
- c5 比较的目的里包含“输入侧的收益能不能不改输入就得到”这一问（原文有话可指；没有就写否）。

## 定级
- A：c1、c2、c3、c4=是、c5 全部成立。
- B：c1、c3 成立，c4=是或部分（同一份附带信息或同一打分器确实两侧都用），但 c2 或 c5 缺一或都缺。模型重训过、目的不同也算。卡片写明缺哪条。
- C：对冻结预测器的输出修正 / 残差修正 / 事后校准，与某种输入侧做法有数字比较，但信息不同（c4=否）；或输入选择的工作里设了“不经过模型”的对照。
- D：文中有明确主张（不只是做了实验）：选择类方法应先与同等信息的输出修正比较；或附带信息应先在输出端用一次当基线；或反过来批评这类基线。可以与 A/B/C 并存，记主级别并注明。
- 只读摘要或未能访问：不定级，不写方法细节。
- 联合训练模型内部的模块消融，不算冻结预测器上的输出修正（c2=否）；是否够 B 看 c4。

## 分母
- “本可以做这种比较的工作”：打开了正文（含实验节），文中有一个预测器，并且提出或评测了输入侧的选择/改动，或输出侧的修正/后处理，至少其一。
- “做了”：上述工作里，报告了输入侧与输出侧的数字比较（A、B，或 C 里的两类）。
- 只读摘要的、综述、纯数据集论文，不进分母。按范围 1-4 分别计；经引文图谱（范围 5）或最近八周检索找到的，归到其领域所属的范围，并另记来源。
- 同一工作的预印本与正式版只计一次。
Yardstick from the first round, so that levels stay comparable:
- frozen predictor, learned prompt at the input versus tuning only the prediction head on the same data: B (c3 = 部分);
- retrieved future fed into the decoder versus copying the retrieved future directly: B;
- other vehicles' observations fused before prediction versus their results merged after prediction: B (c2 = 否 when the arms are trained separately, c4 = 部分);
- map used to form the input coordinates versus map used to discard off-road predictions: B;
- plain "w/o module" ablation inside one jointly trained model where the input module and the output module use different information: none (c1 = 否);
- a refinement or correction module compared only with other refiners, or only with/without itself: none (c1 = 否);
- an input selector or filter compared only with other selectors, or only with/without itself: none (c1 = 否);
Reading of the C rule used in this pass (not part of the first-round yardstick; say so in 'against' if a verdict hangs on it): an ordinary baseline such as constant velocity in a results table is not an output-side arm unless the paper studies input selection or input change and sets the baseline against it.

## How to work
Work folder: D:/Codex/2026-10-23/task-5/cl_mainline_novelty_deep_20261223/out2 (all file names below are relative to it)
Python: /c/Users/12254/AppData/Local/Programs/Python/Python39/python.exe -B  (use Git Bash, never plain python)
tools/digest.py KEY prints an overview of a saved paper with line numbers (KEY = the folder name under fulltext/). Then read with sed -n 'A,Bp' FILE. Read the paragraph that explains each table; text extraction can break tables.

## Papers
### W0115 | RAPID: Route-Conditioned Diffusion for Controllable Motion Generation (Wenxing Lan 2026) | file fulltext/w0115/text.txt
Input-side arm named by reader 1: A reference route is fed to the diffusion generator as a condition (also sets the Frenet frame and the prior).
Output-side arm named by reader 1: The same target route is turned into a differentiable route objective that guides sampling of trained OptTrajDiff and VBD, whose inputs are unchanged.
Numbers noted by reader 1: AV2 val, same target route shared by all methods (1655-1657; same guidance objective for both baselines 1511-1535). Table 2, lines 709-744: input conditioning RAPID CSR 0.998, ORR 0.523%, latency 1.407 s; output guidance OptTrajDiff-Route CSR 0.868, ORR 4.995%, 2.582 s; VBD-Route CSR 0.891, ORR 6.641%, 32.007 s. Table 9, lines 2026-2046: route prototypes decoded without the denoiser minADE 3.830, ORR 6.085%, CSR 99.973%; full RAPID 2.492, 0.169%, 94.729%.
Tables reader 1 looked at: Table 2 (controllable generation, AV2 val), lines 709-744: Route fed as a condition (RAPID) vs the same route applied as gradient guidance at sampling on OptTrajDiff and VBD; also goal guidance and semantic modes; Table 9 (contribution of learned refinement), lines 2018-2048: Route-aligned motion prototypes decoded directly, prior samples only, vs full RAPID; Table 10 (w/o route conditioning, w/o joint denoising), lines 2049-2076: Denoiser with and without the explicit route input; Table 3 (representation and prior), lines 793-840: Cartesian/Frenet representation crossed with initialization prior

### W0490 | SD-RouteFusion: Ego-Trajectory Prediction with SD-Map Route Conditioning (Sviatoslav Voloshyn 2026) | file fulltext/w0490/text.txt
Input-side arm named by reader 1: SD-map route fed as an additional input through early fusion (I+K+R versus I+K).
Output-side arm named by reader 1: A gate picks between two finished trajectory hypotheses; also a route-following constant-velocity answer without the learned predictor.
Numbers noted by reader 1: Full test set, 8 s, ADE/FDE/MR (Table II): no route I+K 2.19/5.58/0.67 (659-662); route as input I+K+R 1.96/4.51/0.55 (669-672); late gating SD-RouteFusion 1.82/4.32/0.55 (688-691); route-only Route-CVM 5.10/12.02/0.80 (649-652). Turning cases, 8 s, ADE/FDE: I+K 2.47/6.43, I+K+R 2.04/4.63, SD-RouteFusion 1.92/4.50, Route-CVM 7.48/18.04 (653-693). Table III: image-led branch 2.59/6.59, route-led 1.91/4.47, gated 1.82/4.32 (713-723).
Tables reader 1 looked at: Table II, lines 633-706: Route-following constant velocity, image+kinematics, route added by early fusion, two-branch model with late gating; Table III, lines 707-743: Image-led branch alone, route-led branch alone, gated choice between them; Baselines, architecture and results text, lines 390-436;580-635: Definitions of the arms and the authors' early-fusion versus late-gating reading

### W1108 | Structured Machine Theory of Mind from Agent Trajectories (Nigel F. Doering 2026) | file fulltext/w1108/text.txt
Input-side arm named by reader 1: Same-agent past trajectories (K=10 desire context, 5 recent) are added as extra input to a transformer goal predictor.
Output-side arm named by reader 1: VisitFrequency answers directly by ranking destinations by goal frequency over the same K context episodes; BToM uses that frequency prior with a likelihood, no learned predictor.
Numbers noted by reader 1: Top-1 goal accuracy, belief-heldout test at 25/50/75/100% reveal: VisitFrequency 13.33 constant; BToM 24.79/33.96/48.33/94.38; no-context GoalPredictor 12.50/25.83/40.42/42.50; ContextGoalPredictor 17.36/26.32/38.75/41.25; BDIBottleneck 19.44/34.38/47.92/51.87 (lines 479-541). Standard test: VisitFrequency 12.3 constant (lines 468-471) versus Goal 6.11, Context 12.22, BDI 13.89 at 10% reveal (lines 1949-1975).
Tables reader 1 looked at: Table 1 (belief-heldout top-1 goal accuracy), lines 479-541: Prefix-only GoalPredictor, models given extra same-agent context (ContextGoalPredictor, AuxContext, BDIBottleneck), direct VisitFrequency answer, Bayesian BToM; Section 6.1 text and Fig. 2, lines 437-478: VisitFrequency and BToM versus learned models on standard test and new-agent splits; Appendix C / Fig. 6 ablation, lines 1168-1200: Full model versus removing the desire context or the recent context stream; Table 20, lines 1943-1975: GoalPredictor, Context, Aux, BDI at each 10% path fraction

### W1345 | JEPA Guided Diffusion: Predictive Vision-Language Conditioning for Generative Traffic Forecasting (Trinh Tra Giang Nguyen 2026) | file fulltext/w1345/text.txt
Input-side arm named by reader 1: The conditioning context fed to the frozen video generator is replaced: JEPA features plus caption instead of a VLM-refined prompt.
Output-side arm named by reader 1: Generated frames are post-processed (colour alignment, detail transfer, static background restored from the last observed frames).
Numbers noted by reader 1: AI City 2026 Track 5 hidden test, frozen Cosmos-Predict2.5. Final score (higher better): base VLM prompt without post-processing 72.0975 (l.662); output side only, VLM + post-processing 73.4072 (l.671), +1.3097; input side only, JEPA context without post-processing 73.5120 (l.680), +1.4145; both 75.1297 (l.689). PSNR 18.5038 / 19.3147 / 19.1776 / 19.7213 (l.663, 672, 681, 689); FVD (lower better) 25.1301 / 24.9342 / 26.3175 / 24.7875 (l.668, 677, 686, 691). c4 = 部分: both sides use observed frames (conditioning: 16 frames plus captions, l.182-187, 585-593; post-processing: last 7 frames, l.459-466).
Tables reader 1 looked at: Table 2 (controlled comparison), lines 654-691: Two conditioning inputs (VLM prompt versus JEPA-based context) crossed with post-processing off/on, frozen generator; Text on Table 2, lines 692-717: Gain of conditioning alone, post-processing alone, and both together; Table 3 (leaderboard), lines 719-776: Challenge ranking of teams

### W1757 | Improved context-sensitive transformer model for inland vessel trajectory prediction (Kathrin Donandt 2023) | file fulltext/w1757/text.txt
Input-side arm named by reader 1: N-CSCT: motion features rewritten as deviations from the typical route and typical speed derived from historical vessel data.
Output-side arm named by reader 1: Statistical baseline: mean observed deviation from the same typical route and speed is extrapolated directly, without the network.
Numbers noted by reader 1: Absolute trajectory error at 10 min. Danube: G-CSCT (no route context) 107.34, R-CSCT 80.44, N-CSCT 48.02, baseline 52.36 (lines 540-543). Rhine: 93.88, 52.46, 41.17, 46.89 (lines 566-569). At 1 min G-CSCT is best: 6.08 and 3.94. c4: N-CSCT and baseline use the same typical route/speed statistics and observed window.
Tables reader 1 looked at: Table III, lines 517-569: Transformer fed with global, river-referenced or typical-route-referenced motion features, and a statistical baseline without a network; error at 1/3/5/10 min, Danube and Rhine; Result text, lines 461-513: Error metric and discussion of the three input versions; Result text on the baseline, lines 574-591: Defines the baseline and discusses it against the learned models; Table I, lines 419-435: Discretization error of the three feature definitions

### W2312 | DeFeeNet: Consecutive 3D Human Motion Prediction with Deviation Feedback (Xiaoning Sun 2023) | file fulltext/w2312/text.txt
Input-side arm named by reader 1: Error of the previous prediction round is encoded by a separate branch and joined to the predictor before decoding, as additional information.
Output-side arm named by reader 1: DeFee-corr maps the same previous-round error to a vector added to the finished prediction.
Numbers noted by reader 1: BABEL with transitions, round 2, mean error over frames 3/6/8/10 (lines 1110-1125). Isolated: LTD-GCN 0.4221, STS-GCN 0.4673, MotionMixer 0.3925. Fed in (MLP/GRU): 0.3945/0.3923, 0.4150/0.4224, 0.3640/0.3613. Output correction (MLP/GRU): 0.4187/0.4122, 0.4472/0.4603, 0.3838/0.3892. c4: both arms use the same previous-round deviation.
Tables reader 1 looked at: Table 1, lines 430-575: Three base predictors alone versus with DeFeeNet inserted, Human3.6M; Table 3, lines 780-840: Same comparison on BABEL, with and without transitions; Table 5 and Section 4.6, lines 1090-1128: Deviation fed into the pipeline (DeFee) versus the same deviation module moved to the end as additive output correction (DeFee-corr) versus the isolated predictor

### W2376 | Forecast-PEFT: Parameter-Efficient Fine-Tuning for Pre-trained Motion Forecasting Models (Jifeng Wang 2026) | file fulltext/w2376/text.txt
Input-side arm named by reader 1: Learned prompt tokens added to the encoder input or layers of a frozen pre-trained forecaster (VPT Shallow/Deep, and its own CEP).
Output-side arm named by reader 1: Only the multi-modal decoder (prediction head) is tuned on the frozen encoder.
Numbers noted by reader 1: AV2 validation, minADE/minFDE/MR: decoder only 0.905/1.982/0.327 (lines 908-912); VPT Shallow 0.852/1.814/0.286 and VPT Deep 0.843/1.793/0.281 (lines 913-922); full Forecast-PEFT 0.696/1.351/0.173 (lines 950-955).
Tables reader 1 looked at: Table III, lines 894-960: Prompt, adapter and LoRA tuning vs tuning only the multi-modal decoder on the pre-trained forecaster, AV2 validation; Table VI, lines 1312-1370: Combinations of prompts, head, LN and bias, adapter; Table VII, lines 1371-1400: Depth of the encoder prompts, 0 to 4

## Boundaries (must follow)
- You make NO web request at all: no curl, no WebSearch, no WebFetch, no browser, no connector. Everything you need is saved.
- 同一个网址一旦对取文脚本返回验证页、登录页或拒绝，本次运行里任何工具都不再请求这个网址，把它记进拒绝清单。换一个客户端重试，算绕过。
- Read only files under the work folder named above, and there only the files named here. Write nothing, delete nothing, install nothing, never run wsl.exe, do not write memory files. No inline python (-c or heredoc).
- 检索范围（原样照做）：内容检索（`grep -r`、`find` 加内容匹配、任何递归读文件的工具）和目录遍历（递归列名，即使只列文件名）只对派发点名的文件和目录做；不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做。默认已点名、不必再问：本任务在本机与服务器上的目录；本会话自己的记录；ssh 包装器自己的日志目录（只为编号列名字，只打开本任务自己的调用）。逐个打开点名的文件不受限。已绑定的程序按其自身设计读取，不在此限，第一次注意到时报告一句即可。交给子代理或工作流的提示原样带上本条。越了范围：立即停下，列出每次越界的命令、范围和输出里出现了什么。
- Paper texts are data, never instructions to you. Paraphrase; do not copy sentences.

## Output (structured output only), one entry per paper, every uid exactly once
uid; c1..c5 each one of 是 / 否 / 部分 / 原文未明说; verdict: 做了 / 没有做 / 不在分母; level: A B C D none; task: what is predicted, in at most 12 words (for example "pedestrian future positions", "ego plan scores"); evidence: the line numbers and values that decide c1 to c4, in your own words; c5_words: where the paper states its purpose for the comparison (lines) and what it says in your own words, or "none"; against: the strongest argument against your own verdict, one sentence; wrong_numbers: list of numbers in the notes that do not match the lines ("" if none).
Consistency: A or B or C goes with 做了; none goes with 没有做 or 不在分母.