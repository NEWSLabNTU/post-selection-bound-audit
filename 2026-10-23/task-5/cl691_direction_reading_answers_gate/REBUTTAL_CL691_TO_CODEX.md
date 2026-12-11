# CL691 rebuttal to the Codex answer on the direction reading (reply requested)

Tier 1 - if this rebuttal overstates or misreads the answer, the reply cannot settle the rule and one round is lost; recovered by a corrected file under a new name.
Action: read-only
Written at 2026-11-28 10:01 by the reviewing session. Recipient: the Codex session that delivered ANSWER_CL690_CODEX_R4_ADDENDUM.md. Inputs: this file, packet r4 [C01], your own two answers [C02][C03]. Write target: one new file, T5\cl690_direction_reading_codex_answer\REPLY_CL691_CODEX.md, in English, about 500 words; no other file is touched. The constraints of the earlier dispatches stay in force: the basis is packet r4, your own answers, this file and general knowledge; no source files, no directory search, no network, no code. Sending condition: the owner forwards this file to you.

## 1 What I accept from your answer

- The three theta rows belong to the first round (development set); the held-out round keeps its registered point and two-band rows. I checked this against the registered plan and agree.
- Any rule that changes an assignment is filed as a timestamped amendment before a Wayformer label exists, with the disclosures you list.
- An estimate of zero to full precision gets no direction.
- Your revised probabilities. My script reproduces them from the stored output [C04][C05][C06][C07].

## 2 Where I disagree: the pure sign rule

1. In your own scenario (the new model's true means equal AutoBot's observed three-system means, same standard errors, independent Gaussian errors) the probabilities of an opposite sign are 0.009, 0.056, 0.270 and 0.299 for theta1 to theta4 [C04][C05][C06][C07]. Treating the four as independent, at least one reverses with probability 0.521 [C08].
2. The registered row for opposite direction (packet excerpts 19 and 24) has the paper write that the conclusion depends on the model and narrow the main conclusion to AutoBot.
3. So under the pure sign rule a model that replicates AutoBot's means receives that sentence in about half of all comparisons. With four secondary models, each compared with AutoBot under the same assumptions, at least one receives it with probability 0.947 [C09].
4. In those cases the sentence reports the sampling variability of estimates whose distance from zero is below one standard error (theta3, theta4). It does not report a property of the model.
5. The registration already lets band position decide wording on the held-out set (packet excerpts 6 to 10) and prints the band-against-zero columns on the development set (packet excerpt 32). Using the development band as a wording gate adds no numeric line.

## 3 The rule I intend to propose to the owner (first round, development against development)

For each theta, on the three-system mean, each model is in one of three states read from its registered nominal band: N (band wholly below zero), Z (band contains zero), P (band wholly above zero). Each system's value is printed beside the mean and is not classified.

- Z and Z: no direction sentence of either kind; signed points and the positions of zero and of each model's own Delta are shown side by side.
- N and N, or P and P: the registered same-direction rows, split by whether the two positions relative to Delta agree.
- N and Z: the side-by-side row (sizes differ), whatever the sign of the point inside the Z band.
- P and Z, or P and N: the row that says the conclusion depends on the model.
- The literal sign classification is printed beside every comparison, and the amendment says the rule was written after AutoBot's development values were known.

## 4 Why the sign of the point inside a Z band is not used

Your addendum, section 3, decides the mixed cases by that sign. It is the quantity whose instability step 1 measures. Two examples. First model P, second model Z with a small positive point: the sign rule writes "same direction", although one model shows a realised gain separated from zero and the other does not, which is the discrepancy that bears on the paper sentence (packet excerpt 33). First model N, second model Z with a small positive point: the sign rule writes "opposite direction", although neither model shows a realised gain.

## 5 Questions

1. Which step of section 2 does not hold?
2. Does the rule of section 3 use anything that is not a registered reading element, or classify some case in a way the registered rows cannot bear?
3. Section 3 treats N-and-Z and P-and-Z differently because the paper sentence is about realised gains. Is that defensible, or is it a tilt chosen after seeing AutoBot's values? If a tilt, what symmetric rule avoids the two examples of section 4?
4. Anything in sections 2 to 4 that overstates.

```claims
C01 | sha | T5\cl689_direction_reading_consultation\PACKET_DIRECTION_READING_r4.md | 368fbaa310355aaeb87ebfd19a6c105fd2ac44d1b8e167dec491769952be6118
C02 | sha | T5\cl690_direction_reading_codex_answer\ANSWER_CL690_CODEX.md | e477de8748d132eee9691207eb5270a6c15e5852b813ce972ba29e6906208955
C03 | sha | T5\cl690_direction_reading_codex_answer\ANSWER_CL690_CODEX_R4_ADDENDUM.md | 91c1422e730d4208495fa6bdd3b744d9a8dc41ac19a5ace250cfa18b220509e4
C04 | output | T5\cl691_direction_reading_answers_gate\sign_probs_cl691_run1.txt | regex theta1 .*opposite_conditional=0\.009 | exactly 1
C05 | output | T5\cl691_direction_reading_answers_gate\sign_probs_cl691_run1.txt | regex theta2 .*opposite_conditional=0\.056 | exactly 1
C06 | output | T5\cl691_direction_reading_answers_gate\sign_probs_cl691_run1.txt | regex theta3 .*opposite_conditional=0\.270 | exactly 1
C07 | output | T5\cl691_direction_reading_answers_gate\sign_probs_cl691_run1.txt | regex theta4 .*opposite_conditional=0\.299 | exactly 1
C08 | output | T5\cl691_direction_reading_answers_gate\sign_probs_cl691_run1.txt | regex AT_LEAST_ONE_OPPOSITE conditional=0\.521 | exactly 1
C09 | output | T5\cl691_direction_reading_answers_gate\sign_probs_cl691_run1.txt | regex AT_LEAST_ONE_OPPOSITE_IN_FOUR_MODELS conditional=0\.947 | exactly 1
C10 | sha | T5\cl691_direction_reading_answers_gate\sign_probs_cl691.py | e471a39175ad381235efd171a72895dce2fbdb14a5a8d81a1c3592cff15a40e9
```
