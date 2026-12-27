# CL1254A | MTR WOMD on 139

Tier 1 - Incorrect pairing would invalidate this diagnostic. Retain original evidence and withhold scientific use.
Action: none

Research-core and research-analysis, CL635 release, v6. CL1254A r2 and the owner decision govern this work. No labels, scoring, fitting, new formal ledger, registration change or other host [C01][C02][N01].

## Historical integrity and coordinate discrepancy

CPU exit 0. The two lines below match the 139–139 rows of C07 in windows, actions and changed winners. Per-file hashes, provenance, original window and action order, checkpoint, input and edited tensor identities passed. The merged 08 manifest establishes the split. No 133 prediction shard was used [C03][C04][C05][C06].

| Seed | Windows | Paired actions | Above 100 µm | Above 1 mm | Changed winner | Reach failures |
|---|---:|---:|---:|---:|---:|---:|
| 07 | 5,858 | 3,150,786 | 3,150,785 | 3,150,785 | 1,472 | 0 |
| 08 | 3,645 | 2,031,875 | 2,031,874 | 2,031,874 | 1,148 | 0 |

The unit is one action. Take the largest absolute x or y component difference across the 64 matched queries and first 30 frames, subtracting stored values in float64. The largest differences round to 1,698 and 2,468 mm. Neither extreme changed the winner. A large difference in any query does not establish the displacement of the winning trajectory. The coordinate requirement fails for both subsets [C03][C04][C06][N01].

Both sides had finite outputs and probability sums within 1e-6. Every stored winner matched the lowest maximizing index. One exact tie occurred on the 07 single side. For every change the formal top-two gap was at most twice the largest absolute probability change. TABLE_CL1254A.tsv gives maxima by seed. Each .changes row lists zero-based window and action, window ID, type, slot, candidate, formal and single winners, coordinate maximum in metres, both gaps and maximum absolute probability change. Each .checked row lists window ordinal, action count and both verified shard hashes. The .dc files stay on 139 in /home/thsxw/cl1254_mtr139 as ordered float64 maxima, one per action [C03][C04][C06][C07][C08][C09][C10].

## Four selected cases on GPU0

In each seed the first case maximizes the same-index component error. The second maximizes the formal top-two gap among changed winners. Original order breaks ties. No duplicate or replacement. Both original placements reproduced byte for byte across trajectories, probabilities, kept IDs, kept trajectories and winner. The observed original, single and swapped runs also matched their unobserved counterparts. All 20 comparisons passed. The historical S4b checks were reused [C16][C17][C18][C20].

| Seed | Window / action | Slot in 128 | Earliest observed difference, formal vs single | Full rows / aligned rows | Winner |
|---|---|---:|---|---:|---|
| 07 | 2764 / 12 | 12 | agent.out_mlps.0 | 4065 / 31 | 43 → 43 |
| 07 | 5181 / 511 | 127 | agent.out_mlps.0 | 4096 / 32 | 57 → 6 |
| 08 | 3219 / 453 | 69 | agent.out_mlps.0 | 4096 / 32 | 10 → 10 |
| 08 | 888 / 2000 | 80 | agent.pre_mlps.0 | 67698 / 517 | 6 → 44 |

Every first difference above has 256 columns, float32. Rows represent valid agents after pooling or valid points before pooling. REPLAY_CL1254A.tsv gives full and aligned shapes, first maximum differences and final coordinate and probability effects. The original medium matmul precision, TF32 enabled, deterministic mode and disabled benchmark were recorded [C16][C17][C18].

Exchanging the target with slot 0 preserved the multiset. For these four cases the aligned target showed no difference at any observed module, no change in final coordinates or probabilities, and no change in winner or retained IDs. Moving the row alone did not reproduce the single-action discrepancy here. The formal and single placements differ in both batch size and companions. The observations identify a module boundary, without isolating the causal operation or estimating frequency from these extremes [C16][C17][C18][N01].

The GPU wrapper exited 0. On the host clock 07 ran 12:09:33–12:09:57 and 08 ran 12:10:21–12:10:34. Combined process wall time was 37 seconds. The entire wrapper including verification took 89 seconds, within the shared 30-minute cap [C16][C19][N01].

## Deployment and limits

The two v6 plans that passed were PLAN_CPU_r3 and PLAN_GPU_r3. Earlier CPU drafts lacked a governing reference or pointed one line too far. The first GPU drafts needed a selector citation and clearer scope wording. Their receipts remain alongside the drafts. One source lookup guessed an absent polyline_encoder.py. The actual import points to MTR_utils.py and its hash was included. No change to the original trees [C11][C12][C13][C14][C15][N01].

Strict host-key SSH, exclusive diagnostic files and server tmux on 139. The CPU manifest covers 215 dependencies. Before GPU placement and launch the checks covered 20,734 environment and model entries, five utilities, four history shards and eight prediction shards, plus the CPU manifest. Environment hashes without historical pins describe the current original runtime. They do not reconstruct a past environment independently. Host and PC times are recorded separately. The manifest lists artifact hashes. SSH JSON records bind request, time, result and streams [C11][C12][C13][C14][C15][N01].

Supporting artifacts [C15][C21][C22].

```claims
C01 | sha | T5\cl1254_139_mainline_candidates\DISPATCH_CL1254A_MTR139_r2.md | de1a26eb7e89392894066751992f2487eca9732804880d5dff1294f9ef91ed43
C02 | sha | T5\cl1254_139_mainline_candidates\OWNER_CL1254.txt | 4ca6506e22ee7c6cc997dcaef163799ce1f4e354e74fa6678daef06295ef6697
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\finalcpu_139.out | a9b7ffc3a5c23cbed08092909ee75bb4910533214a5208cece57e0af6c2c4b35
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\TABLE_CL1254A.tsv | b6ad123284a9560a1fa705f61365a0adc0aa889dd9c5f53f343abddb225fb063
C05 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_SOURCES.tsv | 552120e70d9629c131827bb1e42f990168e50ab96273df9e0ff7c2e5717df5f4
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\audit.py | db6f084af1d58d95b9a29f0205a7eafbdbcb47e108e6415102c7d3dd4b7b7e28
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\07.changes | 5a7b34f1a7ab368ae156eef670a652b0ffb2325c2dba7f1a48f1dcf3579cccfd
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\08.changes | f92c84b88fb59730e7115b3325e9cdab434cd8ec33e73ffbf9b1092c3c0e7a24
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\07.checked | 7a0ee6f61c991a1e67765beb081e2a51b245deb72b117ea05dcbfbbcedd0a1e3
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\08.checked | e1ae67429a70dd1820dfe5b4c9111dda8b8d3c8dee4e7abba4aa5b44a9917b7b
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\PLAN_CPU_r3.md | 7fe2d8b0ed61a68123799c428646099702b4300475338ab5ba9322340cb19eec
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\PLAN_GPU_r3.md | 5058adbfdce9a22b8615b32a327bade92e27050791d88a371f942baad25e1fba
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\placement_139.out | db2dd39c35ff8d6924b83d991728e334fa0543d4d538ba00f152f566bebdee94
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\start_139.out | 275fc2c3763b3d11fc7b224ada0278ec54ac843add82e3af78e04bb82a4c77f3
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\MANIFEST.sha256 | 46b08be771f3c38b0486959f27122d7e715ea5812ff23d5152a40c045f563d19
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\finalgpu_139.out | 6ec0872c2ead37128a0a10c705594f44d4a8f07044a581a3fe757efbc064e163
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\REPLAY_CL1254A.tsv | a50ba57f34a9bbc5fd5bdfa0a3c93a6e18cdbe185d46c5e965f07c15174e0331
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\replay.py | aa79fadef1931b96a447c5d0f9557ed90893a0d1c1c15999c2dbe68ad0b15e06
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\gpu2.sh | dc8c04f01b58708fbec7f16cfa6993a553dcaeefe45331ad87befe03eb73fe74
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\selected.json | 179a7a91fea30ffcc8de3304c452509a4b1df51523ba5ba5e1b57020e77607a2
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\CLAIMS_PLAN_CPU_r3.txt | 51dbbe032c6be1e5005fddc9bb9cd75bb93e3996a0d6d014a1682f68a7a25528
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\CLAIMS_PLAN_GPU_r3.txt | eadd60cbb11ab90de6b134cbfb5ea6dd24d7985e88075dd71a6f6e1d96990b03
N01 | nocode | Scope, custody, interpretation and limitations
```
