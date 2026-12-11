# External research review request (round 2): raw-waypoint training still unstable after the initialization fix

Please act as a senior ML reviewer (NeurIPS/ICML level). Start from the assumption that the work is broken somewhere — your job is to find where. Be adversarial. Trust nothing the author tells you — verify everything yourself against the attached raw evidence and source code.

The author of the attached analysis is a Claude model (Anthropic). You are asked as an independent cross-family reviewer. The author states a tentative preference in the attached analysis (section 5); do not defer to it. You (gpt-6-astra) were consulted once before on 2026-11-07; that earlier answer is attached, and one of its recommendations has since been tested. Re-examine your own earlier reasoning as critically as the author's.

## Context

- Preregistered study (contract `SF-OBS-BOUNDARY-20261026-v1`, attached; preregistration excerpt attached). Confirmatory claims are **relative comparisons between heads**: raw waypoint regression versus output-only decoding through a frozen trajectory VAE decoder, plus a joint replication head. All heads share a "native" Wayformer-style backbone re-implemented from captured original source. The primary C1 contrast is `ADE(output_only) − ADE(raw)`.
- Before the confirmatory grid, an A4 calibration pilot trains one raw run and one output-only run to choose the shared update count U:
  - seed 1001, lr 3e-4, H = 19,200 updates, batch 32;
  - AdamW with weight decay 1e-4 and eps 1e-4;
  - OneCycleLR per update with default pct_start 0.3, so the peak is at update 5,760;
  - gradient clipping at L2 norm 5.0, fp32.

  The U rule needs certified V0 prefixes from **both** runs.
- **The raw run has now failed three times under identical registered hyperparameters.** The facts, the parameter attribution and the code-version differences are in `RAW_FAILURE_ANALYSIS_V1.md` and `ANALYSIS_RESULT_V1.json`; the raw logs are attached. In short:
  - **R1** (diagnostic run, PyTorch default initialization, trainer v3): instability at lr ≈ 1.6e-4 and 1.2e-4 in the decay phase; total-norm overflow and stop at update 14,676 (lr 7.6e-5). Best V0 ADE was 0.301 at update 8,640.
  - **R2** (same initialization and seed, trainer v4, overflow steps zeroed): total-norm overflow on 98% of steps from update 8,455 (lr 2.7e-4); a non-finite element at update 9,560. The validation curve was not retained.
  - **R3** (after the amendment you recommended: the original `init_weights`, plus FP64 total-norm rescaling instead of zeroing; trainer v5):
    - learning was much slower early (V0 ADE 2.11 at update 960, against 0.575 for R1) and 81% of steps were clipped;
    - loss diverged from update ~5,703 at the LR peak;
    - FP64 rescaling ran 43 times, and a non-finite element at update 5,934 stopped the run;
    - best V0 ADE was 0.455 at update 4,800.
  - In the overflow steps of both R2 and R3, the largest gradient sits on `backbone.encoder.blocks.1.tfm_layer.self_attn.in_proj_weight` (865 of 1,087 events and 34 of 43). The interaction Fourier embedding (`pos_emb_interact.freqs` and `to_out`) comes next. This matches the 2026-11-07 fixed-snapshot replay, also attached: single-sample spikes, dropout-dependent and non-deterministic; roadgraph attention logits around 4.4e4.
- **The original recipe differs from the registered one** (`current-wayformer-wayformer.py` lines 167–183, and the original config, which has batch 16, lr 3e-4, 70 epochs and dropout 0.1). The original steps OneCycle per epoch, with max_lr = 2 × lr, pct_start 0.1 and final_div 100. There is no evidence that the original was stable on this dataset.
- **Preregistration constraints:**
  - one retry, for infrastructure failures only and "never because of results";
  - every grid trial, failed or not, counts against the budget;
  - the raw and output-only grids are lr ∈ {1e-4, 3e-4, 1e-3} × 3 seeds, with LR selected by mean V0 ADE;
  - "failed required jobs" make a confirmatory contrast indeterminate;
  - the prefix of a failed run is calibration-only and never enters LR selection or B scoring.
- Any change to the training definition is a protocol amendment decided by the user. Short diagnostic runs are cheap: about 0.17 s per update, so about 26 minutes to update 9,000. Each server action, however, needs a reviewed plan and the user's approval.

## Questions

1. **Mechanism.** Given all three runs, what is the most likely mechanism? Test the author's claims in particular:
   - (a) the locus is encoder block 1 self-attention plus the interaction Fourier embedding;
   - (b) lowering the LR alone is unlikely to suffice, because R1 destabilized at lr 1.2–1.6e-4;
   - (c) the original initialization enlarged gradients and slowed learning, but default initialization also fails;
   - (d) a single run cannot certify stability, because R1 and R2 diverged about 3,800 updates apart under the same configuration and seed.

   Which are unsupported or wrong? Was your 2026-11-07 initialization recommendation wrong, right but insufficient, or confounded by the other R3 changes?
2. **Candidates.** Evaluate each as a stabilizing amendment:
   - QK normalization, or a logit cap, in the encoder self-attention;
   - a separate (lower) LR, no weight decay, or freezing for the Fourier frequencies;
   - normalizing the input coordinates;
   - a lower peak LR or a longer warmup;
   - shifting the LR grid down;
   - the per-epoch original OneCycle schedule;
   - reverting to default initialization;
   - removing dropout in the interaction or attention path;
   - anything better.

   For each, give the expected effectiveness, the departure from the original, the implementation risk, and whether it could affect the raw and output-only heads differently.
3. **Validity.** How does each candidate bear on the confirmatory **relative** head comparisons, and what must be disclosed? In particular, consider the risk that raw trials fail more often than output-only trials and confound C1.
4. **Recommendation.** What is the minimal defensible amendment? How should the diagnostic runs that choose among candidates be designed, given the non-determinism? Cover:
   - number of candidates and seeds;
   - run length;
   - the success criterion, decided before running;
   - what to log, for example attention-logit maxima and in_proj weight norms over time.

   Should the output-only head be included in those diagnostics?
5. **Missed problems.** Is there anything else wrong in the attached evidence or code that the author has missed? Examples: a bug in the loss or target scaling of the raw head, a data issue in specific records, or an interaction between eps 1e-4, the AdamW update and clipping.

=== SCOPE LIMITS (these bound what you PROPOSE, never what you look for) ===
Report anything that is actually wrong. Keep proposals within this study: do not propose changing the research question, confirmatory hypotheses, data roles or the test split. Do not grade the author's process; assess the science and the evidence. Say plainly when something is correct. Do not manufacture findings.

## Output

Answer in Chinese, with this structure:

1. mechanism assessment, including a verdict on each of the author's claims (a)–(d) and on your own earlier recommendation;
2. per-candidate table;
3. effects on the confirmatory comparisons;
4. recommended amendment and diagnostic design;
5. missed problems.

Mark every claim as either verified against the attached files or your judgement.
