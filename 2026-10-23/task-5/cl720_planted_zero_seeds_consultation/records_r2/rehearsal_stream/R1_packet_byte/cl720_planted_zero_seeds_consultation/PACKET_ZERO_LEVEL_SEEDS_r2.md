# Consultation packet (supplement to the planted-signal packet r7): the reading "real run against thd zero level" and the number of zero-level arrangements (r2; r1 was returned by the pre-send review for one missing fact and is void)

Tier 1 - if this packet leans or lacks facts, the answers cannot be used and one consultation round is lost; recovered by rewriting under a new file name.
Action: none
Written at 2026-11-28 16:35 by the reviewing session of the project. Recipients: two independent answerers. Inputs: this file and the earlier packet r7 [Z01], which is to be read with it and is unchanged. Write target: none. Downstream: the owner fixes the reading and the number of arrangements in a design page. Possible spend: one model call per answerer.

## 0 What we ask of you

Answer the six questions in section 5, in English, in about 900 words in total. For each judgement say whether it rests on a tagged excerpt of packet r7 (give its tag), on a statement of this file (give the section), on general statistical or machine-learning knowledge, or on conjecture. Do not write code or files beyond your answer. We state no preferred answer here. Sentences of this file are our own description unless they carry a tag. Packet r7 gives the study, the registered pipeline, the first-round results on the real labels and the registration facts; nothing in it is repeated here except by reference to its sections.

## 1 What has been decided since packet r7

After two rounds of answers on packet r7, the owner agreed on 28 November to the following control (our description of the agreed design; it is not yet a registered text):

- Background labels: for each window, the stored real gain table of the first predictor with whole rows (in-context agents) and whole columns (candidates) permuted within the window; the same permutation for the three systems; the deletion table shares the row permutation; the same permutation draw at every level. A signal of known form is then added.
- Size of a planted signal: the utility, aggregated as U, of a selector that knows the planted mean, in units of Delta.
- Levels: 0, 2, 4, 8 and 16 Delta for the swap policy G_direct; up to 8 Delta for the deletion policy P_del. Level 0 is the permuted background with nothing added; we call it the zero level.
- Forms: the systematic part of the earlier planted formula, centred within window; the same function gated to about one tenth of the windows by a gate visible at decision time (levels 4, 8, 16); a negative form whose sign flips per window; a second permutation draw at levels 0 and 4 Delta.
- A level counts as recovered when the three-system mean U is strictly above Delta and the planted mean captured by the chosen actions (V) is above the score that the zero-level fit's actions obtain on the same planted surface.
- Stated limits: a permutation cuts the link between features and gains on average, and one draw can keep chance alignment; windows with one candidate are unchanged by a column permutation; overlapping windows are permuted independently, which cuts the persistence of an agent's gain over time; the three systems share recordings and are not independent repeats.

The owner's ruling of 28 November that this supplement serves is [Z02]. In our words: the design page is to list "the real run against the zero level" as a reading written down in advance, and the number of zero-level seeds (permutation draws) is to be put to consultation. What that reading compares, and whether its real side is the stored first-round result or a run made together with the zero-level runs, has not been ruled.

## 2 Facts that bear on the question

- The first-round results on the real labels are in section 4 of packet r7. The three-system mean U of G_direct was -1.577 mm with a nominal band half-width of 2.484 mm; of P_del -1.006 mm with half-width 1.182 mm; Delta is 3.185 mm. Section 4 of r7 also lists, for G_direct, the windows acted on and the within-window rank correlation of its scores with the real gains.
- No zero-level run exists. The nearest existing readings are the synthetic-label tests in section 3.1 of r7: with pure-noise labels and a reduced budget the nested U was near zero for every policy; those labels were independent Gaussian noise, not permuted real gains.
- The spread of U across permutation draws is not known; no run on permuted gains exists.
- Repeatability of the fit, as recorded. The two label-variant runs described in section 3.2 of r7 each re-ran the main G_direct (93 fits) on the same real label table [Z05]; the first-round report records that the action files and selection files of G_direct from those two re-runs are byte-identical to those of the first run, for the three systems, 12 comparisons [Z06]. The same report's selection table lists a seed number for every outer fold and final fit of each policy and system [Z07]; a registered addendum states that the code rebuilds the random stream for every fit [Z08] and that existing outputs are accepted under a requirement of byte-identical output for the same input on the same platform [Z09]. Scope of this record: G_direct; the same code version, the same label table and the same machine; the files compared are actions and selections. P_del was not re-run. The record does not say whether results stay identical across machines or code versions, and it does not concern a changed label table. Folds are fixed by vehicle-day (r7, section 2).
- Cost, from the stored timing of the full-scale synthetic run and of the real-label run (our script's output): one G_direct set of fits for three systems took 4,097 s and one P_del set 1,608 s in the synthetic run [Z03]; the real-label run as a whole was slower than the synthetic run by a factor of 2.777 on a shared machine [Z03]. The synthetic run was reported as CPU-bound (r7, section 3.1); the configuration recorded for the real-label run names a GPU device and four threads [Z10]. Whether several sets can run side by side on the available machine without slowing each other has not been measured.
- The plan agreed so far (section 1) has two permutation draws at level 0. Counted in sets of fits, G_direct has 11: the main form at five levels (0, 2, 4, 8, 16 Delta), the gated form at three levels, the negative form at one level, and the second draw at two levels (0 and 4 Delta). P_del has 4: the main form at 0, 2, 4 and 8 Delta. These totals are the ones used in our cost script [Z04].
- Registration facts are in section 6.3 of r7: the policy stage was registered to run once on the real labels and a rerun must be recorded with its reason; the real-label path of the frozen code is limited to one run by an unlock file. Using the stored real gains for the control already needs a registration addendum with its reason, a new unlock and disclosure; the owner has agreed to that route in principle, and the texts are not written yet.
- The first-round real-label result and all later development-set results in sections 4 and 5 of r7 are known to us. Anything fixed now for this reading is fixed after them. No held-out data may be read.
- A numeric choice (the number of draws, a rank or a line) needs a derivation that can be written into the registration.
- Each run reports, by registration, nominal bands from day resampling for U (r7, section 2); these describe day-to-day variation of one fitted table and are not a statement about permutation draws.

## 3 What is open

The statistic or statistics compared; the policies and systems; whether the real side is the stored result or a new run under the same code as the zero-level runs; the number of zero-level draws; which sources of variation are varied and which held fixed; whether further draws are also needed at planted levels; and what each outcome lets the paper write.

## 4 Terms

Zero-level run: the registered pipeline run on the permuted background of one permutation draw with nothing planted. Real run: the registered pipeline on the unpermuted real gains. Draw (seed): one realisation of the per-window row and column permutations.

## 5 Questions

1. What should the reading "real run against the zero level" compare: which statistic or statistics, for which policies and systems, and in what form (for example a rank among draws, a difference with an interval, a description)? For each outcome you can foresee, what may the paper write, and what may it not write?
2. Should the real side of the comparison be the stored first-round result, or a run on the unpermuted gains made with the same code and settings as the zero-level runs? What does each choice assume, and how do the registration facts in section 6.3 of r7 bear on it?
3. How many zero-level draws would you run, for which policies, and from what derivation? Does your number depend on your answer to question 1? Say what the reading can and cannot support at smaller numbers.
4. Which sources of variation should differ among the zero-level runs (permutation draw, fit randomness, fold assignment) and which should be held as in the real run? Given what section 2 records about repeatability and its scope, how should fit randomness enter?
5. Should additional draws also be run at planted levels, beyond the second draw at 0 and 4 Delta in the present plan? Is a staged scheme (a first number of draws, then more) acceptable, and if so what must be fixed in advance so that the stopping point does not depend on the results?
6. Which facts did you need and not find in this file or in packet r7? Does any wording or selection here lean toward an answer?

```claims
Z01 | sha | T5\cl703_planted_signal_consultation\PACKET_PLANTED_SIGNAL_r7.md | 370026df03168abafa80c4ec28bdbd2db6a45dd48020e7a124c04246bb5be329
Z02 | ruling | T5\cl718_rulings_1546_and_trial_training_handoff\RULINGS_2026-11-28_1546_three_items.md | 13 | contains "零档种子数送问询"
Z03 | output | T5\cl709_planted_signal_answers_gate\cost_levels_cl709_run1.txt | regex G_DIRECT_SET_SECONDS=4097 P_DEL_SET_SECONDS=1608 SYN_RUN_SECONDS=11297 REAL_RUN_SECONDS=31369 SLOWDOWN=2\.777 | exactly 1
Z04 | output | T5\cl709_planted_signal_answers_gate\cost_levels_cl709_run1.txt | regex PLAN reviewer_cl709 g_direct_sets=11 p_del_sets=4 | exactly 1
Z05 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 86 | contains "变体主流程各 93 条"
Z06 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 76 | contains "12 项全部 SAME"
Z07 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 1536 | contains "outer_seed / final_seed"
Z08 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md | 4 | contains "按每次拟合重建随机流"
Z09 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md | 20 | contains "同输入、同平台逐字节相同要求验收"
Z10 | line | T5\cl231_policy_stage_real_run\REPORT_CL231.md | 73 | contains "cuda"
```
