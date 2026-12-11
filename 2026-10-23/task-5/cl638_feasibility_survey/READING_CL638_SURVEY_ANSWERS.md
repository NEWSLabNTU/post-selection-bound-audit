# CL638 reading: the Codex and Fable survey answers against the sealed judgement

Tier 0 - if this is wrong we lose one survey reading; recovered by re-reading before the staged design discussion.
Action: none
Written 2026-11-23 23:35 by the reviewer, under release CL635. Inputs: packet r2 [C01], sealed judgement (`T5\cl638s_sealed\JUDGEMENT_CL638_BEFORE_SURVEY.md`, digest prefix ed5bd81e, opened after both answers were back), Codex report [C03] and search log [C04], Fable answer [C05] and its request [C06]. Writes: this file and the resend dispatch beside it. Downstream: the design discussion held after the registered runs report; nothing is launched from this reading.

Paper sentence this serves: whether the audit can include published selectors as decision-time policies and one predictor from another code base, so that the paper's selector-versus-hindsight finding is not specific to UniTraj and to our own policy family.

## 1 State of the two answers

- Codex answered A, B, C and D with sources.
- Fable answered A partly (from the six local reports), and did not answer B. The send script gave it no web tools and told it so: the request has no `tools` field [C06], and the script's added line says it has no web access [C07]. The packet asked for public URLs, licences and commit dates (section 3, A3 and B) and did not arrange web access for recipient (b). This is a packet-side defect, not Fable's. It leaves B with one source. Remedy: the resend dispatch beside this file.

## 2 Facts I checked myself (web, 2026-11-23)

| Claim | Who | My check | Result |
|---|---|---|---|
| Selective Social-Interaction: all / learned / best single exclusion ADE 0.376 / 0.377 / 0.314, FLOPs -8.1% | both | arXiv 2506.18291v1, Tables 1-2, section 4.2 | holds |
| Its estimator gets gradients by straight-through estimation | Codex | same, section 3.3 | does not hold as worded: the paper uses Gumbel-Softmax and does not name straight-through (Fable has it right). Effort class unaffected |
| Super Agents QEANet 1.053 / 0.961 / 1.042 in Table I; MTR 0.700 / 0.695 in Table III | Codex / Fable | arXiv 2604.03463v2 | both hold; the attribution uses NLL against the ground-truth future; Shapley on scenes of at most 24 agents; no code URL |
| Park et al. repository: AGPLv3, checkpoints not yet released, AutoBot / Wayformer / MTR from UniTraj, DeMo and ForecastMAE ported into UniTraj | Codex | github.com/beyond-accuracy/beyond-accuracy README | holds; no numeric slot cap stated |
| NDPNet: Apache-2.0, WOMD checkpoint on Hugging Face, built on QCNet | Codex | github.com/HuaHu-yizhou/NDPNet README | holds; its agent handling is not stated on the README (Codex cites the loader; not checked by me) |
| MTR original repository releases no WOMD weights | both (Fable unsourced) | github.com/sshaoshuai/MTR | no download link on the page; consistent with both |

Scope note: Codex read a PDF printout from the user's Downloads folder for the Park title page [C04]. It is outside T5, so the section 4 path rule is not breached.

## 3 Sealed judgement against the answers

| # | Sealed (23:11) | Answers | Now | Why |
|---|---|---|---|---|
| 1 | At least two published selectors runnable as policies on frozen AutoBot at three days or less: 0.60 | Snapshot collision-risk rule, 1-3 days (both). Hazard et al. attention-contribution rank, 1-3 days, provisional (Fable), needs attention read from our checkpoints. Beyond Accuracy not a policy (both) | 0.40 | One firm candidate, one conditional on attention access. My sealed "most likely" pair named Beyond Accuracy, which needs the realised future |
| 2 | Beyond Accuracy usable as a deletion policy without retraining: 0.50 | Its ranking uses the target's recorded future (both; README confirms it is an audit built on UniTraj) | 0.05 | Its per-agent leave-one-out effect is our hindsight deletion term (Fable, from CROSSCHECK section 3). It belongs with the hindsight comparison and the positioning, not with the policies |
| 3 | Super Agents gives a decision-time policy within a week: 0.35 | Shapley on NLL with the ground truth; CIB needs predictor training (both; I checked) | 0.05 | Same reason as item 2 |
| 4 | One non-UniTraj checkpoint allows deletion-side replication within about a week: 0.45 | Codex: NDPNet on WOMD (Apache-2.0, released weights, all-agent input), about a week; QCNet and Forecast-MAE on AV2, 1-3 days, but AV2 is not a dataset we hold. Fable: not answered | 0.55 | WOMD is one of our two datasets and NDPNet's release checks out. Open: its loader's deletion path (Codex's reading, not mine) and the adapter from our WOMD windows, which Codex lists as unknown (D4). Swap is undefined for an all-agent model, so deletion-side statistics, as sealed |
| 5 | A paper correcting a hindsight selection gain for the maximum, or using placebo futures: 0.10 | None (both) | 0.05 | Consistent with CL473 (0 of 13) |
| 6 | Leaning: two or three published selectors as descriptive registered arms; one non-UniTraj model for deletion-side statistics; no new training-time method | - | Revised leaning, still not acted on before the staged discussion: Snapshot-style collision-risk rule as a registered decision-time arm (it scores candidates beyond the truncation, so it yields both delete and swap); the attention-contribution rank as a second arm if AutoBot attention can be read without changing the checkpoint; Beyond Accuracy and Super Agents enter as hindsight comparators in the related-work and positioning text, not as policies; NDPNet on WOMD as the non-UniTraj candidate for deletion-side statistics, after Fable's independent B answer | The two hindsight methods were the weakest part of my sealed leaning; the answers removed them as policies, and nothing in either answer weakens the deletion-side plan |

## 4 Disagreements between the two answers

- Park slot cap: Fable notes CL473 records a 32-slot input cap for Park's models, against our 14 for AutoBot. The repository states no cap. It does not contradict our setting (14 is our configuration); it matters when our deletion numbers are set beside Park's. Carried to the paper-writing memo, not to this decision.
- H. Gao et al. (2610.37196): Fable cannot reconcile a held-out/single ratio of 0.086 (CL473) with 0.134 (CL241A). It enters no decision here; it is carried to the paper-writing memo, to be checked against the paper before any sentence cites it.
- Hazard et al. and KnowMTP, SRA, IMPACT appear in Fable's list and not in Codex's. Hazard is the one relevant to item 1; the others are trained with the host model or report no oracle.

## 5 Not read

The six local reports were not re-read in this turn; the Fable answer cites them and no decision here rests on a quotation from them except Hazard's row (Fable, from PAPER_CARDS #5), which stays provisional.

```claims
C01 | sha | T5\cl638_feasibility_survey\PACKET_CL638_FEASIBILITY_SURVEY_r2.md | 0834bb9291c914435455209a5c46d582fb2a021bc37745c41000e781544fcbc9
C03 | sha | T5\cl638_feasibility_survey_codex\REPORT_CL638_CODEX.md | 53b9c75113e4902991bee4e45cb4dc2c85757e9cfe5048116319039b3f237d47
C04 | sha | T5\cl638_feasibility_survey_codex\SEARCH_LOG_CL638_CODEX.json | e17f3505131f755b7317895f5751eba723a58e4f284d9cbb088285d33f151ce8
C05 | sha | T5\cl638_feasibility_survey_fable\ANSWER_CL638_FABLE.md | d1e997135116a0c441445d7aaaff59eeeb0110a15f2255fd5b6ace9ffad70062
C06 | line | T5\cl638_feasibility_survey_fable\SEND_CL638_FABLE.py | 54 | contains "body = {"
C07 | line | T5\cl638_feasibility_survey_fable\SEND_CL638_FABLE.py | 19 | contains "You have no web access in this call"
```
