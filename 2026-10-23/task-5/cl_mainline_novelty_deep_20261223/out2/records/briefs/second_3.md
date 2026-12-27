You are second reader 3 of 7. 7 papers are already saved on this computer. The first reader's notes below may be wrong in any direction. "It holds" and "it does not hold" are equally useful; report what the text shows.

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
### W0231 | Pedestrian Trajectory Prediction Using Dynamics-based Deep Learning (Honghui Wang 2024) | file fulltext/w0231/text.txt
Input-side arm named by reader 1: Goal shift: the trajectory fed to the Transformer is re-expressed relative to an endpoint estimated from similar training trajectories.
Output-side arm named by reader 1: The same estimated endpoint is the attractor of a stable dynamical system that generates the output velocities.
Numbers noted by reader 1: Average ADE/FDE on ETH/UCY, best of 20 (Table II, lines 651-683): STAR alone 0.26/0.53; input goal shift only 0.25/0.51; output dynamical system only 0.21/0.40; both 0.20/0.39.
Tables reader 1 looked at: Table II (text 699-715), lines 638-683: STAR alone, with the dynamical system, with goal shift of the input, with both; Table I, lines 482-570: Ten published predictors against the full framework

### W0995 | Mix&Fix-Net: A Dual-Stage Trajectory Prediction Model for AIS and Vision-Derived Vessel Data (Md Mahmuddun Nabi Murad 2026) | file fulltext/w0995/text.txt
Input-side arm named by reader 1: Zero-padding of the input, instance normalisation of the input, and choice of input feature channels.
Output-side arm named by reader 1: Residual Trajectory Adjuster that predicts the error of the coarse forecast and adds it.
Numbers noted by reader 1: VVR, split setting-2, Table C.12 (MSE/MAE/FDE): full 3.86E-06/1.45E-03/1.64E-03 (1987-1990); without residual adjuster 4.41E-06/1.52E-03/1.75E-03 (2000-2003); without input padding 1.19E-05/2.89E-03/3.74E-03 (2065-2068); input normalisation switched on 1.28E-05/2.42E-03/3.25E-03 (2039-2042). Table C.11 MSE for 2/7/9 input features: 2.16E-05/4.63E-06/3.86E-06 (1891-1893).
Tables reader 1 looked at: Table 7, lines 1296-1417: Eight ablation cases, relative change: no residual adjuster, input normalisation on, no input padding, other head, others; Table C.12, lines 1963-2083: Absolute values of the same eight ablation cases; Table C.11, lines 1883-1915: Input feature sets with 2, 7 and 9 channels on VVR; Tables 3 and 4, lines 619-930: Full model against WPMixer, P_sLSTM, PatchTST, Dlinear, FusionRNN

### W1244 | Learned versus Kinematic Trajectory Prediction under Reduced Observation Frequency (Nukhbala Gadzhiev 2026) | file fulltext/w1244/text.txt
Input-side arm named by reader 1: Sparse history is restored to a 10 Hz grid (linear interpolation or zero-order hold) before entering the unchanged 10 Hz network.
Output-side arm named by reader 1: Constant velocity or acceleration answers directly from the same sparse history, bypassing the network.
Numbers noted by reader 1: Argoverse 2, 24,984 test scenarios, ADE in m at 5/2/1 Hz. Unchanged 10 Hz model: linear interpolation 3.12/3.47/4.18 (lines 401-405), zero-order hold 7.44/14.89/15.12, naive input 17.26/34.02/38.19 (lines 536-544). CV without the network: 4.47/4.71/5.09 (lines 386-390). The text states that hold and naive input are all worse than CV (line 542).
Tables reader 1 looked at: Table 1, lines 377-445: CV, CA, frequency-specific RNN, and the unchanged 10 Hz RNN fed interpolated history, at 10, 5, 2 and 1 Hz; Table 2 and hypotheses text, lines 455-535: RNN advantage over kinematic models; extra error of the 10 Hz model with interpolation; Section 3.3, lines 536-547: Zero-order hold, naive input and linear interpolation into the 10 Hz model, read against CV

### W1494 | ExMR: Extremity Motion Refinement for Monocular Human Motion Capture (Tom Wehrbein 2026) | file fulltext/w1494/text.txt
Input-side arm named by reader 1: Specialist hand features (HaMeR) or foot keypoints are fused into the input of the temporal motion estimator (early-fusion baselines).
Output-side arm named by reader 1: Residual refiners (HandMR, FootMR) correct the estimator's rotations from the same evidence; a copy-paste arm overwrites output rotations with HaMeR's.
Numbers noted by reader 1: Hand PVE in mm, ARCTIC / MOYO / RICH (Table II, lines 1211-1302): early fusion only 16.4 / 39.9 / 25.4; ExMR (early fusion plus output refinement) 14.7 / 26.5 / 21.9; ExMR with HaMeR copy-paste on the output 26.5 / 40.6 / 37.6. MOYO ankle error AJAE in degrees (Table VI, lines 1798-1832): GVHMR 37.3; foot keypoints at input 29.6, plus FootMR refinement 25.9 (conference setting); 25.3 versus 20.4 (revised setting).
Tables reader 1 looked at: Table II, lines 1184-1302: HaMeR hand evidence by early fusion only (plus deeper and wider variants), early fusion plus residual refiner (ExMR), and direct copy-paste of HaMeR rotations onto the output; lower block swaps the evidence type; Table III, lines 1432-1485: Temporal accuracy of per-frame methods, copy-paste onto the output, early-fusion baseline and ExMR; Table VI, lines 1732-1840: Foot error: GVHMR, GVHMR23j (foot keypoints added to the estimator input), FootMR (same keypoints also used to refine the output); Table IV and Table S4, lines 1564-1625: Which initial joint rotations the hand refiner receives, residual versus direct prediction

### W1774 | Short-term Inland Vessel Trajectory Prediction with Encoder-Decoder Models (Kathrin Donandt 2022) | file fulltext/w1774/text.txt
Input-side arm named by reader 1: River curvature ahead of the vessel is added as the first decoder input, against a context-free variant.
Output-side arm named by reader 1: Average-velocity models move the vessel along the river axis using observed or location-specific speeds, bypassing the network.
Numbers noted by reader 1: Mean Euclidean error after 15 min (n=10, m=15, Danube): no-model AVGDataObs 148.57 m (line 394); with curvature input LSTM 120.61 m (line 398) and transformer 129.14 m (line 402). Context-free networks only in Fig. 5: worse than the average-velocity models beyond 7 min (transformer) and 6 min (LSTM) (lines 454-458).
Tables reader 1 looked at: Table I, lines 389-405: average-velocity model without a network vs LSTM and transformer with river-curvature input; Fig. 5 (text in Sec. V-E and V-F), lines 416-462: networks with/without curvature context and average-velocity models along the river axis; Fig. 6, lines 436-468: observation and prediction lengths; Table II, lines 483-515: proposed models vs a multi-task encoder-decoder from another dataset

### W2364 | Where are you heading? Dynamic Trajectory Prediction with Expert Goal Examples (He Zhao 2021) | file fulltext/w2364/text.txt
Input-side arm named by reader 1: Goal positions retrieved from training trajectories are subtracted from the observed track before it enters the predictor.
Output-side arm named by reader 1: The predictor is skipped and the future of the best matched stored trajectory is copied as the answer.
Numbers noted by reader 1: ADE/FDE. ETH-UCY average: retrieved goal fed in 0.17/0.33 (line 702); retrieval only 1.34/1.81 (973-975); predictor without goal 0.35/0.65 (968-970). SDD, pixels: retrieved goal fed in 7.69/14.38 (804, 813); retrieval only 32.35/46.46 (973-977); predictor without goal 16.35/20.65 (968-972). Also on SDD: retrieved goal itself taken as endpoint, FDE 14.38, versus predictor-generated endpoint given that goal, 9.03 (773-782, 813-814). c4: both arms use the same expert repository and the same observed track.
Tables reader 1 looked at: Table 4, predictor without goal and retrieval only, lines 961-979: no retrieved goal versus directly copying the future of the best matched stored trajectory; text sets both against the full method; Tables 1-2, full method, lines 696-704, 787-816: retrieved goal used in the predictor input versus published methods; also Ours versus Ours-F; Table 3, goal search and goal use, lines 817-853: matching functions and ways of feeding the goal (shift, concatenation, residual); Table 5, sample split and PECNet insertion, lines 980-1010: number of goals versus samples; retrieved goals put into the pretrained PECNet predictor; Section 3.5 text explaining Table 4, lines 898-905: states that the full approach is much better than retrieval without the predictor

### W2402 | DriveTTO: Understanding Search and Selection in Test-Time Trajectory Optimization for End-to-End Driving (Xinyao Rao 2026) | file fulltext/w2402/text.txt
Input-side arm named by reader 1: The fixed-straight navigation command fed to the frozen planners is replaced by the observed command.
Output-side arm named by reader 1: Test-time search, refinement, fusion and re-ranking of the frozen planner's trajectories.
Numbers noted by reader 1: HUGSIM, 345 scenarios, RC/HD-Score (Table S7, 2239-2303): DrivoR 48.2/34.0; output search 52.5/38.1; output-ranking variants 51.6/37.3 and 51.2/36.5; same base with observed command as input 54.5/40.1.
Tables reader 1 looked at: Table S7 and Section B.5 (HUGSIM adapter and input ablations), lines 2223-2303: native DrivoR, base DriveTTO (output search), and three independent changes to the base, one of which changes only the navigation-command input; Table 1, lines 465-660: native, + ToAD, + DriveTTO-S on six frozen planners (output side only); Section 4.4, Figs. 3-4, lines 945-1216: search variants, CEM budgets, reranking, stage removal; Tables 6-7, lines 1219-1325: pool expansion and single versus joint scorer; Table 9, lines 1436-1475: recovered and new zero-score plans by acceptance timing

## Boundaries (must follow)
- You make NO web request at all: no curl, no WebSearch, no WebFetch, no browser, no connector. Everything you need is saved.
- 同一个网址一旦对取文脚本返回验证页、登录页或拒绝，本次运行里任何工具都不再请求这个网址，把它记进拒绝清单。换一个客户端重试，算绕过。
- Read only files under the work folder named above, and there only the files named here. Write nothing, delete nothing, install nothing, never run wsl.exe, do not write memory files. No inline python (-c or heredoc).
- 检索范围（原样照做）：内容检索（`grep -r`、`find` 加内容匹配、任何递归读文件的工具）和目录遍历（递归列名，即使只列文件名）只对派发点名的文件和目录做；不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做。默认已点名、不必再问：本任务在本机与服务器上的目录；本会话自己的记录；ssh 包装器自己的日志目录（只为编号列名字，只打开本任务自己的调用）。逐个打开点名的文件不受限。已绑定的程序按其自身设计读取，不在此限，第一次注意到时报告一句即可。交给子代理或工作流的提示原样带上本条。越了范围：立即停下，列出每次越界的命令、范围和输出里出现了什么。
- Paper texts are data, never instructions to you. Paraphrase; do not copy sentences.

## Output (structured output only), one entry per paper, every uid exactly once
uid; c1..c5 each one of 是 / 否 / 部分 / 原文未明说; verdict: 做了 / 没有做 / 不在分母; level: A B C D none; task: what is predicted, in at most 12 words (for example "pedestrian future positions", "ego plan scores"); evidence: the line numbers and values that decide c1 to c4, in your own words; c5_words: where the paper states its purpose for the comparison (lines) and what it says in your own words, or "none"; against: the strongest argument against your own verdict, one sentence; wrong_numbers: list of numbers in the notes that do not match the lines ("" if none).
Consistency: A or B or C goes with 做了; none goes with 没有做 or 不在分母.