# External research review request: raw-waypoint training instability in a preregistered study

Please act as a senior ML reviewer (NeurIPS/ICML level). Start from the assumption that the work is broken somewhere — your job is to find where. Be adversarial. Trust nothing the author tells you — verify everything yourself against the attached raw evidence and source code.

The author of the attached diagnosis and option drafts is a Claude model (Anthropic) working with a Codex executor (OpenAI). You are asked as an independent cross-family reviewer. The author has a tentative preference (stated in one attached review); do not defer to it.

## Context

- Preregistered study (contract `SF-OBS-BOUNDARY-20261026-v1`, attached). Confirmatory claims are **relative comparisons between heads** (raw waypoint regression vs. output-only decoding through a frozen trajectory VAE decoder, plus a joint head) on a shared "native" Wayformer-style backbone re-implemented from captured original source.
- Before the confirmatory grid, an A4 calibration pilot must train one raw-waypoint run and one output-only run (seed 1001, lr 3e-4, H = 19,200 updates, batch 32, AdamW wd 1e-4 eps 1e-4, OneCycleLR per step with default pct_start 0.3, grad clip L2 = 5.0, fp32) to choose the shared update count U. The registered U rule needs both calibration curves.
- The raw-waypoint calibration has now failed twice:
  1. A diagnostic run diverged in the OneCycle decay phase: recurring gradient-norm spikes from step ~12,300 (lr ≈ 1.6e-4), an episode up to 8e15, partial recovery, then a total-norm overflow to inf at step 14,676 (lr ≈ 7.6e-5) with every gradient element still finite. The registered `error_if_nonfinite=True` made it fatal.
  2. After an approved amendment aligning non-finite handling with the original Lightning behaviour (overflowing total norm → gradients scaled to zero, optimizer and scheduler still step; non-finite element → fail-stop), the rerun zeroed 1,087 steps and then failed at step 9,560 (lr ≈ 2.45e-4) on a non-finite gradient element.
- A fixed-snapshot replay from step 14,400 (same batches) did **not** deterministically reproduce the explosion: dropout off gave no spikes; 3 of 4 dropout-on seeds gave recovering spikes; one seed gave a sustained 1e12 episode. Observed spikes were single-sample events concentrated in the interaction Fourier embedding (learnable frequencies) and the first two encoder attention blocks. Roadgraph attention logits sit around 4.4e4 at all times (unnormalised metric inputs). A CUDA fp32/fp64 health check exceeded its threshold, so precision is undetermined.
- A source audit found the native implementation faithful to the captured original in input scaling, learnable Fourier frequencies, dropout and masks. The registered training recipe differs from the original in OneCycle cadence/peak, batch size and TF32 setting (registered deliberately earlier).
- Preregistration constraints: one retry for infrastructure failures only, "never because of results"; every grid trial, failed or not, counts against the budget; the raw grid is lr ∈ {1e-4, 3e-4, 1e-3} × 3 seeds with LR selected by mean V0 ADE; "failed required jobs" make a confirmatory contrast indeterminate.
- The user has already decided to adopt Option A (persist the best V0 checkpoint and curve at every validation, allow U from the common certified prefix). The open decision is whether to add a stabilising change, and which.

Pending evidence: the per-event log of the 1,087 zeroed steps (first overflow step, frequency, top-10 parameters per event) will be retrieved separately; it is **not** included here. Say how your recommendation would change depending on what that log shows.

## Questions

1. What is the most likely mechanism of the instability, given the evidence? Which parts of the attached diagnosis are unsupported or wrong?
2. Evaluate each candidate as a stabilising change for this study: B (per-epoch OneCycle with 2× peak), C (fp64 total-norm reduction), freezing the learnable Fourier frequencies, normalising input coordinates, lowering the learning rate or per-module learning rates, QK-normalisation or similar attention fixes, and any other option you consider better. For each: expected effectiveness, departure from the original, implementation risk.
3. For each candidate, how would it affect the validity of the confirmatory **relative** comparisons between heads, and what must be disclosed? Could it affect heads differently?
4. What is the minimal, defensible protocol change you would recommend? Or would you recommend no stabiliser (Option A only)? Justify against the risk that raw trials fail more often than output-only trials and confound the comparison.
5. What cheap evidence (ideally from the pending zeroed-step log or a short targeted run) would best discriminate between the candidates before committing?

=== SCOPE LIMITS (these bound what you PROPOSE, never what you look for) ===
Report anything that is actually wrong. Keep proposals within this study: do not propose changing the research question, confirmatory hypotheses, data roles or the test split. Do not grade the author's process; assess the science and the evidence.

## Output

Answer in Chinese. Structure: (1) mechanism assessment, (2) per-candidate table, (3) effects on conclusions, (4) recommendation with conditions on the pending log, (5) discriminating evidence. Mark every claim as either verified against the attached files or your judgement.
