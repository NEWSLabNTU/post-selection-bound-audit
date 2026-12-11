# Mechanism literature cards

CL270 · Search cutoff 18 November 2026 · 35 primary-source cards

The claim IDs refer to the mechanism brief. The overlap rating is per claim. **PARTIAL** means the paper measures a component or a close counterpart. **ADJACENT** means its evidence informs interpretation, but a material change in task, baseline or quantity prevents a direct comparison. **ESTABLISHES** is reserved for the full claim. CL270’s numbers are supplied by the authors. M12 is the one revisit of the CL112 audit.

## M01 · Back to square one: probabilistic trajectory forecasting without bells and whistles

Ehsan Pajouheshgar and Christoph H. Lampert. Workshop on Modeling and Decision-Making in the Spatiotemporal Domain, NeurIPS 2018.

> scores at least as good as all other methods, despite not even making use of the reference image

**Comparison and result.** On Stanford Drone, ten extrapolations vary heading or speed from the observed track, including a stop option. Against DESIRE, LSTM-BMS and the authors’ STCNN, this simple menu has the lowest reported top-10% oracle error at each of 1–4 seconds. At 4 seconds the table gives 4.5 against 4.6 for STCNN and LSTM-BMS. This control still uses each target’s own history.

**Overlap.** C1 PARTIAL · C6 PARTIAL.

**What remains different.** A deliberately simple set can match a learned model under oracle scoring. CL270 holds the set and baseline fixed and substitutes a matched scene’s future. The paper reports oracle error levels, whereas CL270 measures the fraction of improvement over the baseline that survives substitution.

[Primary source · Table 1 and accompanying text](https://arxiv.org/pdf/1812.02984)

## M02 · Evaluation of Trajectory Distribution Predictions with Energy Score

Novin Shahroudi, Mihkel Lepson and Meelis Kull. ICML 2024.

> a suboptimal prediction may get the same or lower error than the Bayes-optimal predictor

**Comparison and result.** In one-dimensional Gaussian and Gaussian-mixture examples, compare draws from the true distribution with draws from a misspecified forecast. Expected minimum displacement error can rank the misspecified forecast first. The authors evaluate Minimum of N as a scoring rule and propose energy scores.

**Overlap.** C1 PARTIAL.

**What remains different.** This establishes a limitation for assessing distributions. The decision-time value of a discrete swap policy and the fraction of its oracle improvement retained under a matched alternative outcome are different quantities.

[Primary source · Fig. 1 and §1](https://proceedings.mlr.press/v235/shahroudi24a.html) · [Proceedings PDF](https://raw.githubusercontent.com/mlresearch/v235/main/assets/shahroudi24a/shahroudi24a.pdf)

## M03 · Analyzing the Variety Loss in the Context of Probabilistic Trajectory Prediction

Luca Anthony Thiede and Pratik Prabhanjan Brahma. ICCV 2019.

> the MoN loss does not lead to the ground truth probability density function, but approximately to its square root instead

**Comparison and result.** The authors derive the density favored by their Minimum-over-N training objective under their assumptions. In a synthetic density experiment they compare a learned generator with the generating density and its transformed counterpart using Jensen–Shannon divergence. They also assess density correction by held-out log likelihood.

**Overlap.** C1 ADJACENT.

**What remains different.** This concerns optimization of the sampling distribution and the effect of dilation. CL270 freezes the predictor and changes the outcome used to evaluate an existing finite set.

[Primary source · abstract, toy-density experiment in Table 1](https://arxiv.org/abs/1907.10178) · [Table 1](https://arxiv.org/pdf/1907.10178)

## M04 · Using permutations to assess confounding in machine learning applications for digital health

Elias Chaibub Neto, Abhishek Pratap, Thanneer M. Perumal, Meghasyam Tummalacherla, Brian M. Bot, Lara Mangravite and Larsson Omberg. Machine Learning for Health Workshop, NeurIPS 2018.

> shuffle the response data within the levels of a categorical/ordinal confounder

**Comparison and result.** In a Parkinson’s mobile-health study, the restricted null shuffles responses within confounder strata, preserving predictive association due to the stratifier. It compares the resulting performance distribution with unrestricted permutation and the observed performance. Algorithm 1 fits the learner on permuted training responses and evaluates held-out predictions. AUC is one example metric.

**Overlap.** C1 PARTIAL · C6 PARTIAL.

**What remains different.** Within-stratum outcome randomization has clear precedent. CL270 reuses frozen action outputs and asks how much improvement over the unedited predictor survives when the scored future belongs to another matched scene. Its ratio is descriptive and has a different interpretation from a permutation p-value.

[Primary source · §2, Algorithms 1–2](https://arxiv.org/pdf/1811.11920)

## M05 · What the Constant Velocity Model Can Teach Us About Pedestrian Motion Prediction

Christoph Schöller, Vincent Aravantinos, Florian Lay and Alois Knoll. IEEE Robotics and Automation Letters, 2020.

> a simple Constant Velocity Model can outperform even state-of-the-art neural models

**Comparison and result.** On five ETH/UCY pedestrian scenes, compare deterministic and sampled constant-velocity forecasts against neural predictors including Social GAN and SoPhie, using ADE and FDE. The sampled comparison gives the stochastic baselines the same best-of-20 opportunity. A kinematic baseline can be competitive under this protocol.

**Overlap.** C2 PARTIAL · C1 ADJACENT.

**What remains different.** The comparison uses unsigned displacement errors for pedestrians. CL270 compares signed along-track errors within ego-speed strata for a learned Top-1 forecast and constant velocity, including train-split estimates and the gain from a fitted offset.

[Primary source · abstract and comparative experiments](https://arxiv.org/abs/1903.07933) · [Full text](https://arxiv.org/pdf/1903.07933)

## M06 · Pedestrian motion prediction evaluation for urban autonomous driving

Dmytro Zabolotnii, Yar Muhammad and Naveed Muhammad. IEEE ROBIO 2025, proceedings published 2026. Experimental text checked in the 2024 arXiv version.

> Given $k=1$, none of the models outperform the Constant Velocity Model

**Comparison and result.** In recorded Tartu urban driving, compare a constant-velocity pedestrian predictor with pretrained PECNet, SGNet, GATraj and MUSE-VAE in Autoware Mini. The authors vary candidate count and evaluate dynamic ADE/FDE across repeated forecasts of each pedestrian. Their one-candidate result favors the kinematic baseline, while best-of-K scores benefit from larger K. They explicitly cite Schöller et al.

**Overlap.** C1 PARTIAL · C2 PARTIAL.

**What remains different.** The study transfers models trained on pedestrian benchmarks. It reports neither signed error by ego speed nor a comparison of calibration tables across training and evaluation splits.

[Primary source · §III-A, Table II](https://arxiv.org/html/2410.16864v1) · [Publication record](https://researchprofiles.herts.ac.uk/en/publications/pedestrian-motion-prediction-evaluation-for-urban-autonomous-driv/)

## M07 · A Two-Stage Diagnostic Framework for Winner-Takes-All Failures Reveals Hollow Diversity in Long-Tail Trajectory Prediction

Zimo Zhuang. Algorithms 19(7), 580, 2026.

> we compute the FDE between each candidate and the ground-truth future trajectory

**Comparison and result.** On JAAD and ETH/UCY pedestrians, replace the highest-confidence choice among five outputs with the lowest-FDE choice, keeping generation fixed. The analysis compares terminal and trajectory errors and decomposes error into longitudinal and lateral components, summarized by absolute size. This directly separates imperfect ranking from candidate-generation error.

**Overlap.** C1 PARTIAL · C2 PARTIAL · C4 ADJACENT.

**What remains different.** The oracle retains the correct future. Absolute longitudinal error cannot reveal a lag-to-lead sign reversal by initial speed. There is no swap menu or fitted speed correction.

[Primary source · §§2–3](https://www.mdpi.com/1999-4893/19/7/580) · [Author’s preprint](https://www.preprints.org/manuscript/202606.0949)

## M08 · CoverNet: Multimodal Behavior Prediction Using Trajectory Sets

Tung Phan-Minh, Elena Corina Grigore, Freddy A. Boulton, Oscar Beijbom and Eric M. Wolff. CVPR 2020.

> We do not predict on any tracks that are stationary over the entire prediction horizon.

**Comparison and result.** On nuScenes and internal Singapore driving data, compare classification over fixed, dynamic or hybrid sets with coordinate regression (MTP), anchor-residual regression (MultiPath) and physics baselines. Metrics include minADE at several K, the most likely mode’s FDE and hit rate. Hybrid CoverNet reaches 33% top-5 hit rate within 2 m on nuScenes versus 13% for dynamic-anchor MultiPath. The dataset description explicitly excludes stationary targets.

**Overlap.** C3 PARTIAL · C4 PARTIAL · C6 ADJACENT.

**What remains different.** Excluding stationary targets and comparing finite sets with regression are established practices. The sets here are constructed offline or from dynamics. The paper does not estimate the bias of a correction fitted after filtering, test it on excluded vehicles or select frozen input-swap outputs using a predicted residual.

[Primary source · §§4–5, datasets and quantitative results](https://openaccess.thecvf.com/content_CVPR_2020/papers/Phan-Minh_CoverNet_Multimodal_Behavior_Prediction_Using_Trajectory_Sets_CVPR_2020_paper.pdf)

## M09 · Uncertainty-Aware Multimodal Trajectory Prediction via a Single Inference from a Single Model

Ho Suk and Shiho Kim. Sensors 25(1), 217, 2025.

> nine out of ten vehicle samples that were stationary

**Comparison and result.** The CARLA protocol removes nine in ten stationary training examples, retaining some. It evaluates the single-inference velocity/yaw model against a deep-ensemble multimodal predictor on turning and broader driving samples, including stopped vehicles, using minFDE and miss rate. The all-behavior evaluation is easier than the turns-only evaluation.

**Overlap.** C3 PARTIAL · C5 ADJACENT.

**What remains different.** This is a documented training-target intervention. The comparisons vary the evaluation population or model and do not isolate the causal effect of thinning on stationary calibration. Deep-ensemble inference also differs from alternate contexts of a single frozen network.

[Primary source · training data and Tables 10–12](https://www.mdpi.com/1424-8220/25/1/217)

## M10 · UniTraj: A Unified Framework for Scalable Vehicle Trajectory Prediction

Lan Feng, Mohammadhossein Bahari, Kaouther Messaoud Ben Amor, Éloi Zablocki, Matthieu Cord and Alexandre Alahi. ECCV 2024.

> We report brier-minFDE on nuScenes validation data.

**Comparison and result.** The framework compares AutoBot, Wayformer and MTR across datasets. Its stationary-slice comparison is specifically MTR trained on nuScenes alone versus pooled datasets, evaluated on the same nuScenes validation tracks. Table 5 prints stationary Brier-minFDE of 2.15 and 2.23 respectively, while the overall score improves. The table and the prose claiming improvement for every type differ on the stationary row.

**Overlap.** C3 PARTIAL · C2 ADJACENT.

**What remains different.** Training composition can affect a stationary subgroup differently from the aggregate. This is a data-pooling experiment with a probabilistic best-mode measure. It does not isolate a path-length cutoff or estimate signed Top-1 error and a speed-specific offset.

[Primary source · Fig. 3 and Table 5](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/01843.pdf)

## M11 · RESET: Revisiting Trajectory Sets for Conditional Behavior Prediction

Julian Schmidt, Pascal Huissel, Julian Wiederer, Julian Jordan, Vasileios Belagiannis and Klaus Dietmayer. IEEE Intelligent Vehicles Symposium, 2023.

> our encoder only makes use of the same input information

**Comparison and result.** On Argoverse 2, compare the set classifier against reimplemented CoverNet and LaneGCN, including a direct regression decoder. The authors restrict comparable encoder inputs and report oracle set coverage (lower-bound minADE), actual errors at K=1 and K=6, and miss rate. Unconditional set prediction is competitive with regression.

**Overlap.** C4 PARTIAL · C6 PARTIAL · C1 ADJACENT.

**What remains different.** Matching input information and measuring set coverage alongside scored predictions are precedented. These are trained decoder designs. CL270 applies the same residual estimate after training either to edit coordinates or to choose an already generated swap output.

[Primary source · §IV-D–F and Table I](https://arxiv.org/pdf/2304.05856)

## M12 · Dynamic Model Selection for Trajectory Prediction via Pairwise Ranking and Meta-Features

Lu Bowen. arXiv preprint, 2025.

> A regression-based gate (predicting each expert’s FDE) fails entirely

**Comparison and result.** New relative to CL112 card 20. On 1,287 nuPlan-mini validation scenes, Table 2 compares gates over three experts. With the same meta-features, regressing expert FDE closes −2.5% of the oracle gap and pairwise ranking closes 49.6%. Holding classification fixed, geometry gives 2.1% and the larger feature set 41.8%. The latter includes uncertainty, perturbation stability and physics features. These are validation results.

**Overlap.** C4 PARTIAL · C5 PARTIAL.

**What remains different.** Ranking can work where absolute error regression fails. Expert FDE is a scalar and is used to select a trajectory even in the regression arm. CL270 adds a predicted coordinate residual directly in one arm. The grouped feature ablation also prevents assigning its gain to extra passes alone.

[Primary source · Table 2, three-expert ablation](https://arxiv.org/html/2511.00126)

## M13 · FutureLift: Lifting Trajectory Proposals into Bidirectional Future Graphs for Motion Forecasting

Daniel Grimm and J. Marius Zöllner. arXiv, October 2026, revised November 2026. Authors report acceptance for WACV 2027.

> the updated nodes predict residual coordinate and confidence corrections

**Comparison and result.** On Argoverse 2 and WOMD, train a refiner on fixed proposals, logits and scene context. Compare with unrefined proposals and native or specialized refiners. AV2 Table 1 reports minADE6, minFDE6, Brier-minFDE6 and miss rate. On QCNet, minADE6 is 0.729 m unrefined and 0.593 m with FutureLift. The authors identify a matched-checkpoint exception for one SmartRefine comparison.

**Overlap.** C4 PARTIAL · C6 PARTIAL.

**What remains different.** A substantial direct-correction baseline for frozen proposals already exists. It trains a graph refiner and uses scene context and all modes. CL270 compares the two uses of a particular one-pass residual estimate, with Top-1 ADE as the performance measure. Failing to beat menu selection with that estimate cannot rule out stronger refiners.

[Primary source · abstract and §4, frozen-proposal comparisons](https://arxiv.org/abs/2610.22215) · [Matched proposals and Table 1](https://arxiv.org/html/2610.22215v2)

## M14 · Robust Residual Correction via Selective Deployment for Time Series Forecasting

Jianxiang Xie, Yuncheng Hua, Mingyue Cheng, Flora D. Salim and Hao Xue. NeurIPS 2026, as reported in arXiv v3 of October 2026.

> when residual signals are weak or noisy, expressive correctors can overfit

**Comparison and result.** On long-horizon series including Traffic, compare base forecasters with post-hoc residual correction and ablate a validation-calibrated deployment rule. Results include horizon-averaged MSE/MAE and the rate of non-degradation. Gating can stabilize corrections and the full method improves many dataset–backbone pairs.

**Overlap.** C4 PARTIAL · C6 ADJACENT.

**What remains different.** Gated and always-on direct correction have empirical precedent. The gate chooses whether to apply a residual corrector. It does not compare matched directions and step sizes on swap-generated paths.

[Primary source · abstract and validation-gate ablation](https://arxiv.org/abs/2512.22428)

## M15 · Learning Loss for Test-Time Augmentation

Ildoo Kim, Younghoon Kim and Sungwoong Kim. NeurIPS 2020.

> our method predicts the loss value for each transformation before choosing one or a few

**Comparison and result.** For pretrained image classifiers, a separate network predicts relative transform losses from the original image before running the classifier on chosen views. Compare with unaugmented, conventional and random transforms on CIFAR-100 and ImageNet. The supplement reports 87.6% oracle versus 73.1% random top-1 accuracy for ImageNet ResNet-50. Main Table 4 separately reports learned k=1 clean error 24.14%, the same as center crop in the standard-training block, with lower corruption error.

**Overlap.** C1 PARTIAL · C5 PARTIAL · C6 ADJACENT.

**What remains different.** This separates choosing a transform from executing the classifier on that view and already reports a hindsight transform bound. It does not add transform-output statistics to a fixed first-pass selector to test their incremental value, and it scores the actual labels.

[Primary source · Fig. 1, main comparisons and supplement Table 5](https://proceedings.neurips.cc/paper_files/paper/2020/file/2ba596643cbbbc20318224181fa46b28-Paper.pdf) · [Oracle comparison, supplement Table 5](https://proceedings.neurips.cc/paper_files/paper/2020/file/2ba596643cbbbc20318224181fa46b28-Supplemental.pdf)

## M16 · Better Aggregation in Test-Time Augmentation

Divya Shanmugam, Davis Blalock, Guha Balakrishnan and John Guttag. ICCV 2021.

> learns a weight for each augmentation-class pair, and sums the weighted predictions over the augmentations

**Comparison and result.** On image benchmarks including ImageNet and Flowers-102, compare a pretrained classifier on its original input, uniform averaging of transformed predictions and learned augmentation- or class-dependent weights. Measure accuracy and how often TTA corrects or corrupts individual predictions. Weighting multiple logits can improve over uniform averaging.

**Overlap.** C5 ADJACENT.

**What remains different.** Here extra predictions help form a combined score, providing a counterexample to a universal claim about their role. This study does not test the conditional value of swap-output summaries for an unchanged trajectory selector.

[Primary source · §§4–5](https://openaccess.thecvf.com/content/ICCV2021/papers/Shanmugam_Better_Aggregation_in_Test-Time_Augmentation_ICCV_2021_paper.pdf)

## M17 · Sanity Checks for Saliency Maps

Julius Adebayo, Justin Gilmer, Michael Muelly, Ian Goodfellow, Moritz Hardt and Been Kim. NeurIPS 2018.

> some existing saliency methods are independent both of the model and of the data generating process

**Comparison and result.** Compare a saliency map from a normally trained classifier with the same method on a model retrained with permuted labels. The data-randomization experiment uses a digit classifier and compares maps with Spearman rank correlation and image-similarity metrics. Some maps remain similar after the image–label relation has been destroyed. The parameter-randomization test is a separate intervention.

**Overlap.** C1 ADJACENT · C6 PARTIAL.

**What remains different.** An attractive attribution can survive a label-destroying control. The randomization occurs in training and changes the classifier. CL270 changes only the outcome used to score a fixed input intervention.

[Primary source · data-randomization test and image-map comparisons](https://proceedings.neurips.cc/paper/2018/hash/294a8ed24b1ad22ec2e7efea049b8737-Abstract.html) · [Experiment and measures](https://papers.neurips.cc/paper/8160-sanity-checks-for-saliency-maps.pdf)

## M18 · Does a Learned Corrector Beat a Simple Retreat? Evidence from a Frozen VLA

Chenchao Sheng, Zhuang Jiang, Liuhaichen Yang, Ningwei Bai and Zezhi Tang. arXiv preprint, October 2026.

> include a same-seed base-policy re-run as a placebo

**Comparison and result.** On four RoboTwin tasks, compare frozen-policy rollouts with learned recovery, base-policy reruns and a scripted retreat. Measure paired success differences. On the responsive task, 43.2% of failed base episodes succeed on a plain rerun versus 63.5% after correction. The authors also report a positive net gain for a fixed-time scripted retreat. Prespecified equivalence to learned recovery was not consistently demonstrated.

**Overlap.** C6 PARTIAL · C1 ADJACENT · C4 ADJACENT.

**What remains different.** A paper already pairs a placebo with a simple action comparator for a frozen policy. Its control repeats the original task under stochastic execution. CL270 reuses outputs, substitutes a matched outcome and compares with an output correction using the selector’s information.

[Primary source · abstract, paired placebo and scripted comparator](https://arxiv.org/abs/2610.06921)

## M19 · SRA: Spatial Reasoning Adapter via Evolving Social Interaction Graphs for Trajectory Prediction

Jaewoo Jeong, Seonkyu Song, Hyeonwoo Park, Jegyeong Cho, Yujin Bae, Giwon Lee, Daehee Park and Kuk-Jin Yoon. NeurIPS 2026, as reported by authors on arXiv, 7 November 2026.

> a sparse neighborhood retrieved with a learned query-key score and a geometric bias

**Comparison and result.** Compare LED, MID and MoFlow with and without a graph module that selects neighbors on currently predicted futures and returns a correction during denoising. SDD, NBA, Soccer and Football experiments report ADE/FDE and component ablations. The authors report lower ADE for all three hosts across the four datasets.

**Overlap.** C4 ADJACENT · C5 ADJACENT · C6 ADJACENT.

**What remains different.** This recent context-selection paper estimates relational features at successive denoising steps. Its ablations test the graph adapter. It has no frozen one-agent input swap, matched alternative future, or comparison between direct correction and selection using the same residual estimate.

[Primary source · abstract and cumulative ablation](https://arxiv.org/abs/2611.10506)

## M20 · Easier to Judge than to Find: Predicting In-Context Learning Success for Demonstration Selection

Haochun Wang, Chaofen Yang, Jiatong Liu, Jingbo Wang, Zewen Qiang, Sendong Zhao, Bing Qin and Ting Liu. ICML 2026.

> At inference, DiSP performs stop-on-acceptance judging under an explicit budget and typically makes a single LLM call

**Comparison and result.** On five text-classification datasets with Llama 3–8B and Qwen 2.5–7B, compare cheap query/context judges with learned demonstration selectors. Measure classification accuracy and wall-clock cost. Repeated random contexts estimate training-query difficulty, and separate held-out oracle strata characterize empirical success rates. A cheap judge can select an input before expensive target-model execution.

**Overlap.** C5 ADJACENT · C1 ADJACENT.

**What remains different.** Repeated calls supply training labels here. Inference usually executes one chosen context. Oracle difficulty strata differ from an oracle improvement over no-op, and the paper supplies no negative result for extra trajectory-output features.

[Primary source · abstract, §§3–4](https://proceedings.mlr.press/v306/wang26jp.html) · [Held-out oracle strata](https://arxiv.org/html/2605.18512v1)

## M21 · The Optimizer’s Curse: Skepticism and Postdecision Surprise in Decision Analysis

James E. Smith and Robert L. Winkler. Management Science 52(3), 2006.

> the value of the chosen alternative to be less than its estimate, even if the value estimates are unbiased

**Comparison and result.** The analytical comparison is the maximum estimated alternative versus the actual value of the alternative selected under uncertain value estimates. The measure is expected postdecision disappointment, with unbiased individual estimates as the reference case. The result is decision-theoretic and requires no driving dataset.

**Overlap.** C1 ADJACENT.

**What remains different.** CL270’s oracle knows the realized future and is a valid hindsight bound on that scene. Inflation of selected noisy estimates is an analogy. It neither invalidates that bound nor predicts the matched-future fraction.

[Primary source · abstract and decision model](https://pubsonline.informs.org/doi/10.1287/mnsc.1050.0451)

## M22 · Forecaster’s Dilemma: Extreme Events and Forecast Evaluation

Sebastian Lerch, Thordis L. Thorarinsdottir, Francesco Ravazzolo and Tilmann Gneiting. Statistical Science, 2017.

> the restriction of conventional forecast evaluation methods to subsets of extreme observations has unexpected and undesired effects

**Comparison and result.** In simulated data and US inflation/GDP growth forecasts, compare performance under outcome-restricted evaluation with conventional and properly weighted scoring approaches. Examples compare a correctly specified predictive distribution with misspecified forecasts using logarithmic or probability scores. Conditioning on the outcome can reverse the apparent ranking.

**Overlap.** C3 ADJACENT.

**What remains different.** This demonstrates selection on outcomes at evaluation. CL270’s specific question concerns fitting a correction on a future-path-filtered training population and applying it to stationary vehicles in a broader population.

[Primary source · abstract and simulation comparisons](https://arxiv.org/abs/1512.09244) · [Simulation and real-data study](https://arxiv.org/pdf/1512.09244)

## M23 · Raising Context Awareness in Motion Forecasting

Hédi Ben-Younes, Éloi Zablocki, Mickaël Chen, Patrick Pérez and Matthieu Cord. CVPR Workshops, Workshop on Autonomous Driving, 2022.

> the use of context brings close to no improvement for predictions up to 4 seconds

**Comparison and result.** On nuScenes compare Trajectron++ and HalenNet with and without context, four physics forecasts, a best-of-four physics oracle and learned bias-mitigation models. Report most-likely ADE/FDE, distributional metrics and off-road rate. The physics oracle that uses only motion cues reaches 3.70 m ADE at six seconds. The quoted comparison concerns Trajectron++.

**Overlap.** C1 PARTIAL · C2 PARTIAL · C5 ADJACENT.

**What remains different.** A hindsight menu of kinematic alternatives can score well without using agent context. Context ablation measures dependence on a modality. The paper does not test signed longitudinal parity with constant velocity or the incremental value of swap-output statistics conditional on native features.

[Primary source · §4, Table 1](https://openaccess.thecvf.com/content/CVPR2022W/WAD/papers/Ben-Younes_Raising_Context_Awareness_in_Motion_Forecasting_CVPRW_2022_paper.pdf)

## M24 · T4P: Test-Time Training of Trajectory Prediction via Masked Autoencoder and Actor-specific Token Memory

Daehee Park, Jaeseok Jeong, Sung-Hoon Yoon, Jaewoo Jeong and Kuk-Jin Yoon. CVPR 2024.

> All baseline methods are implemented using the same backbone.

**Comparison and result.** Across nuScenes, Lyft, WOMD and INTERACTION, compare test-time training using masked reconstruction, observed prior targets and actor-specific memory with a frozen or online-adapted predictor. Comparators include a last-layer Modified Extended Kalman filter. Report mADE6, mFDE6 and runtime across dataset shifts.

**Overlap.** C2 ADJACENT · C6 ADJACENT.

**What remains different.** This establishes that adaptation can improve trajectory accuracy with a common backbone. T4P updates parameters using a target stream. CL270’s correction uses a source-fitted speed table and measures a bias already visible in the training split.

[Primary source · §4, baselines and shift experiments](https://arxiv.org/html/2403.10052v1)

## M25 · Calibrate Before Use: Improving Few-shot Performance of Language Models

Zihao Zhao, Eric Wallace, Shi Feng, Dan Klein and Sameer Singh. ICML 2021.

> a content-free test input such as "N/A"

**Comparison and result.** For GPT-3 prompt variants differing in example identity, order or format, compare original answer probabilities with contextually calibrated probabilities fitted using a content-free input. Evaluation spans text classification, fact retrieval and information extraction, using accuracy and variability across prompts. Output calibration improves accuracy and reduces sensitivity to the examples.

**Overlap.** C6 PARTIAL · C2 ADJACENT.

**What remains different.** A cheap output adjustment competes with changes to a frozen model’s context. Its neutral input estimates bias, whereas CL270 changes the scoring outcome while holding inputs and outputs fixed. The calibration probe also costs a model query.

[Primary source · abstract and few-shot experiments](https://proceedings.mlr.press/v139/zhao21c.html)

## M26 · When Are Predictions Enough? An Evaluation Protocol for Frozen Expert Composition

Alessandro Pereira, Keith J Ransom and Lewis Mitchell. arXiv preprint, November 2026.

> Weakening prediction baselines on the overlap-affected standard split inflates the apparent feature advantage

**Comparison and result.** On 21 frozen deepfake detectors from DF40, compare learned combinations of predictions with linear and larger combinations of internal features. In leave-one-generator-out evaluation, a linear combiner on six diverse experts’ features improves macro AUROC by 0.081 over the best tested prediction combiner in each fold. Baseline strength changes the apparent advantage.

**Overlap.** C5 ADJACENT · C6 ADJACENT.

**What remains different.** The study measures whether additional representations help after strong prediction-only baselines. Its additional information is internal detector features. It does not decouple extra passes as candidate generators from their conditional predictive value.

[Primary source · abstract, leave-one-generator-out evaluation](https://arxiv.org/abs/2611.13356)

## M27 · Towards Metric-Agnostic Trajectory Forecasting

Markus Knoche, Daan de Geus and Bastian Leibe. ECCV 2026.

> metric-specific policies that map a predictive distribution to the set of $K$ trajectories and confidences

**Comparison and result.** Using DONUT-NLL, vary the policy mapping the same modeled distribution to a finite reported set. Compare metric-specific policies and benchmark forecasters on Argoverse 2 and WOMD under distance-based and window-based benchmark metrics. A change downstream of distribution estimation can change benchmark performance.

**Overlap.** C1 PARTIAL · C4 ADJACENT · C6 ADJACENT.

**What remains different.** A finite reported set can be optimized for the evaluation metric. These policies operate on predictive distributions and retain the real future for scoring. CL270’s matched-future control tests specificity to a scene’s outcome.

[Primary source · abstract and evaluation policies](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/13304.pdf)

## M28 · MURECAST: Memory-Based Utility-Aligned Residual Evidence with Calibrated Activation for Selective Correction of Traffic-Flow Forecasts

Xueting Jin, Jinfeng Xu, Qianxin Xie and Yuxuan Zhang. Symmetry 18(9), 1485, 2026.

> whether the aggregated correction is activated

**Comparison and result.** With a frozen traffic-flow predictor, rank retrieved historical residuals, aggregate them into a proposed correction, and use a calibrated gate. On PeMS03/04/07/08 compare base and correction variants, including utility/gate ablations, using MAE, RMSE and MAPE. The authors also measure whether accepted corrections helped.

**Overlap.** C4 PARTIAL · C6 ADJACENT.

**What remains different.** The menu contains historical residuals that are combined before application. CL270 chooses one complete model-generated trajectory and compares it with adding the very same directional regressor’s output, with and without a gate.

[Primary source · §§3–4, component ablations](https://www.mdpi.com/2073-8994/18/9/1485)

## M29 · Single Member Selection in Ensemble Forecasting

F. J. Tapiador and R. Verdejo. arXiv preprint, 2006.

> a single trajectory should be chosen instead

**Comparison and result.** Compare a nine-member seasonal precipitation ensemble mean with individual trajectories and the hindsight best member against ERA-40 reanalysis. Inspect squared correlation, maxima and spatial variance. Averaging smooths extremes and can produce a field with different physical characteristics from an individual member.

**Overlap.** C4 ADJACENT · C5 ADJACENT.

**What remains different.** Preserving a model-produced trajectory is an old motivation for member selection. The unconstrained comparator averages members. It does not add a one-pass estimate of residual error, and this comparison does not test the information in ensemble statistics.

[Primary source · ensemble-mean analysis, Fig. 3 and Table 1](https://arxiv.org/pdf/physics/0609005)

## M30 · RED: A simple but effective Baseline Predictor for the TrajNet Benchmark

Stefan Becker, Ronny Hug, Wolfgang Hübner and Michael Arens. ECCV Workshops 2018.

> RNN based networks tend to overestimate slow velocities and do sometimes not accurately identify the standing behavior.

**Comparison and result.** On pedestrian TrajNet tracklets, compare recurrent, feed-forward and other history-only networks by ADE/FDE. The authors inspect offset and speed distributions and link poor runs to overestimating slow walking speed. They explicitly discuss the need for stationary/slow training examples. The slow-speed observation is qualitative.

**Overlap.** C2 PARTIAL · C3 ADJACENT.

**What remains different.** Overestimating slow pedestrian speed is a different signed statement from lagging the realized longitudinal position of initially stopped ego vehicles. No per-speed signed residual table, path-threshold ablation or corrective gain is reported.

[Primary source · §2 and model comparison in §3](https://openaccess.thecvf.com/content_ECCVW_2018/papers/11131/Becker_RED_A_simple_but_effective_Baseline_Predictor_for_the_TrajNet_ECCVW_2018_paper.pdf)

## M31 · DESIRE: Distant Future Prediction in Dynamic Scenes with Interacting Agents

Namhoon Lee, Wongun Choi, Paul Vernaza, Christopher B. Choy, Philip H. S. Torr and Manmohan Chandraker. CVPR 2017.

> only ranks the samples without regression

**Comparison and result.** On KITTI and Stanford Drone, generate 50 CVAE trajectory samples. Compare random sample order, learned ranking alone at zero refinement iterations, and ranking with iterative coordinate regression. Report L2 errors and KITTI miss rate across fractions of candidates retained. Ranking helps when few candidates survive. Iterative regression further reduces oracle error.

**Overlap.** C4 PARTIAL · C5 ADJACENT · C1 ADJACENT.

**What remains different.** This directly compares ranking alone with ranking plus trajectory refinement, with a favorable result for refinement under its metric. CL270 uses a matched one-pass residual estimate for two competing actions and measures actual Top-1 gains on a frozen backbone’s swap menu.

[Primary source · §4, Table 1 and Fig. 4](https://openaccess.thecvf.com/content_cvpr_2017/papers/Lee_DESIRE_Distant_Future_CVPR_2017_paper.pdf)

## M32 · Permutation Tests for Studying Classifier Performance

Markus Ojala and Gemma C. Garriga. Journal of Machine Learning Research 11, 2010.

> the corresponding null distribution is estimated by permuting the labels in the data

**Comparison and result.** Compare classifier error on original and permuted datasets, using permutation p-values on real and synthetic tasks, including Iris. Test 1 shuffles labels. Test 2 permutes features within classes to disrupt dependence between features. These test different null hypotheses.

**Overlap.** C1 ADJACENT · C6 PARTIAL.

**What remains different.** The paper supplies a formal precedent for destroying outcome correspondence and measuring what survives. Its within-class feature permutation is different from matching other scenes’ outcome trajectories. CL270 scores fixed candidate sets and reports an effect-size ratio.

[Primary source · two randomization tests and Iris illustration](https://www.jmlr.org/papers/v11/ojala10a.html) · [Experiments](https://www.jmlr.org/papers/volume11/ojala10a/ojala10a.pdf)

## M33 · Forecasting from LiDAR via Future Object Detection

Neehar Peri, Jonathon Luiten, Mengtian Li, Aljoša Ošep, Laura Leal-Taixé and Deva Ramanan. CVPR 2022.

> rank all stationary objects (which are trivially easy to forecast) with high confidence

**Comparison and result.** On nuScenes, compare a constant-position detector/forecaster, simple kinematics and learned predictors using conventional displacement metrics and joint detection/forecasting AP stratified by static, linear and nonlinear motion. The constant-position model can beat a learned forecaster on static cars. Apparent aggregate performance depends on which objects are scored.

**Overlap.** C3 ADJACENT · C2 ADJACENT · C1 ADJACENT.

**What remains different.** This is selection at detection/evaluation and a comparison by motion class. It neither fits a correction after excluding barely moving targets nor reports signed lead and lag by initial speed.

[Primary source · §§3–4, Tables 1–2](https://openaccess.thecvf.com/content/CVPR2022/papers/Peri_Forecasting_From_LiDAR_via_Future_Object_Detection_CVPR_2022_paper.pdf)

## M34 · Adapt the Data, Not the Model: Input-Space Adaptation for Frozen Time-Series Predictors

Omer Gotfrid, Dvir Aran, Barak Gahtan and Alex M. Bronstein. 2nd ICML Workshop on Foundation Models for Structured Data, 2026.

> per-timestep input-space adapter trained against the frozen predictor

**Comparison and result.** Train an input adapter with target labels for a frozen source model. Compare with frozen-source prediction, an affine statistics baseline, adaptation and fine-tuning on MIMIC-IV transfers to eICU and HiRID. The authors report AUROC/AUCPR for classification and MAE for regression. Their small label-prediction head provides auxiliary supervision during adapter training.

**Overlap.** C6 ADJACENT.

**What remains different.** This is a concrete input-editing method to which C6’s proposed protocol could apply. The auxiliary direct loss is a training term. It does not by itself constitute a standalone same-information output-correction competitor or an outcome placebo.

[Primary source · §§2–3 and Appendix C](https://openreview.net/pdf/1ff6e8783004070f91d5417723b7ceed4eba5a47.pdf) · [Workshop listing](https://icml-structured-fm-workshop.github.io/accepted-papers/)

## M35 · How Much Can Best-of-N Help a World Action Model? Measuring Selectable Headroom and Realizing It in Closed Loop

Haojia Gao, Yue Cao, Yumin Liu, Haohua Que, Mingkai Liu, Guanqiu Guo, Zhuo Zou, Bokui Chen and Xueqian Wang. arXiv preprint, 27 October 2026.

> it is invariant to shuffling candidate labels within a column and cannot distinguish candidate quality from continuation luck

**Comparison and result.** Branch each action from the same saved state, execute repeated continuations, then select on several continuations and score on a fresh one. On RoboCasa and LIBERO-Plus, compare gain over uniform selection under single-continuation and held-out oracles for native and structured proposals. Appendix C also simulates zero candidate effect: the four-continuation in-sample oracle retains 43–82% of the single-continuation estimate as the base success rate varies. Separate readout comparisons find that predicted futures contain ranking signal in the two models tested with action-conditioned imagination.

**Overlap.** C1 PARTIAL · C5 PARTIAL · C6 ADJACENT.

**What remains different.** This directly establishes that sizable apparent best-of-N headroom can survive a null and that hindsight gain can overstate selectable gain. Its 43–82% compares two oracle estimates in a no-effect simulation. CL270’s roughly 80% compares a matched other-scene future with the real future, rerunning the scoring on the same candidate menu and no-op. The denominators, outcomes and sources of variation differ.

[Primary source · §§4–5 and Appendix C](https://arxiv.org/html/2610.37196v1)
