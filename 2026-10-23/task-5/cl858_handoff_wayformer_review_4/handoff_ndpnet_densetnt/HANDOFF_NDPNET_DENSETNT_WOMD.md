# Handoff: NDPNet and DenseTNT — WOMD data construction and formal training preparation

Tier 1 - A wrong inherited decision could waste model adaptation or training preparation; recover by resolving the affected scientific choice before committing its dataset or training recipe.
Action: none

Recipient: a new review/coordinating chat, suggested name **NDPNet 与 DenseTNT 数据构建及训练统筹**. From: Wayformer 装批修订审查（4）. This is a transfer of context and responsibility, not a server command or a formal training release. Inputs are the current user instructions, the ledger/journal extract and the source records below. Output: this handoff and its adjacent claims receipt. Immediate spend: preparation effort, not training GPU-hours. Use research-core first; the active environment/tool release is [C09], with the research-core version read by this reviewer preserved at [C10].

## 1. Owner's current request and operating priorities

The owner wants these two model lines prepared in parallel now, because their training data and formal training are not ready. This chat is to take responsibility for both, including preparation dispatches, delivery review, the scientific decisions needed for training, and eventual launch review. Do not wait for the MTR delivery. The owner will forward this file himself; no message has been sent to another chat by this reviewer. These are current conversation instructions, not claims of measured server state. [N01]

The owner explicitly forbids irrelevant safeguards, tests, extra code and defensive mechanisms. Engineering counts as zero scientific progress. Ordinary engineering choices should be settled within the research constraints, not escalated into repeated owner rulings. Screen consultation advice independently: what real research problem does it resolve, what evidence does it add, is that evidence already available, and is its cost worth paying? Correct but unhelpful advice does not become an execution requirement. [N01]

The owner says the latest CL829 dispatch has been forwarded and delivery is pending. This is owner-reported communication status; it is not evidence that training has actually started. The existing MTR release assigns 241 GPU 0, UUID GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, to three serial MTR runs. This new chat does not take over that line or reallocate that card. Wayformer review (4) retains the CL829 follow-up. [C08][N01]

## 2. Research purpose before implementation

The ledger's research questions distinguish post-hoc selection headroom from decision-time usable value, additional-forward information from a one-forward baseline, and selection as an executor from the information used to choose an action. The ledger records evidence with scope: the H4 placebo-future result was established for AutoBot on nuPlan development data; the H1 negative finding concerns the tested feature/selection constructions, and does not establish that additional forwards are universally useless. H10 separates information from the bounded action/executor. These are motivations to extend the evidence, not conclusions already established for NDPNet or DenseTNT. [C01]

The two new models address a concrete rival explanation: an observed object-list effect might belong to the shared UniTraj implementation or data pipeline. The historical decision favours independently published model implementations, trained under our experimental design, rather than using public weights or synthetic gains as the final experiment. If a UniTraj data adapter is used, the defensible wording is “model implementation outside UniTraj,” not “an entirely independent pipeline.” That distinction affects the strength of evidence and should guide the route choice. [C01][C03][C04]

Do not inherit the old sentence “the mechanism holds across five models.” The ledger explicitly retracts that wording as stronger than the registration permits. Report the tested models, datasets and trained realizations side by side; differences narrow the conclusion rather than justify dropping a model or changing its recipe after seeing the answer. Three seeds are not a general bound on retraining variability. [C01]

## 3. Decisions that can be inherited, and decisions that cannot

| Item | Inherited status and consequence |
|---|---|
| Dataset scope | Owner confirmed: AutoBot, Wayformer and MTR on nuPlan and WOMD; **DenseTNT and NDPNet first on WOMD**, with nuPlan considered later if time permits. This is confirmed, not a question to ask again. [C02] |
| Self-training | The earlier public-weight/synthetic work was prior screening. The ledger redirects the actual work to our research design: self-training, aligned training records and three seeds. Public checkpoints are provenance aids, not replacements for these runs. [C01] |
| NDPNet loss/head choice | Keep the README recipe: no output head, both motion-consistency terms enabled, weights 0.5 and 0.1. Decision r3 is the governing rationale; the checkpoint follow-up found matching saved hyperparameters and closed its pending provenance check. Do not reopen or repeat that download/check merely because the older r3 text still says it is pending. [C05][C06][C07] |
| NDPNet disclosure | The code/paper discrepancy was identified; final disclosure was deferred to actual training preparation. Decide the description alongside the retained recipe, not by silently correcting the published model. The historical reason for retaining it is independent published implementation, not a claim that the discrepancy is harmless. [C05][C06] |
| DenseTNT route | The technical candidate is the M2I WOMD pure-vector implementation. DenseTNT is not intrinsically a raster model. The survey distinguishes this candidate from M2I's published raster-plus-vector marginal configuration; preserve that provenance distinction in the eventual design. [C03][C04] |
| DenseTNT evaluation batching | Batch size 1 was a review recommendation motivated by padding confounding, **not an owner-approved setting**. The ledger explicitly corrects the earlier overstatement. Resolve it in the model design; do not tell the executor it has already been ruled. [C01][C03] |
| K, history and training targets | The source chain reviewed here does not close model-specific K, 11 versus 21 history frames, future training horizon, target eligibility, or the complete training recipe for these two models. MTR's K=31/40 epochs and its S1 numerical budget do not supply those missing decisions. [C01][C03][C04][C08][N02] |
| Pre-exposure ordering | The earlier handoff required the third-model plan to be fixed before AutoBot held-out revelation. Verify the current registration/exposure chronology before claiming that a new choice is prospective. This review did not establish the current held-out-access state. Preparation that does not depend on that claim can continue. [C02][N02] |

## 4. Model-specific starting points

These are leads from the accepted technical survey and subsequent decisions. They are not a new runtime acceptance of the repositories. Read the actual producer and consumer code when implementing the selected route; the source appendix maps the survey facts to those files. [C03][C04][C11]

**NDPNet.** Local repository: `D:\Codex\2026-10-23\task-5\cl649_three_model_tech_survey\repos\NDPNet`; surveyed commit 814544e98171f2bd1e27e63f99aa4ba6794f05ab. The survey describes native WOMD scenario input and a heterogeneous graph with lane topology, boundaries and traffic lights. A native-data route is the leading preparation option because substituting already flattened UniTraj map tensors changes the input representation. This is the handoff reviewer's recommendation, not a newly frozen design. [C03][C04][N02]

The survey documents native 11/80 history/future assumptions, a 32-epoch README recipe, and framework/graph dependencies; treat these as source facts to translate into a concrete proposal, not as our already approved final hyperparameters. It also documents incomplete preprocessing and destructive dataset housekeeping on mismatched counts. Handling those particular existing behaviours is a necessary adapter repair; it is not a reason to build a new sandbox/auditor framework. Do not point the unadapted native dataset class at shared data. [C03][C04][N02]

**DenseTNT.** Local WOMD candidate repository: `D:\Codex\2026-10-23\task-5\cl649_three_model_tech_survey\repos\M2I`; surveyed commit a0ac39245216c678cfd39dcbca6f121cc3d59da9. The separate local DenseTNT repository primarily supplies Argoverse implementations and is not an interchangeable WOMD training entry. The survey's M2I candidate uses per-object polylines and needs an explicit ego/target and list adapter. Its old Python/TensorFlow/Cython environment and multiprocessing seed handling are engineering starting points. The survey's 30-epoch M2I reference is not a formal training approval. [C03][C04]

The padding issue is scientifically relevant because deletion can change the padding context as well as the object set; do not let the chosen evaluation construction measure those two changes inseparably. Resolve this with the least work needed for an interpretable intervention. There is no mandate here to add a batch-size matrix, an exhaustive numerical study or a stronger S1 analogue. [C01][C03][N02]

Across the two models, preserve a clear definition of the fixed target, current time, eligible neighbours and intervention. The design must distinguish removing an actor without refill from rebuilding a nearest-neighbour list that adds another actor. Native score outputs need not have the probability normalization used by another model; do not transplant that model's acceptance rule. These are existing survey issues to address in the adaptation, not a new test suite. [C03][C04][N02]

## 5. Data construction and resources: what to reuse

Reuse existing split identities, training-member records and source provenance when applicable; build the input representation required by the selected model. Do not infer that an MTR H5 tensor pack contains NDPNet's lane topology or DenseTNT's native vector fields. Matching a total count does not establish that the training targets/records match. [N02]

Useful local navigation leads, not current remote-state claims or access authorizations:

- `D:\Codex\2026-10-23\task-5\cl722_mtr_trial_dispatch` — WOMD source/build/landing records. Start with the actual build sources and source manifests, not the MTR tensor outputs as a universal input format.
- `D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec` — accepted CPU member mapping and ordering evidence; use the corresponding delivery's own bound files when resolving identities.

The historical CL722 pilot source points to 241's `/mnt/evo/thsxw/womd_train/converted_v2/00008` and `/mnt/evo/thsxw/womd_train/cl211_logs/full_sample_identity_manifest.jsonl`. They are discovery leads from a prior script, not verified live inventories and not proof of raw WOMD scenario/Example availability. Full data routes must be established from the current source records and a scoped executor readback. [C12][C13]

118 was mentioned historically for these models, but this handoff does not allocate it. Neither an old “idle GPU” observation nor MTR leaving 118 establishes current capacity or a writable data path. Have the executor verify the candidate host, available memory/storage, data location and actual dependency availability together in its first scoped readback. Co-resident compute by itself is not disqualifying; use actual available memory and workload needs, and do not disturb another task. Do not copy CL829's host-specific runtime exception list to these models. [C01][C08][N01][N02]

## 6. First work in the new chat — two tracks, one concise scientific decision package

1. Read the ledger extract, confirmed dataset-scope decision, NDPNet decision plus its closure, and relevant technical survey sections. Then refresh the live ledger for later amendments. Do not spend a turn redoing the old public-model screening or reading the whole Claude working conversation. The Docs ledger is `https://docs.google.com/document/d/10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU/edit`; journal ID is `13OvjsBpRcafXCryYniaprs05XfaFgGQOw8pL8etjHjk`. [C01][C02][C03][C05][C06][N02]
2. Prepare NDPNet and DenseTNT work independently in parallel. Consolidate the scientific choices that affect data construction: model/source variant, shared record identities and target policy, history/future horizon, K and list rule, seed identities, training budget/checkpoint choice, and the scope of the eventual comparison. Give a recommended choice and its research consequence for each genuinely unresolved item. Do not ask the owner to repeat a ruling already recorded. [N02]
3. While those choices are being resolved, progress source reading, environment/host feasibility and raw-data availability that do not depend on them. Do not start a full expensive build with guessed scientific inputs. Prefer native representations where feasible, and quantify an alternative's scientific limitation if a cheaper route changes the pipeline-independence claim. [N02]
4. Once the construction-affecting choices are settled, dispatch the actual data adapter/build work and training-entry preparation for each model. Ordinary path, import, transfer and implementation errors belong to the executor. Ask for a ruling when a fix would change the scientific quantity or an effective decision, not for each engineering repair. [N01][N02]
5. Arrange the smallest end-to-end evidence needed to know that each chosen experiment runs and measures the specified target and intervention. Credit existing evidence. Training-readiness measurements should supply feasibility and runtime budget, not become standalone scientific claims or numerical-guarantee projects. No extra S1, checker framework or irrelevant regression suite is requested. [N01][N02]
6. The next useful delivery from the new chat is concrete: the resolved/proposed scientific choices, two actionable preparation dispatches, data/source identities and host plan, and a realistic time-to-training estimate supported by actual preparation evidence. Formal launch remains tied to the actual scripts/configurations and the existing research-core process; this context handoff does not approve an executable. [N02]

The two lines need not wait for each other's engineering completion. Old estimates in CL649 were unmeasured planning estimates; do not present them as measured construction or training times. [C03][C04]

## 7. Reading record and scope of this handoff review

Reviewed as governing context: current user instructions; connected ledger and journal targeted paragraphs; CL659 scope confirmation; NDPNet decision r3 and CL669 follow-up; the CL654 technical gate and relevant CL649 model sections; the CL829 release's resource assignment. The source extract preserves document revision IDs and paragraph start indices. Sources were checked for decision corrections, especially the withdrawn five-model assertion and the DenseTNT batching recommendation. [C01][C02][C03][C04][C05][C06][C08]

Reviewed as evidence/navigation: NDPNet saved hyperparameter excerpt; historical CL722 pilot source paths. No checkpoints were loaded. No server connection, data build, training or evaluation was performed in this handoff task. [C07][C12][N02]

Not re-audited here: complete source trees, a formal new-model design or registration, current raw data inventories, current GPU ownership, current held-out exposure status, or complete source outputs behind prior accepted gates. The Claude UI conversation was not needed to resolve the inherited decisions above; its working history is not treated as a substitute for a ruling. The new chat should trace the selected implementation's dependencies before its executable release, not redo unrelated history. [N02]

The claims block below supplies absolute-root-resolvable source paths and digests. The adjacent PASS receipt is the delivery check for this handoff, not scientific approval of either future training run. [N02]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\handoff_ndpnet_densetnt\LEDGER_JOURNAL_EXCERPTS.md | 992b4609437ce7c201ab3dbbf5824d590e95dcd71f2ea9b832886010bc0f605e
C02 | sha | T5\cl659_supplement_to_cl656\SUPPLEMENT_01_TO_CL656_HANDOFF.md | b4869794a7d147ee801e9ee84a2e3d1cfba900a9629fc082ce878376e500c223
C03 | sha | T5\cl654_cl649_report_gate\GATE_CL649_REPORT_r2.md | 2d620b63691068a2699fbb2d56dc51cdaaecff3f55cd5ca961793c46ef1b215d
C04 | sha | T5\cl649_three_model_tech_survey\REPORT_CL649.md | 76c373ca68e8d2e26807ccc04ef9d8d835f245b08d6b60316e2364504361624d
C05 | sha | T5\cl667_cl665_revisions_and_two_dispatches\DECISION_CL665_NDPNET_HEADING_LOSS_r3.md | a2629a7f3835ed398025f92ff2674d6ffa908dfaa2d998adaf402de3dab10744
C06 | sha | T5\cl669_gate_three_deliveries\GATE_CL669_THREE_DELIVERIES_r2.md | daae739c0acbef0b15216f1a0b9fc84f975db8b52162ed7282ec5b7075a08758
C07 | sha | T5\cl649_three_model_tech_survey\refs\NDPNet_HF_checkpoint\HPARAMS_AND_HEAD_KEYS.txt | d0ee22d28b993f98cb348286cf47e28f4d9fbfbf7ecc44801fede6dadc8f309e
C08 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_formal_launch\RELEASE_CL829_WOMD_241_THREE_SEEDS.md | 568c2d55bc8c815b6d46ef301beeaef7e414dec451da2a85acbeb31dcdea562b
C09 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
C10 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v2\research-core_read_snapshot.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C11 | sha | T5\cl649_three_model_tech_survey\REPORT_CL649_SOURCES.tsv | c41b0e2e6a8fec93ceff40165f865c70e5bac361ea580a8c35c05ce366602507
C12 | line | T5\cl722_mtr_trial_dispatch\supp04_womd_shard_241.py | 16 | contains "TRAJECTORY_ROOT = Path('/mnt/evo/thsxw/womd_train/converted_v2/00008')"
C13 | line | T5\cl722_mtr_trial_dispatch\supp04_womd_shard_241.py | 17 | contains "IDENTITY = Path('/mnt/evo/thsxw/womd_train/cl211_logs/full_sample_identity_manifest.jsonl')"
N01 | nocode | Current owner instructions and division of responsibility; not a statement of executable behaviour.
N02 | nocode | Handoff recommendation, reading limit, unresolved decision or future preparation scope; not a claim of measured executable behaviour.
```
