# CL1259A | MTR WOMD original order receipts
Tier 1 - Misattribution would invalidate the order control. Keep the comparison on hold.
Action: none

CL635 release, research-core and research-analysis, v6. The six original production and verification chains are documented. Retain 08 B with separate A/B reporting. The first unresolved issue is the different-packing coordinate failure on 139 in CL1254A, which excluded B. The main comparison and 1,358 windows remain on hold [C01][C02][C03][C05][C06][C07][C11][N01].

Each row covers 5,858 windows and 148,468 order keys including 5,858 last-slot actions. H-1 precedes O and H-2 precedes O_CERT. Each passed 32/32 windows and 11,603 sampled main actions. Times are host records in UTC+8 on Dec 14, with * on Dec 15. Columns show H pass, queue step start/end and verifier time. SHA-256 prefixes identify HOST_CHECK, verifier, LEDGER and READBACK in that order [C04][C05][C06][C07][C08][C09][C10].

| Seed / claim / GPU | Run | H pass | Step | Verified | SHA prefixes | Original lines |
|---|---|---|---|---|---|---|
|06 / 241-1 / 1|O|06:34:19|06:34:24–07:20:58|07:21:30|0cfb4a0050b2 77c37cf5b59f 983a49a63871 b196572be87f|18–32 [C05][C08]|
|06 / 241-1 / 1|O_CERT|11:59:11|11:59:16–20:42:23|20:46:46|fb567348cce2 695b2815d9e5 369e37417de9 96c7c0422fb2|33–47 [C05][C08]|
|07 / 139-1 / 0|O|21:27:46|21:27:51–21:42:03|21:42:52|2d2755639f5e 92feb2d2c449 8e4817b606c5 4683732e8c88|2–16 [C04][C06][C09]|
|07 / 139-1 / 0|O_CERT|21:50:27|21:50:32–23:15:40|23:20:38|6d8a2299c5ae d56e798f658e cc1d95b6b739 9c56adf6adf9|17–31 [C04][C06][C09]|
|08 / 133-1 / 0|O|21:42:10|21:42:15–23:31:42|23:44:47|38aff38f7458 12117f42194c ce7c9de62c51 be2c0a3b65e0|13–27 [C04][C07][C10]|
|08 / 133-1 / 0|O_CERT|23:39:08|23:44:53–03:40:07*|04:24:20*|86481c33cfa7 227cd7a3e94f 16cc642b7d6a 5a6ee68f0fa9|28–42 [C04][C07][C10]|

The adjacent original files give exact producer paths, full hashes, terminal events and embedded receipts. Binding files give manifest hashes, run starts and the twin's O verification reference. Claims and run identities establish production, including 133 writing 08 to NAS. Only logged administrative reads were used [C01][N01]. Payload identities come from existing records [C04][C05][C06][C07][C08][C09][C10][N01].

- 06 had an argument refusal at 07:21:03 before a comparison result. The later H-2 pass on 241 covers 4 local windows / 2,619 actions and 28 from 133 / 8,984 actions. 07 was local to 139 throughout [C03][C05][C06].
- 08 A [0,3645) from 139 contributed 20 windows / 7,136 actions. B [3645,5858) from 133 contributed 12 / 4,467. The 133 check crossed hosts for A only. The 139 EXTRA_PASS at 21:48:00 crossed hosts for B. Both report 32/32 bitwise matches, zero argmax flips and expected control failures [C06][C07]. See original_139 lines 32 onward, HOST_CHECK_certificate_139 a0bc825cd98f and CERT32_RESULT e53f12dde0d1 [C03][C06][C07].
- CL1150 therefore retains B despite the missing pre-start single check. No replacement. Unsampled cross-host equality remains unknown [C02][C03][C06][C07][N01].

```claims
C01 | sha | T5\cl1259_mtr_womd_first_read_order_handoff\SUPPLEMENT_CL1259A_MTR_ORDER_METADATA_r2.md | 26890c4e69ec484a4a70ac2e4436e21b2ffcf291f27e1112398a52f6b5a954a2
C02 | sha | T5\cl1150_supp01_cl1149_owner_criterion_s08_cert_part_b\SUPP01_CL1149_S08_CERT_PART_B_CRITERION.md | 09294cbbbf4b5644bbb351feacf512b8476a12f78dbc611b3b38cdb3b1cb11d9
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1259_order_receipts\GAPS_CL1259_r2.md | d44a96f1e6ec2edada78b09fa11fbb407017d6a107214611a8f2081a81df47f9
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1259_order_receipts\claim_139.txt | a757c8980d5d060e1c3e7c7c17c196f93e1eb57157e283768124750972b068cd
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1259_order_receipts\original_241.txt | c6239a6a0a3324b4ea239573b843fa70a40a0c73af0caa8c8aff75c35c2865ae
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1259_order_receipts\original_139.txt | c89984898fae88238dfc1618506ae954d6f8de0776a3114d0b98a548ed105882
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1259_order_receipts\original_133.txt | 590ab24bcd152bb7f9205528249fafc3e0d07282ec98c29aee126c29ccdc7599
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1259_order_receipts\binding_241.txt | f489f83f6c3dbce6d8448e351cc61232a6fc20a47e3b4c06ad57fc3bbcd3db88
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1259_order_receipts\binding_139.txt | 3e1c62c3c390e0c5e1c3716cc8e5c370cf8f1914f174cc0bf5d9a7da80757fd2
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1259_order_receipts\binding_133.txt | 1c86f89394ee6b716314a9ca50a1b59367c5d8b33a9a9c7a57263dda110cac3b
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\REPORT_CL1254A.md | e05d8a493eddaadec129ffd3bbe8f147c9e2f2fd6f59d54637059b89acac6edc
N01 | nocode | Scope, hold and limits of sampled evidence
```
