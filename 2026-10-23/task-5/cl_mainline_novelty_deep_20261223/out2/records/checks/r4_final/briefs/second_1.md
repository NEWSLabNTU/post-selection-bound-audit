You are second reader 1 of 7. 9 papers are already saved on this computer. The first reader's notes below may be wrong in any direction. "It holds" and "it does not hold" are equally useful; report what the text shows.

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
### W0043 | Evaluating Pedestrian Trajectory Prediction Methods with Respect to Autonomous Driving (Nico Uhlemann 2024) | file fulltext/w0043/text.txt
Input-side arm named by reader 1: Observed history is cut to one or two timesteps in already trained predictors, with no retraining between evaluation steps (line 442).
Output-side arm named by reader 1: Constant velocity extrapolation from the last timestep, which does not pass through any learned predictor.
Numbers noted by reader 1: ETH/UCY average ADE/FDE in m, K=1. N=1: SGAN 0.757/1.591, Y-Net 3.757/6.777, Trajectron++ 0.566/1.202, Social-Implicit 1.110/2.074, AgentFormer 1.941/3.661; N=2: Trajectron++ 0.559/1.197 (lines 1460-1470, 1527-1537). N=8: Trajectron++ 0.555/1.162, SGAN 0.774/1.642 (lines 1300-1310, 1373-1383). CVM 0.520/1.141 (lines 1311, 1384).
Tables reader 1 looked at: Fig. 2 and Table II, lines 500-592: Five predictors with K=1 and K=20 samples versus a constant velocity model (CVM); Table II (appendix), lines 1217-1384: Per-scene ADE/FDE, full history N=8, K=20 and K=1, plus CVM; Fig. 3 and Table III (appendix), lines 1385-1537: Same predictors with history cut to N=1 or N=2 at test time; CVM drawn as dashed line in Fig. 3 (lines 538-630)

### W0483 | Incorporating Navigation Context into Inland Vessel Trajectory Prediction: A Gaussian Mixture Model and Transformer Approach (Kathrin Donandt 2024) | file fulltext/w0483/text.txt
Input-side arm named by reader 1: Density vectors from location- and discharge-specific mixture models are added to the transformer's input.
Output-side arm named by reader 1: The GMM baseline answers without the network, holding the last offset from the nearest density peak constant.
Numbers noted by reader 1: ADE/FDE over 5 min (Euclidean distance, m in Fig. 4). Density vectors as transformer input: GMM-Trans 15.14/23.79 (lines 684-686), GMM-Trans-GRU 14.54/22.88 (lines 690-692). Same mixture models used directly, GMM-Baseline: 29.71/48.30 (lines 678-680). Transformer without them: 18.03/29.34 (lines 681-683). Parallel pair with the typical route: N-CSCT 18.67/30.10 (lines 672-674) versus TP-Baseline 29.25/43.23 (lines 675-677).
Tables reader 1 looked at: Table II, lines 662-692: Kinematic extrapolation, typical-route and GMM baselines without a network, N-CSCT, and the transformer without and with GMM features; Section V.A and V.B (definitions of the arms), lines 734-815: How the GMM baseline uses the same density vectors directly, and which inputs each transformer variant receives

### W1084 | Generative Aircraft Trajectory Prediction with Flow Matching Conditioned on Air Traffic Control Transcription (Alex Zongo 2026) | file fulltext/w1084/text.txt
Input-side arm named by reader 1: The ATC instruction (label or inferred representation) is added as a conditioning input to the learned trajectory predictor.
Output-side arm named by reader 1: The same instruction label is turned directly into a trajectory by a hand-set kinematic rule that bypasses the predictor.
Numbers noted by reader 1: Synthetic test set, own-aircraft maneuver instructions, 60 s, ADE/FDE in m (Table 3): ADS-B only 435/1,166 (1195-1203); label fed to CTP 215/545 (1205-1213); same label + kinematic rule 399/940 (1214-1223; text 1303-1307). Inferred instruction + CTP 238/604. Arms described at 1062-1071.
Tables reader 1 looked at: Table 3 (synthetic test set) and its text, lines 1131-1309: ADS-B only, transcript-conditioned flow, SBM + CTP, semantic label + CTP, and the same semantic label executed by a fixed kinematic rule without the learned predictor; Table 2 and Section V.E, description of the arms, lines 977-1071: which arms are retrained and what each receives; the kinematic rule gets the same label plus the current motion state; Table 4, lines 1322-1380: most probable instruction versus sampled instructions, same frozen CTP; Table 6, lines 1804-1850: input and representation ablations of the SBM and the CTP; Table 7, recorded ATC speech, lines 1939-1995: ADS-B only versus SBM + CTP; no kinematic-rule arm here; Table 11, Appendix H, lines 3688-3730: recipient identification variants, including routing to the ADS-B-only predictor

### W1250 | Spatially Conditioned Trajectory Diffusion (Yefim Nudelman 2026) | file fulltext/w1250/text.txt
Input-side arm named by reader 1: The occupancy map is encoded into spatial tokens and fed to the trajectory denoiser through cross-attention, with no obstacle guidance.
Output-side arm named by reader 1: MPD/MMD keep a denoiser without map input and use the same map only through SDF obstacle-cost guidance during sampling plus post-sampling smoothing.
Numbers noted by reader 1: Single-agent success on 15,000 tasks, 500 unseen maps, input side (SCTD) versus output side (MPD): overall @1 90.5 vs 82.3, @64 99.2 vs 89.4; hard-detour @1 72.7 vs 33.8, @64 97.7 vs 52.1 (lines 644-667). Smoothness 17.8 vs 125.6 degrees, equal path length 1.255 (lines 668-690). Multi-robot, 6 robots: 90.3 vs 50.1 for MMD (lines 829-850).
Tables reader 1 looked at: Table 1, lines 618-667: SCTD (map as denoiser input, raw output) versus MPD (map-free prior, map used for sampling guidance plus smoothing); Table 2, lines 668-697: Path length and smoothness of SCTD, MPD and an A* planner; Table 3, lines 698-756: Spatial map tokens versus global map embedding, frozen or fine-tuned (input side only); Table 4, lines 786-828: SCTD versus MPD on added-obstacle scenes; Table 5, lines 829-895: Multi-robot team success of SCTD, MMD (keeps obstacle guidance) and SMD; Table 8, lines 1305-1420: All Conveyor and Highways scenes, MPD versus SCTD

### W1500 | R2-Diff: Denoising by diffusion as a refinement of retrieved motion for image-based motion prediction (Takeru Oba 2023) | file fulltext/w1500/text.txt
Input-side arm named by reader 1: The motion retrieved by image similarity is noised and given to the diffusion predictor as its starting sample.
Output-side arm named by reader 1: The same retrieved motion is executed directly as the answer, without the predictor.
Numbers noted by reader 1: Average success rate over 16 manipulation tasks (%). Retrieved motion given to R2-Diff: 62.9 (lines 944-946, 1938-1940). Same STE-retrieved motion executed directly: 58.5 (lines 1927-1929, 1231-1232, 1655-1656). Oracle retrieval: 70.4 through the model versus 60.6 direct (lines 1905-1918). No retrieval: basic diffusion 54.4 (lines 911-913), R2-Diff from a random start 21.6 (lines 933-935).
Tables reader 1 looked at: Table 2, lines 896-1008: Denoising started from a random sample versus from the retrieved motion, for basic diffusion and R2-Diff; Table 5, lines 1210-1428: Retrieved motions executed directly without the model, for several retrieval methods; Table 6, lines 1506-1644: Oracle-retrieved motion without refinement versus refined by basic diffusion, DMO or R2-Diff; Table 7, lines 1645-1768: Number of noise steps on the retrieved motion; n = 0 equals direct execution; Table 9, lines 1893-2003: The same retrieved motion before and after passing through R2-Diff, for oracle and STE retrieval

### W1825 | Plans Are Not Executions: Adapting Frozen World-Model Planners to Controller-Induced Execution Shift (Danqi Zhao 2026) | file fulltext/w1825/text.txt
Input-side arm named by reader 1: Replace the planned trajectory fed to the frozen world model by its predicted (or exact) controller execution.
Output-side arm named by reader 1: Keep the planned trajectory; correct the frozen model's predicted ego latent, or only calibrate candidate scores, from controller support pairs.
Numbers noted by reader 1: NAVSIM PDMS, mean of ten unseen controllers, full set / low-score subset. Frozen: 87.976 / 32.038 (865-867). Input side, predicted execution substituted: 88.024 / 36.528 (870-872). Output side: ExecutionBridge 88.589 / 46.128 (875-877, 1132-1133); score calibration 88.184 / 40.327 (1116-1121). Fig. 7 selection quality: frozen 24.11, predicted execution 29.48, exact execution 35.33, bridge 40.68 (1045-1048). c2, c4: same frozen planner, world model, reward head and candidate set (824-827). c5: lines 140-145, 1088-1090 and 1166-1168.
Tables reader 1 looked at: Table II, ten unseen controllers, lines 854-878: Frozen planner; predicted execution put in place of the planned trajectory at the input; latent rollout correction with input unchanged; Table III, adaptation target, lines 1097-1133: Frozen planner, latent adapter without controller information, score calibration, residual-conditioned variant, full method; Fig. 7 and section V.C, lines 1003-1090: Predicted and exact execution as substituted input against the bridge: ranking and selection quality; Table I, standard NAVSIM, lines 656-820: Three frozen world-model planners with and without the bridge

### W2369 | Online Trajectory Prediction for Metropolitan Scale Mobility Digital Twin (Zipei Fan 2022) | file fulltext/w2369/text.txt
Input-side arm named by reader 1: A crowd context pooled from all current users' trajectories (or a day-of-week label) is added to the predictor's input.
Output-side arm named by reader 1: Baseline: 14 single-day pre-trained predictors fused afterwards by an adaptive gating function that follows the crowd trend.
Numbers noted by reader 1: Cross entropy, lower is better, cluster-level prediction on DiDi Chengdu (Table 3, lines 1119-1132): GRU without extra input 0.5619; input side: day-of-week 0.5630, crowd context max 0.5459, mean 0.5450, full model 0.5447; output-side gated ensemble of predictors 0.5830.
Tables reader 1 looked at: Table 3 (appendix A.2), lines 1119-1132: Cluster-level predictor: GRU, day-of-week input, gated ensemble of pre-trained predictors, crowd-context input (max, mean, full); Fig. 8 and Section 4.2, lines 624-660: Same six variants on the Tokyo data (figure; only relative statements in the text); Table 1, lines 756-886: Aggregated fine-grained prediction against GRU, ARIMA and Prophet

### W2424 | Target-Guided Trajectory Generation for Controllable Traffic Scenarios (Jacob Bredin 2025) | file fulltext/w2424/text.txt
Input-side arm named by reader 1: The target point is encoded and fed into the diffusion trajectory model as an extra input (called CFG guidance).
Output-side arm named by reader 1: Input unchanged: gradient guidance toward the same target during denoising (VBD guidance), plus post-hoc trajectory optimisation toward the target.
Numbers noted by reader 1: WOMD validation, 250 scenarios, replan 10, same agents and targets for all arms. Same CFG Local weights: VBD guidance (10 iterations) min distance median 1.15 / mean 12.8 m, final distance mean 13.7 m (lines 2250-2256); CFG guidance min distance median 1.19 / mean 9.91 m, final distance mean 13.4 m (lines 2362-2368). Table 5.7.2, best model per method: VBD guidance min distance mean 12.8, final 13.7; CFG guidance 8.31 and 11.4; both combined 0.877 and 1.49 (lines 4490-4586). With trajectory optimisation: VBD guidance 6.48, CFG guidance 0.332 min distance mean (lines 4774-4846).
Tables reader 1 looked at: Table 5.7.2 (5.7 Guidance Methods), lines 4490-4586: VBD sampling guidance (1 or 10 iterations) vs CFG target conditioning vs both combined, distance to target; Table 5.3.3 and Table 5.3.5, lines 2210-2376: Same CFG and CFG Local weights with VBD guidance only vs CFG guidance only; Table 5.8.2 (5.8 Trajectory Optimization), lines 4744-4846: The same guidance arms after post-hoc trajectory optimisation toward the target; Table 5.2.1 runtime, lines 1985-2055: Runtime of no guidance, VBD guidance, CFG guidance, trajectory optimisation

### RETRO | RetroMotion (Royden Wagner, arXiv 2505.20414) | file fulltext/n_retromotion/text.txt
Arms to judge: the same directional instruction or trajectory edit applied (i) by changing the marginal trajectories that are re-encoded inside the fixed model and (ii) used directly as the answer without passing the model again (Table 4); also Table 1 (joint decoding against taking the marginal trajectories directly as joint) and Table 3. Find the tables yourself (grep -n "TABLE\|Table" FILE).

## Boundaries (must follow)
- You make NO web request at all: no curl, no WebSearch, no WebFetch, no browser, no connector. Everything you need is saved.
- 同一个网址一旦对取文脚本返回验证页、登录页或拒绝，本次运行里任何工具都不再请求这个网址，把它记进拒绝清单。换一个客户端重试，算绕过。
- Read only files under the work folder named above, and there only the files named here. Write nothing, delete nothing, install nothing, never run wsl.exe, do not write memory files. No inline python (-c or heredoc).
- 检索范围（原样照做）：内容检索（`grep -r`、`find` 加内容匹配、任何递归读文件的工具）和目录遍历（递归列名，即使只列文件名）只对派发点名的文件和目录做；不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做。默认已点名、不必再问：本任务在本机与服务器上的目录；本会话自己的记录；ssh 包装器自己的日志目录（只为编号列名字，只打开本任务自己的调用）。逐个打开点名的文件不受限。已绑定的程序按其自身设计读取，不在此限，第一次注意到时报告一句即可。交给子代理或工作流的提示原样带上本条。越了范围：立即停下，列出每次越界的命令、范围和输出里出现了什么。
- Paper texts are data, never instructions to you. Paraphrase; do not copy sentences.

## Output (structured output only), one entry per paper, every uid exactly once
uid; c1..c5 each one of 是 / 否 / 部分 / 原文未明说; verdict: 做了 / 没有做 / 不在分母; level: A B C D none; task: what is predicted, in at most 12 words (for example "pedestrian future positions", "ego plan scores"); evidence: the line numbers and values that decide c1 to c4, in your own words; c5_words: where the paper states its purpose for the comparison (lines) and what it says in your own words, or "none"; against: the strongest argument against your own verdict, one sentence; wrong_numbers: list of numbers in the notes that do not match the lines ("" if none).
Consistency: A or B or C goes with 做了; none goes with 没有做 or 不在分母.