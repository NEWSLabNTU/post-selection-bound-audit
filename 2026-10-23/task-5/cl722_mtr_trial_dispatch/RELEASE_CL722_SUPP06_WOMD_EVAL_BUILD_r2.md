# CL722 supplement 06: gate of the progress delivery, and release of the WOMD evaluation-input build (CL250 route, futures cleared on load, history and map fields stored; r2, the file without r2 was refused by the commit check and is void)

Tier 2 - if this is wrong, the WOMD evaluation input carries a future-derived field, or the build is not recorded as a build; the evaluation ledgers of MTR would then rest on a contaminated input; recovered by rebuilding before any ledger is made.
Action: run [C01]
Written 2026-11-30 00:10 by the reviewer. To: the executor session that delivered `DELIVERY_CL722_SUPPLEMENT_06_PROGRESS_20261130.md` [C02]. Owner's ruling on the evaluation build: build on 241, recorded as a build and not a read, no future field opened, shards stay on 241 [C03].

## 1 Gate of the progress delivery

Read whole; my recomputations from its figures:
- **nuPlan batch 0001 on 142.**
  - The three files match at source and destination.
  - The highest wave median of the formal run, 0.40788 s, is 3.6% over the clean baseline of 0.39374 s, inside the 10% guard. The transfer-window median, 0.39572 s, is 0.5% over.
  - Relay 11.74 MB/s.
- **WOMD training, 7 of 100 shards.**
  - 65,794,501,333 B before lzf and 14,266,676,091 B after, a ratio of 4.61.
  - That is 426,444 B per record stored, within 1.1% of nuPlan's 430,971.
  - The full WOMD lzf projection is about 207 GB, which agrees with the 209.7 GB estimated in supplement 04.
- **Extra records.** The 33,455 records exceed the CL211 identity rows by 17 over seven shards; shard 00008 repeats +6.
  - The MTR build emits slightly more training records than the AutoBot cache, about 0.05%.
  - The likely explanation is the CL211 preprocessing skips (69 recorded). That is my inference, not checked.
  - At the end of the WOMD training build, report the extra keys and, for each, whether CL211 recorded a skip for it. This is a disclosure item, not a stop.
- **Pace.** Building one batch or shard at a time is the executor's choice. Up to four workers at low priority per host are allowed if the host's other users are unaffected.

Accepted.

## 2 Evaluation build: method approved, script released

Script read whole (213 lines) [C01]. It does the following:
- It maps each of the 5,858 registered window keys to its converted validation scene, with digests checked against the bound window list.
- Each scene is cleared on load, before preprocessing:
  - track states from frame 21 on are set to zero;
  - dynamic map states are truncated to the first 21 frames;
  - timestamps from frame 21 on are set to zero;
  - the object summary is dropped.
- It runs the native MTR preprocessing and processing with the ego as the one centre (validation branch, start frame 0) and without the future-derived postprocessing.
- It refuses unless each scene yields one sample, with the registered scenario and ego ids, 32 x 21 objects and 768 x 20 polylines.
- It stores the 14 allow-listed history, map and identity fields, lzf, with a digest per record, and on readback refuses any field outside the allow-list.
- It writes start and end entries to an access log in the new task folder.
- It runs CPU-only, at nice 19 and idle I/O, with a 12-hour cap. It writes in its own folder on 241 /home and moves nothing off 241.

This matches the CL250 input route [C04]. The anchor (current frame 20, from start frame 0 with 21 history frames) matches the registered evaluation window.

Released: `womd_eval_history_candidate_241.sh`, SHA-256 b55d0073b7e533866e384fe28ecf4d984a3c54fa6f81fcd06dad1dea1fabd47a [C01], run once.

## 3 Added to the release

1. **Recording as a build.** After the build, append an entry to the published WOMD evaluation access log, the file CL250 used in its own task folder. Use the same form as the CL250 input-cache entries: start and end time, purpose "build, not a read", scenes deserialized, records stored, future fields stored 0, and the digest of the continuation log on 241. Report the appended lines.
2. **A refusal stops the build.** If the native branch drops the ego after clearing (a filter that needs future validity), the script refuses. That refusal is reported. No workaround that restores any future frame is allowed.
3. **For the later evaluation release, not now.** The deployed decoder copies five future-labelled entries even in eval mode. The design page's label-free check, that predictions are unchanged when those entries hold synthetic content [C05], applies to the MTR evaluation forward before any ledger.

```claims
C01 | exec | T5\cl722_mtr_trial_dispatch\records\supp06_20261129\womd_eval_history_candidate_241.sh | b55d0073b7e533866e384fe28ecf4d984a3c54fa6f81fcd06dad1dea1fabd47a
C02 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_06_PROGRESS_20261130.md | 8e9d8e961054a9cbf6bf850945c61a3abaf64292d00f315049b1245f7612a91a
C03 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2322_builds_and_mtr_packing.md | 3 | contains "WOMD 评估输入在 241 上建，照“建不是读”记账，不打开未来字段，评估分片不离开 241"
C04 | sha | T5\cl250_womd_eval_ledger_forward\REPORT_CL250.md | 0b81752d6188024d6f1c6be979a71d838eafa4c27ed35289b895a602a102cbbb
C05 | line | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 131 | contains "五个标签键换合成内容而输出不变"
```
