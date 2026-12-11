# Related work (draft, English)

Status: draft for the user to edit. It cites only sources whose cited facts the lead agent re-opened and matched against the page text on 2026-11-10 (`VERIFY_LOG.md`). It makes no novelty claims. Venues that were not confirmed on an opened page are omitted; see `REPORT_LIT_JERRY_V2.md` §10 for URLs. Word count of the body below: under 400 (see the count at the end).

---

**Estimating intervention effects without exhaustive evaluation.** Several approaches estimate the effect of removing or replacing discrete inputs of a frozen model without evaluating every intervention. First-order methods score all interventions from one backward pass. Against an oracle that removes feature maps one at a time, a Taylor criterion reaches per-layer Spearman correlations of 0.58–0.81, and 0.02–0.37 across layers without normalization (Molchanov et al., 2017). Edge attribution patching correlates weakly with exact activation patching (R² = 0.27; Syed et al., 2023), integrated-gradient variants correlate above 0.8 (Hanna et al., 2024), and AtP* traces false negatives to attention saturation and cancelling effects (Kramár et al., 2024). Surrogate methods fit a sparse linear model to random ablations (Ilyas et al., 2022; Cohen-Wang et al., 2024). For most-influential-subset selection, additive rankings can fail even with exact individual effects (Hu et al., 2024; Huang et al., 2024). Zou et al. (2023) use gradients only to propose token substitutions, then select by exact forward passes.

**Search with exact verification.** When each evaluation is deterministic, a surrogate can rank candidates before exact scoring. Graff et al. (2020) recover 87.9% of the top-50,000 compounds after scoring 2.4% of a 100M library, but 51.6–66.8% of the top-100 on a 10k library. Kang et al. (2020) show that proxy thresholds without confidence bounds can miss their recall or precision target up to 75% of the time. Jamieson and Talwalkar (2015) note that, without assumptions, one cannot verify that an arm is best.

**Statistical inference with proxies.** Prediction-powered inference combines predictions on all units with exact labels on a random subset and yields valid confidence intervals for means and quantiles, including in a finite-population setting (Angelopoulos et al., 2023); active and stratified variants reduce the label budget (Zrnic and Candès, 2024; Fisch et al., 2024; Wu et al., 2026). Tang et al. (2020) show that a plug-in estimator of an expected maximum is negatively biased and that bootstrap coverage degrades.

**Agent importance in motion forecasting.** Park et al. (2026) mask each surrounding agent in turn for five forecasters and report, on their project page, near-zero rank correlation between attention and leave-one-out sensitivity (Spearman ρ of 0.003–0.033). Zhang et al. (2022) search for worst-case history perturbations of another vehicle with projected gradient descent and particle swarm optimization. Liu et al. (2024) use exact leave-one-out attributions as the reference for cheaper approximations in language models.

---

## Sources cited above (all verified by the lead agent; URLs in the report)

Angelopoulos et al., 2023, arXiv 2301.09633 · Cohen-Wang et al., 2024, NeurIPS 2024 · Fisch et al., 2024, arXiv 2406.04291 · Graff et al., 2020, arXiv 2012.07127 · Hanna et al., 2024, COLM 2024 · Hu et al., 2024, NeurIPS 2024 · Huang et al., 2024, arXiv 2408.09008 (abstract only) · Ilyas et al., 2022, ICML 2022 · Jamieson and Talwalkar, 2015, arXiv 1502.07943 · Kang et al., 2020, PVLDB 2020 · Kramár et al., 2024, arXiv 2403.00745 · Liu et al., 2024, arXiv 2411.15102 · Molchanov et al., 2017, ICLR 2017 · Park et al., 2026, NeurIPS 2026 (conference page and project page only; paper body not read) · Syed et al., 2023, NeurIPS 2023 ATTRIB Workshop · Tang et al., 2020, ACL 2020 · Wu et al., 2026, arXiv 2601.20251 (abstract and finite-population framing only) · Zhang et al., 2022, CVPR 2022 · Zou et al., 2023, arXiv 2307.15043 · Zrnic and Candès, 2024, arXiv 2403.03208.

## Notes for the user
- "reduce the label budget further" for Fisch et al. rests on one verified statement (300 human ratings matching the classical estimate with 600); for Wu et al. on the abstract's "up to 5×" effective sample size.
- The Park et al. sentence is limited to what the project page shows.
- Graff et al.: the 87.9% figure is for the 99.5M-compound library described in the abstract as a 100M-member library. The lead agent matched 51.6% and 66.8% on the page; that they belong to the 10k library is from the sub-agent's reading of the same page.
- Body word count (whitespace-separated tokens, counted by script): 392.
