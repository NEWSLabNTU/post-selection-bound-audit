## Overall assessment

**A is a defensible training variant, but it is neither demonstrably harmless nor established as equivalent to upstream training.** The main risk is to predictor quality and to claims about *strong predictors generally*, not an automatic invalidation of comparisons made on the same frozen checkpoint.

I would prefer a middle option: **a pre-specified, seeded permutation of whole roots each epoch, retaining sequential access within each root**. This reduces persistent ordering effects without requiring sample-level random disk access. It does not solve all within-batch correlation.

## Q1. Risks to predictor quality and research claims

### (a) Passing the minimum usability gate

The order is a **plausibly material optimization risk, not evidence that the predictor will fail**. The packet does not support a probability of gate failure.

Three considerations matter:

1. **The blocks are long enough to affect optimization.**  
   Ordinary roots contain approximately 31,000–44,000 targets, or roughly **246–342 optimizer updates** at batch size 128. Root 0001 contributes about 123 updates. Thus, this is not merely a few adjacent correlated batches: the optimizer sees hundreds of updates from one restricted recording population before changing roots. Root-local shuffling reduces recording-by-recording ordering, but does not make these updates representative of the entire training population (B4; A2).

   Also distinguish the two meanings of “batch”: a storage root contains approximately 30 recordings; a **128-sample minibatch draws from that pool**, not necessarily from 30 distinct recordings. Shared recordings, vehicle-days, and possibly anchors can induce correlated gradients. The composition table cannot establish the actual within-minibatch correlation.

2. **The distributional differences are real but not extreme on the supplied summaries.**  
   Every root contains all four cities. Excluding the unusual first root, Las Vegas shares range from 58.2% to 69.8%, versus 63.2% overall. This is much milder than training sequentially on city-pure datasets. Nevertheless, individual roots contain only 4–8 distinct recording dates, and later roots generally move toward later dates (B4).

   The dates overlap substantially: this is **not a clean chronological curriculum**. Conversely, city shares and date ranges do not rule out differences in motion, traffic density, maneuver frequency, or recording conditions.

3. **Repeated terminal-root exposure can affect the saved predictor, but the LR schedule is decisive.**  
   With the asserted order, root 0020 always supplies the final updates before checkpointing. Adam’s state and the parameters carry the preceding optimization history; equal sample counts per epoch do not make order irrelevant.

   However, one should not assert substantial epoch-100 recency without knowing the scheduler. If it steps once per epoch as apparently intended, then after all five milestones:
   \[
   \eta = 0.00075\,\gamma^5.
   \]
   For illustration, this is \(7.5\times10^{-9}\) for \(\gamma=0.1\), but \(2.34\times10^{-5}\) for \(\gamma=0.5\). Those imply very different late-training behavior. **Neither gamma nor the scheduler’s effective stepping configuration is attached** (B3; B7).

   Small late learning rates can reduce late-epoch recency, but cannot establish that early high-LR ordering effects have disappeared. Nor does “100 epochs” alone establish sufficient optimization.

The proposed epoch-100 primary rule has a useful property: it avoids choosing a checkpoint by dev performance. But it consistently samples the same position in the root cycle. Keeping all 100 checkpoints does not remove this issue because all are taken at that position. **The rule must first be formally ratified: the attached authority is only a draft** (B6f–g).

### (b) Validity of policy comparisons and broader claims

**Same-predictor comparisons remain meaningful.** Provided policies use the same frozen checkpoint, windows, scoring frames, and appropriate evaluation boundaries, training order is not a *between-policy training confound*. Fixed ordering does not itself introduce future-ground-truth leakage or invalidate a paired comparison.

But quality effects do not necessarily “cancel.” For example,
\[
G_\pi(\theta)=L_{\mathrm{baseline}}(\theta)-L_\pi(\theta)
\]
is a valid gain for predictor \(\theta\), while changing the training order can change \(\theta\), and therefore change the gain, oracle headroom, and even policy ranking. An inadequately trained predictor might be unusually sensitive—or unusually insensitive—to agent swaps.

Consequently:

- **Conditional claim:** “These policies achieve these gains on this frozen, specified predictor” can remain valid.
- **Strong-predictor claim:** “Substantial headroom persists on strong prediction models” requires training-quality evidence beyond the minimum gate.
- **Broad negative claim:** “There is no meaningful headroom” is particularly vulnerable to inadequate training.

This is exactly the distinction in B6a, lines 148–150: the gate excludes clearly failed models; it does not establish proximity to strong reference performance. Passing it is necessary for the formal study, not sufficient evidence of training adequacy.

## Q2. Options, costs, and remaining risks

First specify what “global shuffling” means. **One fixed global permutation** and **a fresh global permutation every epoch** are different interventions. In the table, B means the latter.

| Option | Cost and I/O implications | What it fixes; residual risk |
|---|---|---|
| **A. Keep fixed root-blocked order** | Least implementation and validation work; retains the demonstrated locality for the order used in repacking. | Retains long root blocks, repeated minibatch neighborhoods, and the same terminal root. Defensible with limited claims and disclosure. |
| **B. Fresh global sample permutation each epoch** | Entry/sampler change, determinism and resume testing; potentially expensive random reads on the HDD. Your estimate implies **3–6 additional run-days across three seeds**, but that estimate is not validated by the attachments. | Strongest mixing of roots and recordings; removes persistent block position. Does not guarantee better prediction or eliminate correlations inherent in the dataset. |
| **Middle 1: permute whole roots each epoch, scan each root sequentially** | Small custom-sampler change; only about 20 root transitions per epoch, plus normal worker prefetch behavior. Expected to preserve most locality, subject to a benchmark. | Reduces fixed chronological progression and “root 0020 always last.” Retains root-homogeneous minibatches and hundreds-update blocks. The final checkpoint still ends on one particular root. |
| **Middle 2: coarse sequential chunks, optionally with a RAM shuffle buffer** | Read large contiguous chunks in a pre-specified mixed-root order. More seeks than whole-root scanning, but far fewer than sample-level random access. Buffering adds RAM, copies, and deterministic-order engineering. | Shortens blocks. Mixing samples from multiple chunks before batching can improve minibatch diversity. Merely shuffling completed minibatches cannot do that. |
| **Middle 3: one offline global permutation, then repack in that order** | Another full rewrite, storage/accounting approval, identity/content verification, and index changes. Sequential reads afterward. | Removes root blocking and improves minibatch diversity while retaining one fixed global order across epochs. It does not provide epoch-wise reshuffling. |

### What can be done without random access?

A whole-root permutation preserves **sequential reads within each root**, although root transitions are still seeks. A coarse-chunk scheme trades a bounded number of seeks for better mixing.

If the requirement is literally one unchanged sequential stream through all data, a shuffle buffer can help, but **a small buffer cannot substantially mix roots that are 30,000–40,000 samples long**. Useful cross-root mixing requires retaining enough samples across boundaries, reading from several roots, or changing the physical layout. There is no small-buffer equivalent of unrestricted global shuffling.

For any block or chunk scheme, retain exact once-per-epoch coverage. Do not accidentally replace target-proportional sampling with equal-root oversampling.

### Two practical caveats

- **Benchmark the alternatives rather than assuming all locality disappears.** The repack pilot and prerun strongly support the value of locality (B6d–e). The old full epoch also shows a large between-batch component (B5). But the supplied measurements do not establish the penalty for a particular alternative order. The 20,000-sample prerun is not a full training epoch, and B5’s “within-batch” time is explicitly **not isolated GPU-kernel time**. A bounded read-only benchmark with matched workers and cache conditions is appropriate.
- **Check the follow-up seed plan now.** If `np.random.shuffle` is driven by each training seed, seeds 20261007 and 20261008 may produce different intra-root orders from the one used for repacking. Then even A may lose locality on follow-ups. Either freeze an explicit data-order manifest independently of model randomness, or account for per-seed layouts/orders. Disclose which randomness the three-seed experiment actually varies.

Deterministic training does **not** require identical sample order every epoch: a seeded, epoch-indexed schedule can be reproducible.

## Q3. Is the upstream interpretation correct?

### Single path, without distributed sampler replacement

**Broadly yes, subject to the unshown indexing code.**

B2 shows a shuffle of that path’s `file_list.pkl` entries during dataset loading. B1’s DataLoader omits `shuffle`, whose ordinary default is false. If:

- the shuffled entries map to the training index order;
- that order is retained;
- the dataset is not rebuilt or reshuffled between epochs; and
- no framework replaces the sampler,

then a single path produces **one global permutation at construction, replayed each epoch**.

With multiple paths, the analogous result is root-local permutations concatenated in path order. However, B2 stops before the code that combines the per-path results. Verify the remainder of `UNI/datasets/base_dataset.py`, including its index construction and `__getitem__`, and any overrides in `autobot_dataset.py` or the project’s tracking wrapper.

Four workers with ordered delivery do not themselves reshuffle a map-style dataset’s requested index sequence. `worker_init_fn: null` is not evidence either for or against sampler reshuffling.

### Upstream under Lightning DDP

**Do not assume the fixed-order conclusion carries over.**

B1 explicitly selects `strategy="ddp"` outside debug mode. In standard Lightning releases, distributed-sampler injection is enabled by default. For training, Lightning commonly constructs a `DistributedSampler` with shuffling enabled and calls `set_epoch(...)` each epoch—even when the originally constructed DataLoader used a `SequentialSampler`.

With `shuffle=True`, PyTorch’s `DistributedSampler` uses an epoch-dependent permutation. That permutation acts over the dataset indices and can therefore undo root blocking at the sampling level.

Thus, the usual answer is:

> **Upstream non-distributed loader: potentially one fixed construction-time permutation. Upstream Lightning DDP: ordinarily an additional epoch-varying distributed permutation.**

The exact installed version and configuration must be checked; the packet gives the PyTorch version, not the Lightning version.

### What to inspect

1. **Installed Lightning version and `Trainer` defaults**
   - `use_distributed_sampler`, or older `replace_sampler_ddp`;
   - distributed-strategy detection, including behavior for single-process DDP.

2. **Installed `pytorch_lightning/trainer/connectors/data_connector.py`**
   - loader preparation and sampler replacement;
   - `_requires_distributed_sampler`, `_resolve_sampler`, and `_get_distributed_sampler`, or version-equivalent functions;
   - how training `shuffle` is determined.

3. **Installed Lightning fit-loop code and sampler utility**
   - typically `pytorch_lightning/loops/fit_loop.py`;
   - the call to `set_epoch`/`_set_sampler_epoch`, whose utility location varies by version.

4. **`torch/utils/data/distributed.py`**
   - `DistributedSampler.__iter__` and `set_epoch`.

5. **Project runtime**
   - log the effective sampler **inside the fitted Trainer**, after framework preparation, not only in a prerun loader;
   - record `shuffle`, seed, epoch, rank/world size, and an identity-order digest for two epochs.

The prerun `SequentialSampler` record supports the authors’ reading of this project, but by itself does not prove the post-preparation formal-training sampler (B6d).

## Q4. Registration and pre-specified diagnostics if A is chosen

### Suggested deviation-registration wording

After resolving the bracketed details, I would register substantially the following:

> **CL110-A: fixed, root-blocked training order.** Training traverses the 20 declared roots in their manifest order, including the designated `-r2` replacements. Within each root, the training index order is generated once by [specified procedure and data-order seed] and frozen in [manifest and SHA-256]. The same concatenated order is used every epoch, with no epoch-wise sampler reshuffling. The effective training loader uses [verified runtime sampler], batch size 128, `drop_last=False`, and ordered delivery. H5 repacking changes physical layout only; identity and content equivalence are documented separately.
>
> This differs from a single-path construction-time global permutation because minibatches and long update sequences remain restricted to one root. It also differs from upstream DDP if the verified upstream Lightning configuration applies epoch-wise distributed shuffling. The attached root-composition table documents city, recording, and date composition, but does not establish equality of all relevant distributions.
>
> This choice preserves measured sequential-read performance. It may affect optimization, checkpoint quality, oracle headroom, and policy gains. All confirmatory policy comparisons remain conditional on the same frozen predictor and common evaluation population. Passing the minimum usability gate is not claimed to establish training optimality or generality to stronger predictors.

The registration should additionally bind:

- the exact identity/order manifests, code and software versions;
- the cross-seed order policy and resume behavior;
- the actual scheduler gamma, stepping interval, and LR sequence;
- the formally approved primary-checkpoint rule;
- the diagnostic plan and restrictions on using diagnostic results.

**Do not silently register 705,832 as identical to the frozen 705,826-target population.** Reconcile the six extra entries by logical identity and explain their origin before asserting exact coverage. This is a provenance issue independent of the shuffle decision (A3; B6c).

### Cheap diagnostics to freeze now

**1. Identity, order, and configuration audit**

Before formal training, verify:

- exact sample coverage and multiplicity;
- root counts and boundary positions;
- effective sampler and order digests across epochs;
- restart/resume order consistency;
- follow-up-seed behavior;
- actual scheduler settings and the determinism controls claimed by the missing D-17.

These are implementation checks, not outcome-dependent model selection.

**2. Primary-checkpoint usability and stratified quality**

After training, apply the prescribed gate without changing its thresholds or references (B6a). Reuse the predictions to report:

- overall Top-1 ADE and minADE@6;
- the same metrics by city and pre-defined calendar-date bins;
- sample and vehicle-day counts, with pre-specified sparse-stratum handling.

Retain vehicle-day clustering for uncertainty estimates. These strata can reveal uneven quality, but cannot identify training order as its cause.

**3. A fixed checkpoint sensitivity panel**

Pre-specify a small panel, for example **epochs 10, 50, and 100**, evaluated only after training on an identical fixed diagnostic population. Report all three; do not promote the best checkpoint to primary.

This can reveal large quality changes or little progress after LR decay. It cannot establish within-epoch recency because every saved checkpoint is at the same root-cycle endpoint.

**4. Optional direct endpoint diagnostic**

If a small additional artifact is permitted, save a diagnostic-only parameter snapshot immediately **before root 0020 in epoch 100**, and compare it with the final snapshot on the same fixed probe set. Evaluate after training; neither snapshot changes the primary rule.

This tests the immediate effect of the final root at that learning rate. A small difference does **not** rule out ordering effects earlier in training.

For a root-level training probe, sample identities in advance and distinguish it from dev evaluation: dev samples do not naturally belong to the training storage roots. Root-specific training errors are confounded by difficulty and memorization.

**5. Reuse the planned policy evaluations**

Pre-specify reporting of baseline quality, absolute oracle headroom, and absolute policy gain by seed and a small fixed set of strata, such as city. Report all required seeds, not only successful-looking ones. Define ratio handling when headroom is small.

These summaries need not require additional oracle searches if they reuse the already planned evaluations. They assess stability of the conditional findings, not whether A caused any observed behavior.

Finally, pre-specify the response to failure: a failed primary checkpoint is reported as failed/weak under the protocol, not replaced opportunistically by a retained checkpoint. None of these diagnostics substitutes for a controlled order ablation if the eventual claim requires one.

## Recommendation

**Other: use a pre-specified, seeded whole-root permutation each epoch, with unchanged, manifest-frozen intra-root read order.** It addresses the avoidable repeated chronology and “same root always last” effect while preserving sequential access within roots, and should cost far less I/O than sample-level global shuffling; verify that expectation with a bounded benchmark and validate exact coverage and resume behavior. Register the remaining root-level correlation and retain the conditional-claim safeguards above. If that narrow change cannot be validated before launch, **A is an acceptable fallback**, whereas the packet does not justify requiring B or treating its estimated cost as established.