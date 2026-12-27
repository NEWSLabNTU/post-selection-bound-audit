# WF-TABLE-CL1308-a01 · proposed one-time request
Tier 3 - Invalid admission could expose a sealed training result. Preserve custody and withhold execution.
Action: none

CL1308 · cl635_skills_release_active · reviewer tools v6 · local source only [C001][C002]

Draft for technical review [C001][C002][C003][C004][C010][C020]. No current release or access [C001][C002][C003][C004][C010][C020]. After accepted WF-T closure, independent review and the exact owner-approved scientific freeze, timestamp and push, request one isolated CPU invocation on 142 by the original training custodian [C001][C002][C003][C004][C010][C020]. Limit it to deriving the three C-train tables and training item 12b from the single existing WF-T archive [C001][C002][C003][C004][C010][C020]. Allow in-memory independent calculation during that invocation, exclusive output creation and administrative receipt collection [C001][C002][C003][C004][C010][C020]. No separate feasibility read, model invocation, training H5, assessment inputs, prior gate values, transfer, formal scoring or automatic retry [C001][C002][C003][C004][C010][C020].

## Production boundary

- Use the reviewed outer parent with `/home/thsxw/cl464/venv310/bin/python -I -B`, an empty CUDA visibility string, isolated stdout and stderr, disabled crash dumps, restrictive umask and no diagnostics [C006][C007][C021][C026]. Bind the interpreter, NumPy with linear quantile support, package manifest and actual imported source paths before access [C006][C007][C021][C026]. Call `cl1308_wf_womd_tables.private.guarded(owner)` once [C006][C007][C021][C026]. No standalone authorization through this source [C006][C007][C021][C026].
- `verified_wft_receipts(WF)` returns authenticated original bytes of terminal.json, administrative.json and public.json in that order from the existing collector [C007][C009][C021]. Authenticate the original start, PID, command, device, outer end, raw exit 0 and byte hashes against the retained records [C007][C009][C021]. Reject holds, missing or ambiguous exits [C007][C009][C021]. No private arrays on the PC [C007][C009][C021].
- `claim_postfreeze_once` must validate the scientific decision for the exact module and addendum, timestamp and push, independent review, accepted WF-T evidence, this separate table grant, exclusive destination and persistent PC claim before any source inventory [C003][C004][C021]. It returns true only after one durable reservation [C003][C004][C021]. A changed scientific digest requires reconciliation [C003][C004][C021]. No live parent or future signatures are provided here [C003][C004][C021].
- Inventory only the three named WF-T entries under `/tmp3/thsxw_wf/womd_v1/wft_cl1306_a01` [C005][C006][C007][C008][C021]. Read RECORDS.npz once, verify its bytes against the authenticated receipts and reconstruct the checksum-list digest [C005][C006][C007][C008][C021]. Never open GATE_VALUES.json or the checksum list [C005][C006][C007][C008][C021]. Validate only the headers of unused ADE members [C005][C006][C007][C008][C021]. Both algorithms consume the same immutable records in memory [C005][C006][C007][C008][C021].
- Root order, accepted row counts, unique (root_index, group) pairs and the archive digest bind the rows [C005][C011][C012][C019][C022]. Original link order within roots comes from the pinned writer [C005][C011][C012][C019][C022]. It cannot be reconstructed from the group names alone [C005][C011][C012][C019][C022]. Preserve it without sorting [C005][C011][C012][C019][C022]. No independent claim of rechecking the original eligibility masks [C005][C011][C012][C019][C022].

## Output and handoff

Use a fresh 0700 sibling `/tmp3/thsxw_wf/womd_v1/wft_tables_cl1308_a01` [C004][C021][C023][C024]. Write one 0600 C_TRAIN_<seed>.npz and one 0600 TRAIN_12B_<seed>.json per seed [C004][C021][C023][C024]. Each table binds exact seed, checkpoint, configuration, model source, epoch, archive, receipts, nine cuts, ten integer counts and ten 30 by 2 signed median corrections in metres [C004][C021][C023][C024]. Close and sync [C004][C021][C023][C024]. The outer owner confirms retained custody via `confirm_closed_private` and preserves the six write-time digests [C004][C021][C023][C024]. Return only run ID, terminal receipt digest and output digests through the administrative channel [C004][C021][C023][C024]. No automatic opening or disclosure [C004][C021][C023][C024].

After further permission, bind the six accepted hashes at final code freeze [C004][C025]. Use `consumer.bound_table` inside the restricted reader [C004][C025]. The independent fast-row count comes from the accepted WF-T v0 count minus below-half count [C004][C025]. Keep the full profiles in-domain [C004][C025]. Only passing seeds can contribute to a later direction handoff [C004][C025]. A small high-speed cell supplies only its count [C004][C025]. Any passing seed with a training or evaluation count at most four makes the pooled direction and P3 reading unavailable [C004][C025]. Never replace a missing seed [C004][C025]. No pooled decision is made here [C004][C025].

## Hold and custody

Absent approvals, stale identity, changed member order, duplicate keys, count disagreement, invalid tiers, nonfinite required values, any correction layer below five, independent disagreement, output conflict or exit uncertainty block acceptance [C004][C013][C014][C015][C021][C023][C024]. Missing acceleration alone is represented by NaN and tier minus one [C004][C013][C014][C015][C021][C023][C024]. It is excluded only from joint cells [C004][C013][C014][C015][C021][C023][C024]. For item 12b every cell of at most four rows contains only its count [C004][C013][C014][C015][C021][C023][C024]. No intervals [C004][C013][C014][C015][C021][C023][C024]. No direction ratio here [C004][C013][C014][C015][C021][C023][C024].

Retain actual parent and child PID, original times, invocation digest, runtime identities, durable claim, input receipt bindings, independent comparison outcome, output inventory and closure evidence and raw outer exit [C001][C002][C021]. On failure the owner locks and preserves the attempt via `hold_without_retry` [C001][C002][C021]. Only a fixed failure status may escape [C001][C002][C021]. The current draft provides no deployment or runnable candidate command outside this future parent [C001][C002][C021].

```claims
C001 | sha | T5\cl1308_keyan10\LOCAL_CL1308_r3.md | f2f604a06f9144e9e1d9b53872a7619b55644d028550d55db1df6c42a692d9a7
C002 | sha | T5\cl1308_keyan10\OWNER_CONTACT_CL1308.txt | c01d3bc12092d0704e38dd0757e1411f15c9de55286834e935bd21ceb64e145e
C003 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C004 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C005 | sha | T5\cl1307_wf_womd_origin\train_private_r2.py | bb7c8cdba0d08dd1badde9554dcbc465083ef07e3892cc34e84c231e58076d34
C006 | sha | T5\cl1307_wf_womd_origin\origin.py | ee8c18bd9d31771118ab35bf8cd8c74acc6843c4c4adcd2f0b470179ba9df1db
C007 | sha | T5\cl1307_keyan10\wft\submit.py | b05e5de79ea8d81897d0b7b64b3b5934abda23af00039c3fbc354a3fc904f06c
C008 | sha | T5\cl1307_keyan10\wft\FILES.json | 002c3dea833534c5d8fba6f27f139d164ae19cd35a387f2eb816cbc5801d5dfe
C009 | sha | T5\cl1307_wf_womd_origin\a01\collect.py | 077ce65935b54f8048d5224f2b3124368827715235afd066cc1a233487baf879
C010 | sha | T5\cl1307_keyan10\REQUEST_WFT_CL1307.md | f6c04fafb92975b5823bee1c31b08598cb35c918396b634b1e9dc6147b22f1cb
C011 | sha | T5\cl1306_keyan10\wayformer\ROOTS.tsv | f954732f842c03020f597de55f0e030416f050ce681bb1d969aec5d1c5b06be9
C012 | sha | T5\cl1306_keyan10\wayformer\MODELS.tsv | 9456d69a76c44c7755af2f802ea2a7e5bd754625966face539bd0c2292c4fadd
C013 | sha | T5\cl254_training_split_bias\code\cl254_core.py | e1457b229ba90e058362e79421c04207270e4c36fcec9d8fe7c874f270171ec0
C014 | sha | T5\cl254_training_split_bias\code\cl243_core.py | 5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8
C015 | sha | T5\cl254_training_split_bias\code\cl247_core.py | 4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db
C016 | sha | T5\cl1308_keyan10\readers\analysis_core.py | 5028de3591189d8d30650ae8c21b05dcdca765c7ecb433ebab6e15df200b8f35
C017 | sha | T5\cl1308_keyan10\readers\native.py | 93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d
C018 | sha | T5\cl1308_keyan10\readers\independent.py | df18666243086be57ede90403b0eafd33d3d13ab18609d461173ca523330e2d9
C019 | sha | T5\cl268_womd_training_ego_bias\SPEC_CL268_v1_1.md | c887c1f8ce6ae3a358327af82cf5fadf2a7a887e1ac3a6bc3948ad8d28c7f3cc
C020 | sha | T5\cl1308_keyan10\CLAIMS_LOCAL_CL1308_r3.txt | 71cf26b493bf9df5462589426c2a8943fe7d90a95c2d832ab0e9c6838a3ca797
C021 | sha | T5\cl1308_wf_womd_tables\private.py | 4316915cf7b10b606d74abc5f93cc6d0c17cb69e4e97bf0ce7aa66ee15cc9731
C022 | sha | T5\cl1308_wf_womd_tables\identity.json | adef77b6931a19193e2e260f8024d814d68a1f92c097a87680c2c988e427f6a9
C023 | sha | T5\cl1308_wf_womd_tables\tables.py | 0a5aef322a1bc7ffe497d9dee71d5e800d4bad501018dbeb03e02903ec812a1c
C024 | sha | T5\cl1308_wf_womd_tables\independent.py | 4bcda6fb1efa102dea7e15ad228f0b885de1e79fed2ae641a44f53ba2cc5d27c
C025 | sha | T5\cl1308_wf_womd_tables\consumer.py | db1f8afda884b0b00bc9859c38ddf4ad02f5d3a3c9770fc3702bea09de9f85d5
C026 | sha | T5\cl1308_wf_womd_tables\__init__.py | 6cfcbb430ec60c62cbac735cf7391e04aadafdfb455db01725ceff109ecb9010
```
