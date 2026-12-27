# CL1319 | Original HP07 holder on 241 [N01]
Tier 2 - GPU0 is occupied and lifetime exclusion is unproven. Preserve HP07-a01 before P.
Action: none

**HOLD.** No new scientific result. One administrative observation and a PC overlap calculation. No change to reviewed execution code, registration, H, weights, shards, private tables, evaluation or device work. No second observation or watcher [C01][C07][C08][C09][C10][C12][C14][C18][C19][N01].

## 1. Site evidence and first possible handoff

Original administrative request #9669, Dec 17 21:18:01 Taipei, exit 0. C07 is the recorded command, C08 lines 1–13 are the original response and C09 the channel metadata. The host, UID, GPU UUID and three runtime binary digests matched. GPU0 was 99% busy with 20,254 MiB free. PID 1002362 used 6,476 MiB and PID 3356882 used 5,392 MiB. The empty-device condition fails. C01 lines 52–65, C04 lines 59–63 and C08 give no end time for the latter PID or confirmed booking [C01][C04][C07][C08][C09][C14].

The earlier MTR projection plus two hours gives Dec 19 08:17 or 10:47. HP first could use those times only if all scheduling and release conditions are satisfied on GPU0 [C01][C03][C04][C08][C20]. If both jobs are ready and WF needs just O and related receipts, O first moves the earliest HP opportunity to 08:28 or 10:58 plus actual loading, readback and transfer. HP first remains conditional on O being unready or a separate substantive first-read block. Use the latest of actual MTR readback, both exits, acceptance and release, other GPU0 departures, completed O handback if first, and full HP readiness. The interval must cover H, loading, I/O, verification and the entire paired run. The 30.38–30.48 and 56.88 GPU-hour estimates do not bound the full interval [C01][C03][C04][C08][C20].

## 2. Measured limits and custody

The administrative process had 1,021 free of 1,024 soft FD slots. Data and address-space limits were unbounded there. All three visible cgroup levels reported memory.max and memory.high as max. The user cgroup reported 132 of 337,808 PIDs. These are observer values. The reviewed pre-P code measures outer room and uses the authenticated assessment for the other baselines. Retain 10 outer, 17 parent and 7 per child as component floors. Actual inherited and transient FD costs still apply [C08][C14][C16][C17][C18][C19][C40].

Home had 1,318,211,584,000 B and 232,138,572 free inodes. If the full B3 minimum is still incoming on home, physical room after 29,030,141,952 B and the 2 GiB HP floor is 1,287,033,958,400 B before other commitments, placement, indexes and reserves. No disk relocation is indicated by that physical comparison. Each ext4 mount reported rw,relatime. Quota format for user, group and project and own UID/GID limit queries returned ESRCH. The effective residual on the actual output remains unresolved. C33 explicitly disallows treating ESRCH as unlimited [C01][C07][C08][C14][C16][C33][C34].

The holder can restrict its own guest, share immutable projected bytes and defer the three weights. The holder records inspected in C03, C15–C19, C33–C34 and C37 do not demonstrate control over every host writer. In particular C08 has zero effective capabilities and no object-specific evidence of existing writable handles, shared writable maps, hard links, mount aliases or parent replacement. No such objects were queried. Reuse actual original custody coverage by group where it covers all 15 H entries and three weights, their members and ancestors, all writable aliases and descendants until final close. Join its digest to the existing assessment and record. A read-only guest, voluntary scheduling or an instantaneous empty list alone cannot supply this. If authority over any writer is missing, remain before P. No extra seal, copy, new privilege or service proposed [C03][C07][C08][C15][C16][C17][C18][C19][C33][C34][C37][C39].

## 3. Incremental accounting and scheduling

At 21:18 MemAvailable was 118,622,048,256 B. HP partial alone leaves 43,634,332,780 B under strict inequality. One WF read reference leaves 36,490,004,360 B. With retained load3 combo excess this becomes **36,447,775,044 B** versus 39,191,968,068 at 20:58 and 34,342,910,276 at 20:33. Do not add back observed jobs. Credit the possible 113,245,455 B A1 reuse only against actually released, previously charged pages and never twice against the combo excess [C03][C05][C06][C08][C14][C15][C36].

C14 gives all 15 rows. Selected concurrent scenarios below are partial payload estimates in bytes. No HP peak was measured. The original strict budget and the phase check both apply. For a given phase take the greater of the two inclusive HP requirements, then subtract that amount, other net concurrent demand and one byte from effective capacity. Missing intake or reader demand stays unresolved [C12][C14][C20][C21][C32].

| Stage | Selected subtotal | Timing and residual |
|---|---:|---|
| Load 08 | 73,182,834,192 | Two earlier CPU scratch cases. Use the larger of one extra stream and the later combo excess when sequential. Retention across both requires additional bytes [C06][C14][C28][C36]. |
| Three CPU checks | 73,097,568,006 | Adds 4,271,830 per child for selected scratch. Private pages and parsed sidecars still need coverage [C14][C24][C32][C36]. |
| First weight | 73,024,542,020 | Two FP32 parameter copies. Checkpoint stream, metadata and decoded extra tensors are separate [C14][C25][C28][C35]. |
| First paired worker | 74,620,361,364 | Conditional full feed, tag and four output blocks. Menus already charged. Keep model, library, allocation slack and additional objects separate [C14][C20][C23][C24][C35]. |
| First send | 73,116,571,668 | Logical three-buffer payload read adds 36,000 in this phase view. Keep active runtime and queues until release [C14][C25][C26][C28][C29]. |

In C23 singles, the previous O and U remain referenced while the next group returns. Two prior 128-row outputs cost up to 1,849,344 B. The selected host case rises from 18,610,176 to 20,459,520 B. This combines conservative terms across the block, without claiming simultaneous measurement. If entirely additional to the retained WF scenario it leaves 36,427,315,524 B before other costs. C25 still holds ad during send after the model context ends. C28 records completion without deleting that reference. Do not assume early CUDA reclamation. The observed GPU free minus one model, I/O, a dense score array and one byte leaves 20,467,551,719 B before contexts, workspace, reserve and other allocations. Busy-device arithmetic grants no admission [C08][C14][C23][C24][C25][C28][C30][C35][C36].

The three received path payloads and original IPC allowance are already budgeted. Avoid recharging them. The 39,845,888 B observer raw cap follows guest exit. Parsing and surviving pages remain separate. For a WF read with distinct retained O and full RNG storage, remaining strict room falls to 35,296,630,828 B before unpriced costs. Avoid charging overlapping references twice [C14][C15][C26][C27][C29][C31][C38][C40].

Minimal plan for the original coordinator and holder on 241. Complete B3 intake in the projected Dec 18 window if possible. Its allowed 24 hours can overlap the earliest Dec 19 opportunity. Count no new intake RAM only after actual exit and reclamation, or charge supported net live buffers if coincident [C01][C03][C12][C14][C20]. The disk minimum gives no RAM bound. Keep approved CPU reads parallel where residuals allow. Move just an unbounded competing peak outside the uninterrupted HP interval before committing. No change to the active jobs. Before P establish real custody, net quotas, peak bounds and the slot. At release refresh the original outer checks. Actual guest mounts, worker identities, loaded libraries and per-worker FD use are runtime evidence. No provisional P to obtain them [C01][C03][C16][C17][C18][C19][C20][C29][C30][C33][C37].

## 4. Evidence scope

Step zero matched the supplied hashes and adjacent PASS. Changed measurements update dated observations. No historical contradiction was identified. C11 and C13 are the original plans. C12 and C14 cover seven pinned source comparisons, 15 rows, equality and missing-demand handling. C14 scans visible calls 4010–4149. The hit at 4133 is the scan vocabulary. C07–C10 preserve the one site action. Later steps cover local evidence inspection, writing, hashing and document gate [C01][C02][C07][C08][C09][C10][C11][C12][C13][C14][C22][C41][N01].

Section 1 relies on C01–C04, C07–C10, C14 and C20. Section 2 uses C01, C03, C07–C08, C14–C19, C33–C34, C37 and C39–C40. Section 3 uses C01, C03, C05–C06, C08, C12, C14–C40. C11–C14 cover tooling and C41–C43 the discipline and methods. C12 is a PC arithmetic aid only. The reviewed holder and activation interfaces are unchanged [C11][C12][C13][C14][C16][C17][C18][C19][C41][C42][C43][N01].

```claims
C01 | sha | T5\cl_mainline_next_after1318_20261217\NEXT_KEYAN10_AFTER_CL1318_r2.md | 41e5ce7c9434d70adcc6ee22a649d54fe4c88f2f4a71aa194906a96a810a211e
C02 | sha | T5\cl_mainline_next_after1318_20261217\CLAIMS_NEXT_KEYAN10_AFTER_CL1318_r2.txt | a9fdf5e2baaf34cd9b7e2ce091643df4b8012cc0253aaa2ef671dafa549c5eba
C03 | sha | T5\cl1318_keyan10\SUMMARY_CL1318.md | ef8e824d1528e617de9e3107f50a46efb70835004b7397e455402276ac7906a7
C04 | sha | T5\cl_mainline_review_1318_20261217\REVIEW_CL1318.md | 8cf52ea076a1e56b7f3e73f9d140a2a0a4cb51ddc19b03a75019bf891329c0a4
C05 | sha | T5\cl_mainline_review_1318_20261217\CALC_CL1318.txt | 61e1514d79c8a119dc5f0483b0e2029f385590b9e412c5aa3de2e96bdf8389fe
C06 | sha | T5\cl1318_keyan10\work\combo.txt | d987fb94e1b298bac3b219065c8f78762823f9e3fdacdf4a9e9956f27a2209fe
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9669_10.4.42.241\request.txt | 6f9a8f925ca28620c1253faa5719bcdfb46e36adb6713a2bc53ec5cf00b874ec
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9669_10.4.42.241\stdout.txt | f9634132734651b66f53ba54551676c5f1ea7dc48ee8322b9ac1eb7e47199e8d
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9669_10.4.42.241\meta.json | 0fca9520fced85944f49a98bcecc41265bee83db21ca3073b7e2ed2a65f2d76f
C10 | sha | T5\cl1319_hp_origin\records\current.txt | b5e5d790873ecd35d78dffcbad61d5d7a6b177896140e63c05141774cfd7f7ec
C11 | sha | T5\cl1319_hp_origin\ADMIN19_PLAN.txt | ea283ea69c5fa12070697e09199aaf7732883d0b3564c91c22681948ad95d294
C12 | sha | T5\cl1319_hp_origin\overlap19.py | ec0b0cfedff06d8824f79ee52897c2706d4e38c2d03a2e2602a32f8b446c52e3
C13 | sha | T5\cl1319_hp_origin\AUDIT19_PLAN.txt | f7422996a140776ea7669cf42a1f3375116c43dcadb4c2b50d78d1769bf67712
C14 | sha | T5\cl1319_hp_origin\records\overlap.txt | b4bf7c9099a113e026dd06f22b1760f1131bc0a8624a7ad9b8948085261872a8
C15 | sha | T5\cl1318_hp_origin\STATUS_CL1318_r2.md | 0a683c7deff3081f55073c1059250b8625e29c9441981c907c0613c2ff4deb00
C16 | sha | T5\cl1318_hp_origin\limits18.py | fe6b7653d22c888abcab107df12946a777c335fbfff85ebeaa35ef13d5f1862d
C17 | sha | T5\cl1318_hp_origin\review18\holder_call.py | a071a3736ae22aea94a78bfb9f8ca27746f2cb651910a7d37aa8a86a3e9cf32a
C18 | sha | T5\cl1318_keyan10\work\reviewHP.txt | bb450e336c56320458ab83e32f4b8d9f7b8421e11565deb01cb56e97c7787973
C19 | sha | T5\cl1318_keyan10\work\reviewCall.txt | c491be9fdb97ed7a6d610dbfcdb675995fc4cc39e29734a2d78f2fdcb5d16c01
C20 | sha | T5\cl1315_hp_origin\phase_handoff.py | 14fcb7efbe1b24baa66a1056cefb7715080e2d62a9a6a88ed864271e56e95bba
C21 | sha | T5\cl1315_hp_origin\records\audit.txt | c10a6c4249a00cbc15390104a8aab26a4c6cdbac1ca7ffaa33c69c02497fe9ac
C22 | sha | T5\cl1312_hp_origin\files.json | 8c465af1acc0f6eb5c144d9060c3780e5eb1f0a95dec39d1664f0f0bb4c36e3a
C23 | sha | T5\cl1306_keyan10\auto\core\pair.py | d8d843b70522f490390bbed6533b92a73e51194730be493dabfd0f447413a947
C24 | sha | T5\cl1306_keyan10\auto\core\policy.py | 23a5ba8b5836c7152aa1700a0ed5150cfb944efdc8da90c59795b6995219def3
C25 | sha | T5\cl1306_keyan10\auto\core\runner.py | ce60e73feee289b3b897364112d44d19632638781c128da44299f93e57776483
C26 | sha | T5\cl1306_keyan10\auto\core\transport.py | cebe670acc79207b28861f44d8377cc407ff9a52bea999b66cffff773e43a892
C27 | sha | T5\cl1306_keyan10\auto\core\observe.py | dd1e1b284a8d2fcc55687a510dba9fd47ffc5a863004b168b8d1e439023a342e
C28 | sha | T5\cl1307_hp_heldout\parent_r2.py | 0e5acd48718825750f4cbfaefa283f4bcd3baec50f0d9669c65c7f8e9d07adf3
C29 | sha | T5\cl1307_keyan10\hp\dispatch.py | 2e4b0504886ddc1d3c6eb7c711d2becce6261f019d3a6957f0dd782cfe699748
C30 | sha | T5\cl1312_hp_origin\changes\cl1307_keyan10\hp\controller.py | a376f784ea3acdbfdd305a2ee80597575d1538e24b2686adc9d1e93c4c01f88b
C31 | sha | T5\cl1312_hp_origin\observer.py | d0500c2bc021f3e5d285cb3993a5c41c8aca23dcb6dd73c6ac32be00bd9c6501
C32 | sha | T5\cl1312_hp_origin\resources.py | f555579f2bebca19a40d01c666db9f8b50a39d51741ad81dc9e763613edfbb5f
C33 | sha | T5\cl1313_hp_origin\operator_inputs.py | f6c2dcc1f3bb6fdcac564b5caaeafefbd7b0a4d6e362445282d53f9f3dba05e7
C34 | sha | T5\cl1313_hp_origin\HANDOFF_CL1313.md | 28b8899d6f4b0c73716e14d842f37eb5753b6d14e5fe915eb550cfa890222418
C35 | sha | T5\cl1313_hp_origin\sizing.txt | 8d8361dd539072cdc187e7d9bd9e987385bdafd42f2088fca7453f71cd2c2a29
C36 | sha | T5\cl1314_hp_origin\partial.txt | b2494097ea282352a65b9a0680735b95c1491ae12d80f8904d73c6bf2dd364a3
C37 | sha | T5\cl1307_keyan10\REQUEST_HP_CL1307.md | 12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672
C38 | sha | T5\cl1316_keyan10\SUMMARY_CL1316_r2.md | 83dc1706ab028fa70a06602b911534504f4f45b5452c7d8568e66e870b93c038
C39 | sha | T5\cl1307_hp_fd_r2\patches\hp07_fd.py | da43f2e62904d57f36c7a55158b4997ff266e0a704ec6be625e0c022ef123597
C40 | sha | T5\cl1316_hp_origin\STATUS_CL1316.md | 17cc5e36d2d48e8c18c384d038f5e086b0d30f8d845eafe326480836c413aaf8
C41 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C42 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C43 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Dated holder status and limits of this handoff
```
