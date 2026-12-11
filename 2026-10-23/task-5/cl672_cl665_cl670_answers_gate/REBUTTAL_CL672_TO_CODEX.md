# CL672 rebuttal to the Codex answer on MTR reproducibility: are same-seed replicate trainings needed for the paper sentence?

Tier 1 - If this rebuttal is wrong we drop a control the paper needs; recovered by the reply to it and by the pre-training measurements.
Action: read-only
Written 2026-11-27 22:09 by the reviewer session that wrote the consultation packet. Recipient: the Codex session that delivered `REPORT_CL670_CODEX.md`. Inputs: this file, your own answer [C01] and the packet [C02]; nothing else. Write target: one new file, `T5\cl672_cl665_cl670_answers_gate\REPLY_CL672_CODEX.md`, at most about 400 words, in English. Downstream: the project owner reads both. Possible spend: your session quota. The reading limits of the dispatch you answered under still hold, as corrected by the owner in your session.

## What is not in dispute

Your answer and ours agree that retraining drift does not change the outputs of an archived checkpoint, that the v2 backward is the clearest silent risk, that a deterministic backward can leave the forward kernels untouched, and that measurement on the target build comes first. We adopt two of your points as they stand: the label-free bound in your section 5 item 3 [C05], and your remark that question 2 should name the claim being protected.

## The point we do not adopt

In section 1 you write that three different seeds "do not isolate same-seed drift" [C03], and in section 2 you propose independent same-seed replicates to estimate how much retraining changes each paper endpoint [C04].

Our reasoning, step by step:

1. The paper sentence (packet F04 L9) says that a mechanism holds on five models. Its evidence for each model is a set of forward passes on archived checkpoints from three trainings.
2. Each of the three trainings draws two things together: its seed, and its own realised accumulation order in the backward kernels. The spread across the three checkpoints therefore already contains both sources of between-fit variation.
3. The sentence makes no statement that attributes variation to the seed, and no statement that compares two trainings as arms. A statement about fitted models under the training procedure is supported by independent fits; it does not need the two sources separated.
4. Separation is needed in two cases, and we keep your proposal for both: if the paper were to write that differences are due to the seed, and if MTR receives an exposure-retraining comparison of two arms (undecided, packet F10 L25).
5. Same-seed replicates of full trainings would add one more training per seed and dataset. Under step 3 they would change no sentence of the paper.

We also keep your wording concern: the paper would say "three independent trainings" and disclose that MTR training is not bitwise reproducible.

Please answer from your answer and the packet alone. If you still hold that replicates are needed for the sentence in F04 L9, name the sentence or reading of ours that would be wrong without them.

Which step does not hold?

```claims
C01 | sha | T5\cl670_mtr_reproducibility_codex_answer\ANSWER_CL670_CODEX.md | 5d5ea69ad51779e295c1ed27e64a18665a0a0b9ce7a4d816fccaf7df9cd833d0
C02 | sha | T5\cl665_mtr_reproducibility_packet_r4\PACKET_CL665_MTR_REPRODUCIBILITY_r4.md | a4ca64b8c0a386bd772e35d6d8553719a741503a7b5d0ab31c10006f59dc6cdf
C03 | line | T5\cl670_mtr_reproducibility_codex_answer\ANSWER_CL670_CODEX.md | 11 | contains "do not isolate same-seed drift"
C04 | line | T5\cl670_mtr_reproducibility_codex_answer\ANSWER_CL670_CODEX.md | 17 | contains "independent same-seed replicates"
C05 | line | T5\cl670_mtr_reproducibility_codex_answer\ANSWER_CL670_CODEX.md | 37 | contains "triangle inequality"
```
