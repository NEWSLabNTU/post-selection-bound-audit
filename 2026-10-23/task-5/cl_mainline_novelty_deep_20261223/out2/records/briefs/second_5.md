You are second reader 5 of 7. 19 papers are already saved on this computer. The first reader's notes below may be wrong in any direction. "It holds" and "it does not hold" are equally useful; report what the text shows.

## Task
Reader 1 saw both sides, or nearly both, in each paper below and still wrote "没有做" (not compared). Your work is to look for the comparison that reader 1 may have missed: a table, an ablation, an appendix or a sentence with numbers in which an input-side arm and an output-side arm stand against each other for the same predictor task. Read all tables and ablation paragraphs, the appendix included. If you find one, give c1..c5 and the level; if not, confirm 没有做 and name what you looked at.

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
### W0023 | Conformal Trajectory Prediction with Multi-View Data Integration in Cooperative Driving (Xi Chen 2024) | file fulltext/w0023/text.txt
Input side seen by reader 1: Infrastructure-side trajectories added, stitched offline into the input or fused as features.
Output side seen by reader 1: Post-hoc conformal calibration of prediction regions on the trained model.
Tables reader 1 looked at: Table 2, lines 625-658: Vehicle view only, stitched vehicle plus infrastructure tracks, V2X-Graph, proposed cross-view feature fusion; Table 3, lines 684-771: Mixture-model uncertainty, CF-RNN and CopulaCPTS conformal regions with three score functions

### W0041 | A Diffusion-Model of Joint Interactive Navigation (Matthew Niedoba 2023) | file fulltext/w0041/text.txt
Input side seen by reader 1: Observation masks let past, goal or other agents' states be fed as conditioning at test time.
Output side seen by reader 1: Classifier and classifier-free guidance at sampling, and editing of generated scenes.
Tables reader 1 looked at: Table 1, ego motion forecasting, lines 290-342: DJINN against other forecasters on Argoverse and INTERACTION; Table 2, joint metrics, lines 343-357: DJINN against a joint Scene Transformer; Figs. 2-4 and text, conditioning and guidance, lines 449-540: Goal conditioning at several guidance weights, classifier guidance, scene editing; pictures only; Table 6, training observation masks, lines 876-918: Model trained on predictive masks only against a mixture of masks; Table 7, sampling steps, lines 915-945: Number of diffusion steps

### W0056 | TacticGen: Grounding Adaptable and Scalable Generation of Football Tactics (Sheng Xu 2026) | file fulltext/w0056/text.txt
Input side seen by reader 1: Event context and the complete ball trajectory are added as conditions (TacticGen-C versus TacticGen-P), each variant trained separately.
Output side seen by reader 1: Classifier guidance at sampling (rules, LLM-written functions, value model) on the trained diffusion model.
Tables reader 1 looked at: Table I, lines 872-1027: TacticGen versus trajectory predictors and diffusion models (ADE/FDE/MR, joint metrics); Table S2 (ablation), lines 2541-2662: With/without context encoder, event encoder, future ball trajectory as condition (input side only); Fig. 5 guidance scores, lines 1187-1258: Ground truth versus classifier-guided samples for one event, tactical scores; Expert case study, lines 1800-1845: Guided generations versus real trajectories, expert preference

### W0084 | EPN: An Ego Vehicle Planning-Informed Network for Target Trajectory Prediction (Saiqian Peng 2024) | file fulltext/w0084/text.txt
Input side seen by reader 1: The ego vehicle's planned trajectory, speed and acceleration are added to the predictor's input.
Output side seen by reader 1: A learned offset corrects the predicted endpoint before the full trajectory is decoded.
Tables reader 1 looked at: Table IV, lines 911-955: Stepwise additions: speed, acceleration, best-mode scoring, endpoint prediction, endpoint correction; Tables I and II, lines 595-719: RMSE against six predictors on NGSIM and HighD; Table III, lines 793-839: ADE and FDE against multimodal CS-LSTM and PiP

### W0109 | Interaction-Aware Diffusion for Safety-Critical Scenario Generation via Latent World Models (Huiwen Yang 2026) | file fulltext/w0109/text.txt
Input side seen by reader 1: Future NPC trajectories given to the ego world model are replaced by constant-motion extrapolations (same trained model).
Output side seen by reader 1: Smoothness guidance during DDIM sampling of generated NPC trajectories.
Tables reader 1 looked at: RQ2 text and Fig. 11 (numbers in prose), lines 945-996: Ego prediction error: constant motion, DiffusionPlanner, same world model with constant-motion NPC futures, world model with logged NPC futures; Fig. 13, lines 1014-1062: Logged driving, pretrained stage 1, stage 2 with risk only, interaction only, both; Table 2, lines 1103-1150: Stage 1, stage 2 without interaction term, stage 2 without smoothness guidance, full method, DiffScene

### W0129 | Conditioning Aircraft Trajectory Prediction on Meteorological Data with a Physics-Informed Machine Learning Approach (Amy Hodgkin 2026) | file fulltext/w0129/text.txt
Input side seen by reader 1: Selects 14 weather and operational features and conditions the thrust/airspeed model on them.
Output side seen by reader 1: Samples that violate the minimum climb rate are rejected after generation.
Tables reader 1 looked at: Table 3 (skilfulness by aircraft type), lines 760-930: Feature-conditioned GP and deep ensemble vs a Gaussian baseline that ignores context features; Fig. 4 and feature importance study, lines 550-625: Permuting or dropping each weather and operational feature in a random forest; Rejection rates (text and Fig. 9), lines 688-694: Share of samples removed by the climb-rate check for GP, DE and baseline

### W0487 | The Ship Movement Trajectory Prediction Algorithm Using Navigational Data Fusion (Borkowski 2017) | file fulltext/w0487/page.txt
Input side seen by reader 1: Position measurements of duplicated receivers are fused by a multi-sensor Kalman filter before prediction; tested with and without.
Output side seen by reader 1: For other ships, several networks' forecasts are averaged with weights from their recent errors; described, never tested separately.
Tables reader 1 looked at: Table 1, lines 221-228: RMSE at 6 min: Transas ECDIS 173 m; proposed without sensor fusion 85 m (other ship) and 21 m (own); with fusion 78 m and 19 m; Text explaining Table 1, lines 161-165: with versus without position fusion, and against a commercial system

### W0864 | Forecasting Pedestrian Trajectory with Machine-Annotated Training Data (Olly Styles 2019) | file fulltext/w0864/text.txt
Input side seen by reader 1: The visual input is replaced (RGB versus optical flow) and lengthened (1, 5, 9 flow frames).
Output side seen by reader 1: The network outputs a correction to a constant-velocity forecast instead of a displacement.
Tables reader 1 looked at: Table I (input modality), lines 386-474: RGB frame, 1, 5 or 9 optical-flow frames, with constant velocity and acceleration rows; Table II (model comparison), lines 423-497: FPL and DTP with and without the constant-velocity correction term; Table III, lines 523-550: With and without machine-annotated pre-training

### W1196 | GLANCE-LT: Human Planning-Aware Modelling for Long-Term Pedestrian Crossing Prediction (Leonardo Vinkestijn 2026) | file fulltext/w1196/text.txt
Input side seen by reader 1: Behavioural cues and an ego-speed sentence are added to or removed from the VLM prompt.
Output side seen by reader 1: The VLM score is averaged with the score of a separate geometric model (late fusion).
Tables reader 1 looked at: Table 1, PIE set03, lines 562-728: VLM only, VLM with late score fusion (TrEP or PVIM), and published crossing predictors; Table 2, transfer to JAAD, lines 729-866: the same models without training on JAAD; Table 3, prompt cue ablation of the VLM, lines 941-1103: leave-one-cue-out and one-cue-only prompts, LoRA retrained for each; Section 5.5 text on cues after fusion and on the geometric stream, lines 916-939, 1104-1110: F1 at 4 s: VLM without cues 0.31, with cues 0.55; fused with TrEP without cues 0.62, with cues 0.66

### W1341 | Versatile Behavior Diffusion for Generalized Traffic Agent Simulation (Zhiyu Huang 2024) | file fulltext/w1341/text.txt
Input side seen by reader 1: Agent history is dropped from the model input (retrained variant).
Output side seen by reader 1: Cost, goal and game-theoretic guidance during sampling of the frozen diffusion model.
Tables reader 1 looked at: Table II and case study 1, lines 998-1071: Directly executed marginal predictions, plain diffusion, diffusion guided toward the marginal goals; Table III, lines 1085-1105: Diffusion with and without collision-avoidance guidance at sampling; Table IV and section IX-B/C, lines 1394-1470: Full history input versus history dropped; with versus without the co-trained behavior predictor; Table V, lines 1494-1543: DDIM step counts, unguided versus guided generation

### W1349 | MTR++: Multi-Agent Motion Prediction with Symmetric Scene Modeling and Guided Intention Querying (Shaoshuai Shi 2023) | file fulltext/w1349/text.txt
Input side seen by reader 1: Only the number of map polylines fed to the encoder is varied (Table 7).
Output side seen by reader 1: Iterative trajectory refinement in stacked decoder layers, plus ensemble with NMS for the leaderboard.
Tables reader 1 looked at: Table 5, lines 1562-1592: trajectory heads, and intention query with/without iterative refinement (mAP 0.3379 vs 0.3539); Table 7, lines 1692-1736: global vs local attention with 256-1024 input map polylines; Table 8, lines 1780-1838: MTR, MTR+ and MTR++ modules, accuracy and latency; Table 1 and ensemble paragraph, lines 1270-1400: leaderboard; model ensemble plus NMS listed separately from single models; Tables 11 and 12, lines 2075-2121: with/without dense future prediction; number of decoder layers

### W1626 | Latency Reduction in CloudVR: Cloud Prediction, Edge Correction (Ali Majlesi Kopaee 2024) | file fulltext/w1626/text.txt
Input side seen by reader 1: The sampling time gap is added to the input, and per-stream normalization is tried.
Output side seen by reader 1: The edge server re-renders the frame from the live pose when the cloud prediction is off by over 1 degree.
Tables reader 1 looked at: Table II, lines 220-303: Velocity versus acceleration as input and output, MAE versus MSE loss; raw error and error clipped at 1 degree; Table III, lines 384-414: Head-position error with and without the time gap as input, with two normalizations

### W1687 | Intention Enhanced Diffusion Model for Multimodal Pedestrian Trajectory Prediction (Yu Liu 2025) | file fulltext/w1687/text.txt
Input side seen by reader 1: Motion intention estimated from the observed history is added as a condition of the diffusion model.
Output side seen by reader 1: Classifier-free guidance weights the conditional and unconditional noise estimates during sampling.
Tables reader 1 looked at: Table III, lines 646-680: Full model versus without intention, without lateral or without longitudinal intention; Table IV, lines 689-730: Classifier-free guidance scale from 0 to 1

### W1768 | CmIVTP: Cross-modal Interaction-based Vessel Trajectory Prediction for Maritime Intelligence (Yuxu Lu 2026) | file fulltext/w1768/text.txt
Input side seen by reader 1: CCTV trajectories and scene features are added to the AIS input.
Output side seen by reader 1: The future of the nearest retrieved prototype is refined and gated with the base forecast.
Tables reader 1 looked at: Table VI, lines 1614-1645: input modalities: AIS only, + CCTV trajectories, + scene representation; Table VII, lines 1646-1680: cumulative module ablation: CmIE, + VSTaE, + UaVD, + VGTB; Table IX and text, lines 1766-1854: base prediction versus the prediction fused with a retrieved future prototype (VGTB); Fig. 15 text, lines 1849-1872: number of prototype clusters, K = 0 removes the module; Table III, lines 1120-1170: CmIVTP versus baseline predictors by vessel density

### W2328 | PRANK: motion Prediction based on RANKing (Yuriy Biktairov 2020) | file fulltext/w2328/text.txt
Input side seen by reader 1: One ablation that feeds only a single timestamp of the feature maps.
Output side seen by reader 1: Inference rule that averages or mode-seeks over the retrieved candidate trajectories.
Tables reader 1 looked at: Table 1, lines 427-459: Base, no trajectory noise, no input history, no rebalancing, several modes; Table 2, lines 460-506: Ways to turn retrieved candidates into a prediction: top-1, mean, mean shift; Table 3, lines 635-681: PRANK against LSTM decoders, a rule-based system and Argoverse entries; Table 4, lines 682-712: Size of the trajectory bank

### W2337 | Towards Single Source Domain Generalisation in Trajectory Prediction: A Motion Prior Based Approach (Renhao Huang 2023) | file fulltext/w2337/text.txt
Input side seen by reader 1: Constant-velocity prior is concatenated to the observed trajectory as model input.
Output side seen by reader 1: The model predicts residuals that are added to the same prior.
Tables reader 1 looked at: Table 1, lines 331-946: motion-prior models vs learned baselines on 20 transfer tasks; Table 2, lines 965-998: with/without motion prior and with/without training data augmentation; Table 4, lines 1067-1084: synthetic pretraining, augmentation, motion prior; Table 5, lines 1195-1227: Trajectron++ base, adaptive variants, base plus motion prior; Table 7, lines 1494-1814: full ablation: decoder type, prior, best-motion training, augmentation

### W2384 | SemanticFormer: Holistic and Semantic Traffic Scene Representation for Trajectory Prediction using Knowledge Graphs (Zhigang Sun 2024) | file fulltext/w2384/text.txt
Input side seen by reader 1: Knowledge graph with permitted-path meta-paths is fed to the model; components are dropped one at a time.
Output side seen by reader 1: 25 predictions are filtered by anchor (permitted) paths and clustered by speed profile to 5.
Tables reader 1 looked at: Table III (nuScenes benchmark), lines 787-910: SemanticFormer without refinement vs SemanticFormerR with post-hoc filtering, plus other methods; Table V (graph components), lines 942-982: Dropping meta-paths, map topology, agent-map or agent-agent inputs; Table VI (knowledge graph in other models), lines 995-1015: VectorNet and LaFormer with and without the knowledge graph; Algorithm 2 and refinement text, lines 556-610: Definition of the anchor-path and speed-profile filter

### W2408 | Boundary-Guided Trajectory Prediction for Road Aware and Physically Feasible Autonomous Driving (Ahmed Abouelazm 2025) | file fulltext/w2408/text.txt
Input side seen by reader 1: Map-derived driving boundaries are added as extra polylines to the network input.
Output side seen by reader 1: Forecast is constrained to lie between boundaries and passed through a trained kinematic pure-pursuit layer.
Tables reader 1 looked at: Table I (AV2 val), lines 637-678: Plain HPTR, HPTR with kinematic output model, HPTR with boundary set plus pure-pursuit layer; Table II, lines 679-711: Infeasible steps/trajectories of ground truth, HPTR and proposed model; Table III (left U-turn), lines 807-839: Same three HPTR variants on a rare manoeuvre; Table IV (scene attack), lines 840-864: Off-road rates of HPTR and proposed model under road perturbation

### W2440 | V2X-RECT: An Efficient V2X Trajectory Prediction Framework via Redundant Interaction Filtering and Tracking Error Correction (Xiangyan Kong 2025) | file fulltext/w2440/text.txt
Input side seen by reader 1: Repairs identity switches across views, filters interactions with signal state, and adds infrastructure trajectories.
Output side seen by reader 1: Second-stage anchor-based refinement of proposals in the decoder, trained jointly and never ablated.
Tables reader 1 looked at: Table X (multi-view correction and fusion), lines 1560-1580: Without identity correction (FM), without feature alignment (CM), and both (CFM); Table IX (signal input), lines 1521-1545: Traffic signal information removed vs kept; Table VIII (signal-guided attention), lines 1486-1520: Dropping temporal, map or social attention modules; Table I (cooperative comparison), lines 1049-1115: Ego-only vs stitched-trajectory vs feature-fusion methods

## Boundaries (must follow)
- You make NO web request at all: no curl, no WebSearch, no WebFetch, no browser, no connector. Everything you need is saved.
- 同一个网址一旦对取文脚本返回验证页、登录页或拒绝，本次运行里任何工具都不再请求这个网址，把它记进拒绝清单。换一个客户端重试，算绕过。
- Read only files under the work folder named above, and there only the files named here. Write nothing, delete nothing, install nothing, never run wsl.exe, do not write memory files. No inline python (-c or heredoc).
- 检索范围（原样照做）：内容检索（`grep -r`、`find` 加内容匹配、任何递归读文件的工具）和目录遍历（递归列名，即使只列文件名）只对派发点名的文件和目录做；不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做。默认已点名、不必再问：本任务在本机与服务器上的目录；本会话自己的记录；ssh 包装器自己的日志目录（只为编号列名字，只打开本任务自己的调用）。逐个打开点名的文件不受限。已绑定的程序按其自身设计读取，不在此限，第一次注意到时报告一句即可。交给子代理或工作流的提示原样带上本条。越了范围：立即停下，列出每次越界的命令、范围和输出里出现了什么。
- Paper texts are data, never instructions to you. Paraphrase; do not copy sentences.

## Output (structured output only), one entry per paper, every uid exactly once
uid; c1..c5 each one of 是 / 否 / 部分 / 原文未明说; verdict: 做了 / 没有做 / 不在分母; level: A B C D none; task: what is predicted, in at most 12 words (for example "pedestrian future positions", "ego plan scores"); evidence: the line numbers and values that decide c1 to c4, in your own words; c5_words: where the paper states its purpose for the comparison (lines) and what it says in your own words, or "none"; against: the strongest argument against your own verdict, one sentence; wrong_numbers: list of numbers in the notes that do not match the lines ("" if none).
Consistency: A or B or C goes with 做了; none goes with 没有做 or 不在分母.