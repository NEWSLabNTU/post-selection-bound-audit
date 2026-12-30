# MTR nuPlan join 3 and the local full-query cache
Tier 0 - a defect costs a local engineering revision, recoverable from the preserved sources and synthetic run.
Action: none
Written 2026-12-29 12:37 UTC+08. Local engineering handoff. [N01]

## Step 0 and decision

1. The first accepted handoff and its adjacent receipt bind the join. The two assigned cache source digests agree with the observed copies. No contradiction was found for this local comparison. The earlier handoff's statement that cache equivalence had yet to be tested referred to that earlier run. The original source and the earlier test drivers were left unchanged. [C01][C02][C03][C04][C05][C09][C12][N01]

## Incremental acceptance

2. Fresh synthetic data went through the original Ledger and the independent CachedLedger adapter. Each of the three systems has both packings and three windows with 156, 63 and 1 actions. The first window includes a partial final formal batch. The same constructed frozen actions feed both paths, with S choosing the final replacement. Metadata matched. All 72 field comparisons matched on dtype, shape and bytes. [C03][C04][C06][C07][C08][C10][C19]

3. The first run exited 0 with empty stderr. Each path consumed its own copy of the same mock targets once. Each produced 232 supplemental records, including 360 donor draws, 1320 action enclosures and 930 legal replacement scalars at the N6 start. The 235 encoded payloads including the main envelopes matched exactly [C10]. In two independent synchronous workers, the original statistics procedure gave identical bytes for the 16 tables and accompanying text. Four preplanned negatives rejected a substituted key, an input digest mismatch, reversed order and a bit flip in an isolated copy. [C06][C07][C08][C10][C11][C12][C18]

4. This evidence covers the small synthetic population, mock persistence and the original statistics routine under a synthetic scale. It does not establish full-development or held-out equality, protection or timing of a real access, usable bands for this small sample, a live memory budget or a storage allocation. This adapter stages complete windows in RAM. The next integration decision concerns a bounded working set and authenticated preflight before any separately authorized use. [C06][C07][C08][N01]

## Premises and tooling

Premises for 1 are C01–C05, C09 and C12. For 2 and 3 they are C03–C12, C18, C19 and the imports pinned by C03. For 4 use C06–C08. C07 generated the local fixture under records/bridge_fixture. C08 specifies the invocation. No mock prerequisite was missing. C05 provided format context and was hashed without executing it. [C03][C05][C06][C07][C08][C09][C10][C12]

Tooling C13–C15 covers the next eleven commands and six file changes from the local Codex session after the first mock acceptance through the incremental test, excluding this scan and report. Direct destructive and remote command tokens had zero matches. The recorded earlier v6 refusal was for the English sentence in the first handoff that lacked a citation inside that sentence. C01 moves the citation into the sentence. The initial refusal and its input remain at C16–C17. Neither testing driver was rerun for that edit. The two statistics subprocesses inside C07 are included by source and by their exit evidence in C10. [C01][C02][C07][C10][C13][C14][C15][C16][C17]

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\HANDOFF_JOIN3_r2.md | c5d526550d352789aebb02a11d8ad0872990096c9e7bd953bfe3020bf3bf7de1
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\CLAIMS_HANDOFF_JOIN3_r2.txt | 039db19c35ca045ce283ace068f959cc7ca55f5a63a0ef6c8623fc08724522fc
C03 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\join3.py | 2a5e1e082a8d8d2ce0b0584e3b572938d4297af0bbb97959066b2afccb6487a9
C04 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\cache.py | 6dd054a5a71d8170683c3ef313a9a08d2cc1e7dbae43a4dbd80986d70801e418
C05 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\accept.py | 8459377ef22f8d741691b3674db82e7e70fbc447c686e42e1905f87f979aacee
C06 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\cache_join.py | 67c541f52df359b5997cc86d06fcf528c79b9252f256ebe3a6d0d356292a5620
C07 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\check_bridge.py | aa56a65acc6575283c49293b671647ef3e9c49de753b5ac7b3cfd9d6a0785ddb
C08 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\ACCEPTANCE_BRIDGE.md | 048b9ab0afda7ff5069f454a3d8dd1f2c07460399505130497abf36175708f68
C09 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\records\bridge_pre.txt | 10dafa5a373de5916acb26c688b3ecbcf88e2404da38c0be5f23ad07bb92b55b
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\records\bridge_first.txt | c74bdda16c425b6cae469cb655632711b8dcaee6f52b00b725499948849f29f7
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\records\bridge_first.err | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\records\bridge_status.txt | ad59b8669312d61e9e6cf9d7ab1e9830bd705d6e0dcf3c74fbf0a8b588a2e7a9
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\scan.py | 531c36cb5712ad08673529835862694315c2538b637d7a455c75adba52714a0a
C14 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\records\session_bridge.jsonl | 4613efdd76a20d2699eba27675f54894d13e4df11270af62db5ec7195445088d
C15 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\records\scan_bridge.txt | 972f65206bba189f4ded66d838a432e4ffb9a629437089b8bd8d87d93418e5df
C16 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\HANDOFF_JOIN3.md | 25f2b2ad48a0832a3e822d1b441743ba22f0504e2626bb851a04a174f240c9f4
C17 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\CLAIMS_HANDOFF_JOIN3.txt | abed3b7c579dee924a6f02d5430ed9bab129855762e5cb66e7561c6277f48696
C18 | sha | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\join_mtr.py | f95ae347b719480fb94897030a7b4099864e3919fe457c85409745017ddfea75
C19 | sha | T5\cl1332_mtr_nuplan_118\exec\heldout_chain\join_r2\code\wfledger\ledger.py | feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567
N01 | nocode | Local task boundaries, limitations and recommendations.
```
