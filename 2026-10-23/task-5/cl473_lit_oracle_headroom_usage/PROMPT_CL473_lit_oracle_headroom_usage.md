# CL473 — Literature search: how are oracle / hindsight selection gains actually used in the literature?

Written 2026-11-21 23:47 (UTC+08:00). For a fresh Codex session. Documents only: no code, no servers. No workflow skill, no sub-agents, no multi-agent orchestration. Write the report in English.

## The question

We need to know, as a matter of fact, **how often and in what way** published work uses a hindsight ("oracle") gain from choosing model inputs as an argument. We do not know the answer. A finding of "rare" or "not used this way" is as useful to us as "common". Do not try to confirm any particular answer.

Definitions for this search:
- *Oracle / hindsight selection gain*: the improvement in a prediction metric obtained by choosing, with access to the ground-truth outcome, which inputs a fixed or trained model receives (which agents / neighbours / context items / tokens / retrieved documents / frames), compared with the model's default input.
- *Use as an argument*: the paper reports such a number and then draws something from it — motivation for building a selector, an "upper bound" on what selection can achieve, a claim that input selection matters, or a measure of how close a proposed method comes.

## Scope, in priority order

1. **Trajectory / motion prediction for driving and pedestrians**: agent or neighbour selection, causal-agent identification, interaction pruning, agent-budget or top-K truncation. Known starting points you should read and classify, not take as the answer: CausalAgents (Roelofs et al.), "You Mostly Walk Alone" (ICLR 2022), "Super Agents and Confounders" (arXiv 2604.03463), "Selective Social-Interaction" (arXiv 2506.18291), Snapshot (arXiv 2409.01971), CBP (arXiv 2104.09959), ASPILin (arXiv 2405.13152), HOIST (arXiv 2312.02467), Co-MTP (arXiv 2502.16589), RDAR, "Beyond Accuracy / Right Results, Wrong Reasons" (NeurIPS 2026, if any text is accessible).
2. **Adjacent fields with the same structure**: retrieval-augmented generation and in-context example selection (oracle retrieval / oracle demonstrations), token or frame pruning in vision and video models, sensor or view selection, feature-subset selection for a frozen model.
3. **Work that questions such numbers**: any paper that corrects an oracle or hindsight gain for selection among many candidates (max-over-noise, winner's curse, search-count-matched nulls, placebo outcomes), in any field. Known starting point: arXiv 2608.18931 (noise-corrected oracle headroom capture).

## What to produce for each paper found

One row per paper: citation with link; field; what the oracle quantity is (what is chosen, from how many candidates, with which ground truth, on which data split); the number reported; **the exact sentence(s) in which the paper uses it**, quoted, with section or page; your classification of the use — (a) motivation for a selector, (b) upper bound for a proposed method, (c) evidence that selection matters, (d) diagnostic with explicit caveats, (e) reported without any claim, (f) criticised or corrected; and whether the paper reports any control for selecting the maximum among many candidates (yes / no / partial, with what).

Only count a paper when you have read the passage yourself. If you could only see an abstract, list it separately as "abstract only" and do not classify its use.

## Summary we need

- Counts by field and by class (a)–(f), with the denominator: how many papers you examined that *could* have reported such a number and how many did.
- For trajectory prediction specifically: is it accurate to say the field "commonly" uses oracle selection gains to argue that input selection has potential? Answer with the counts, and give the strongest two or three quotations either way.
- How many papers apply any max-over-candidates correction, and what they do.
- What you searched (queries, venues, date range) and what you could not access, in `SEARCH_LOG_CL473.json`.

Deliver `cl473_lit_oracle_headroom_usage\REPORT_CL473.md` and the search log, with their SHA-256.
