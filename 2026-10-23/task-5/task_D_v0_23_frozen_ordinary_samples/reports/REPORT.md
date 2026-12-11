# D v0.23 frozen ordinary-batch stress samples

The newly approved selection rule has been applied before any ordinary-batch conversion: for every recording within its fixed batch choose the greatest eligible target count, then earliest actual anchor timestamp, then ascending canonical `actual_anchor_token`. No file-order tie break, recording split, membership change or target qualification change was introduced.

Results for batches 2–20: 556 recordings, 556 selected anchors, 17,020 exact targets per model, 520 eligible ego training targets and 556 required scene-level sdc mappings. The two models have separately hashed expected-ID/config bindings; A explicitly establishes identical training qualification for these configurations. Wayformer execution remains disabled and its gate is deferred until before its H5 stage.

The complete 20-batch union still equals A: 69,149 anchors, 564 recordings and 705,826 targets per model. Batches and sample identities are pairwise disjoint. First-batch sample bytes are unchanged (SHA-256 `82844a6c52cd994c16edaa3af07e03bc579ed40af1346dde97a16d14e907dbfb`). Its 292/7/8 counts were not reused for ordinary batches.

Each batch has its own sample, full membership and model-specific expectation files. Their target/ego counts are computed from A, not constants. All twenty batches passed the shared expectation helper and final-entry binding validator. A changed batch-2 sample hash was rejected before services or dispatch.

This is pressure acceptance, not representative population sampling. It cannot estimate overall effects, update ordinary cost means, replace the eventual 705,826-target H5 identity check, or establish independent ego-evaluation qualification.

At this version's creation, ordinary start tokens were intentionally not guessed from anchor tokens. Its review plan explicitly noted the remaining read-time conversion-binding adapter. The later v0.24 package supplies and tests that adapter without changing these frozen sample files; use v0.24's final plan for the combined review.

Initial frozen-plan SHA: `e88931ba7bf737d8e64792650f1e63b704ae752265814686ca39461f87c4676e`.
No server operation, preprocessing, H5 write, production dispatch or training was performed by the sample-freezing step. All production authorization flags remain false.
