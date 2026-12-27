# CL1259 | MTR WOMD order control – reader handoff
Tier 1 - Missing provenance could attach a comparison to the wrong host. Keep the read on hold.
Action: none

CL635 release, research-core and research-analysis, v6. **Readiness unconfirmed.** This inventory covers authorized PC records only. No SSH, predictions, tests or production. The main comparison and 1,358 windows remain on hold. The unsigned annex changes nothing [C01][N01].

## Where to recover the receipts

Each seed targets 5,858 windows and 148,468 order keys including 5,858 last-slot actions, for both O and its single-action twin O_CERT. These are input counts [C02][C03]. Substitute order or ordercert for X below. Paths are configured destinations, with no assurance of present readability [C04][C05].

- **06** — 241 GPU1, `/home/thsxw/mtr_formal_241/cl1138_gpu1/out/s06_X/ledger`. O finished 148,468 actions on Dec 14 at 07:20:58, ORDER_VERIFIED rc 0 at 07:21:30. CL1166 C46/C47 cite #7665 lines 12 and 1. H-1 is reported, but C41 (#7725 line 28) postdates O and cannot itself prove pre-start binding. H-2 on 241 passed all 32 windows and both controls, host check at 11:59:11. O_CERT started at 11:59:16, with 99,422 actions recorded by 18:39. Terminal verification and receipt file hashes missing here [C06][C07][C08][C09].
- **07 and 08** — for each SS, 139 GPU0 candidate `/mnt/wd/thsxw/thsxw_mtr_womdSS_139_X_20261214/ledger`, 133 GPU0 candidate `/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/sSS_X_20261214/ledger`. One claim covers both ledgers per seed. Neither seed has a complete production, readback or H-1/H-2 chain in this scope. Confirm each original claimant from the 139 order claims and both queue logs. A NAS copy alone cannot identify the producing host. Earlier 133 formal zero controls passed for all seeds (zero_reg_01) [C02]. Their association with the order runs is unverified [C02][C04][C05][C10][N01].

## What actually compared across hosts

Main formal sources are 241 for 06 and 139 for 07/08. Main certificate origins below use zero-based half-open intervals. The fixed reference list uses floor(k × 5858 / 32). Counts below sum its recorded n_actions. They describe sampled main actions, not order keys [C11][C12][C13][C14].

- **06** — 241 [0,718), then 133 to 5858 with internal boundaries 1527, 2371, 3214, 4061, 4977, 5108. The 241 reference receipt records 4 local and 28 remote windows. Thus H-2 covers 2,619 local and 8,984 of 2,718,026 remote keys, all equal. Earlier 133 replay of ordinals 615–618 matched 1,440 keys from the 241 prefix, outside the 133-origin range [C08][C11][C12][C13][C15][C16].
- **07** — 139 throughout the main pair. No second-host full comparison established [C11][N01].
- **08** — A on 139 [0,3645), B on 133 [3645,5858), merged and read back on 139. The reference list implies A 20 windows / 7,136 keys and B 12 / 4,467 of 1,118,911 keys. Actual H-2 coverage remains unconfirmed. B lacked a pre-start single check. The 139 extra check was armed for a 133 claim, with no outcome found. A 133 self-check of B cannot show cross-host equality. Under CL1150 retain B on a full 32-window match, otherwise report a measured mismatch before scheduling replacement on 139 or a single-check-qualified host. Missing evidence triggers neither outcome [C10][C11][C12][C14][C17][C18][C19][C20][N01].

No entire same-packing ledger is established equal across hosts. CL1254A compares different packings on 139 and excludes B. Its coordinate failure does not decide B or substitute for H-2 [C21][N01].

**Remaining work under separate access authority.** Retrieve existing original-host production and verification lines, HEADER, LEDGER, READBACK, SHA256SUMS, ORDER_VERIFIED or ORDERCERT_VERIFIED and both HOST_CHECK.json and HOST_CHECK_RECEIPT.json per ledger. Bind host, GPU, environment, checkpoint, config, start order and paired key coverage. Recover 08 CERT32_RESULT by part plus any extra 139 receipt. No rerun follows from a missing file. CL1124/1132/1133 define the earlier work. CL1259 grants no server access. Retrieval time unknown. Historical estimates for a new twin on 133/139 span 76–159 minutes plus roughly 6–12 minutes for the check, excluding contention changes. No replacement cost assumed [C01][C05][C19][C22][N01].

```claims
C01 | sha | T5\cl1259_mtr_womd_first_read_order_handoff\DISPATCH_CL1259_MTR_ORDER_RECEIPTS_r2.md | 0cabf6a2c67228220296272e9872814bdf8dfacc20d69f396a31805d711213f2
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1123_zero\records\ssh133_01_precheck.txt | e1fbfeda2d5757dca8f6068bd20ed32ae694000aa5b4bf15f11f87ba1f045b3c
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1123_zero\records\ssh139_01_precheck.txt | f9ef6366c6848450c57302ac69fe1257b0f2fdd5cb8986ff1a320ae89a1b4640
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1123_zero\make_config.py | 6a4b8510d462315b9d7ac2290d21a49bd40bd82fbccac899b34735cac6ae6c9c
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1123_zero\zero_queue.py | 26c1cebcbd9641ba0bad8e48ed913ac78de1d4782b94d300529876edd1ec54c9
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\REPORT_CL1166_STATUS_AND_ZERO_R_STOP_20261214.md | 156af0f983589d5a1d860286b1a21624c55a09330716b1ac49e5ccc4c3b99382
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\CLAIMS_REPORT_CL1166_STATUS_AND_ZERO_R_STOP_20261214.txt | 60ade5889373bdc8c9b406511f80ac35fbca75605458be2361b12f0185de73df
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\watch1166_241_1214_1201.txt | 8572d60e7292ef982cb2e0fe1fac5d58a7732e1760047d2d75296d8821367a48
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\w_241_1214_1839.txt | e744a50323b103d83d4752e0d96132904d30090ccec1be46641df5b899c293b8
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\DELIVERY_CL1138_S06_LEG_241_GPU1_20261214.md | 17a79df5de27ea0cce3f3a9cb45f22d82fb7dd258e5ead39bc1a76d272613dd2
C11 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_SOURCES.tsv | 552120e70d9629c131827bb1e42f990168e50ab96273df9e0ff7c2e5717df5f4
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\records\ref\ZERO_N2_WINDOWS_32.json | 48aab957bea83998df2474baa466f941f53720237af1f33ad866544aff7982aa
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\241__s06_certificate__MERGE.json | 170b43c3675032d2d92eaa3d7d49867422ecb8391d10b2a3287299f4972a2e77
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1132_ordercert\make_ref_cert.py | 75af0b3a4355d9872f5166fa397e38f2cecf7369ff038efdc77fbfe48fc9bab9
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh241_05_final_read.txt | c4c261d37482e3c914d240161ec8478b679b06254c20e0d02e222137c47685d5
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\MTR06_CERT_REPLAY_133_RESULT_20261210.txt | 0e331a37ff4a20e0c8880b460a8573f416c5192ba2ab1bcf900b2fdb75fa6b30
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh139_07_cert08.txt | b58b942ab939c00863fe01ed8567847cb572a543217124a7dfc11ac3c43c670e
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ssh139_06_extra_install.txt | 84101f7dcea1e9393d63b3563274ec2920c206ae4d06be8ddace7f77ce656fd1
C19 | sha | T5\cl1150_supp01_cl1149_owner_criterion_s08_cert_part_b\SUPP01_CL1149_S08_CERT_PART_B_CRITERION.md | 09294cbbbf4b5644bbb351feacf512b8476a12f78dbc611b3b38cdb3b1cb11d9
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\DELIVERY_CL1154_S08_EXTRA_CHECK_AND_MOVE_PACKAGE_20261214.md | abbd147d1096784d42155c8da1189f3189eb49480299a9228196b282ac754167
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\REPORT_CL1254A.md | e05d8a493eddaadec129ffd3bbe8f147c9e2f2fd6f59d54637059b89acac6edc
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\records\ESTIMATE_01.txt | 86696937e8f8693d6c50ffa192916eb81872864f32d282aba0ef4d9c79817f46
N01 | nocode | Record limits, outstanding receipt request and holds
```
