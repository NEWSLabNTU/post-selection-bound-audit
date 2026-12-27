# CL1308 | MTR training identity on 241, static delta
Tier 3 - Missing authority or mismatched identity blocks the affected stage.
Action: none

CL635 release, research-core and research-analysis, v6 [C01][C02][C23][N01]. Local source only. The application remains conditional [C03][C24]. No host, actual record, candidate run, issuance or change to previous work [N01].

**Origin correction.** Use the 241 converted_v2 candidate exclusively [C03][C04]. CL829 lines 34 and 58, CL722 lines 67 and 108–110 and CL992 lines 29–33 establish historical location and checks [C20][C21][C22]. Historical basename use grants no new access to identity columns [C20][C21][N01]. The PC tables agree across 100 roots on expected identity digests, membership counts and MTR artifacts, totaling 48379 converted scenes and 486484 reference members [C04][C06][C07]. Physical inventory 486991 equals 486484 plus 507 excluded objects in the historical delivery [C08]. The live inventory and the number of eligible ego records remain unknown [N01].

**Configuration scope.** All three membership and order references match the original production receipt with 486484 rows each [C05][C09]. The 08 independent reference_expected_sha256 remains null [C09]. Local 06 a0016 and 08 a0004 configurations bind seed, data order seed, run identity, epoch 40, anchors, formal WOMD, 32-true and medium training matmul [C05][C10][C12]. All 100 roots in each match by root, artifact, h_count and max_data_num, with zero starting frame [C06][C10][C12]. Their EVO training locations differ from ROOTS. Require immutable equivalence at the requested ROOTS location [C03][C06][C10][C12][N01]. Distinguish frozen_h_manifest from membership_v1 [C09][C10][C12]. For 07 a0008, #9510 establishes config digest, run and order, leaving full per-field validation to the authorized origin [C05][C11][C18]. No inference about historical per-record consumption [N01].

**Increment.** origin241.py binds the three configurations, checks every order against membership, and consumes each of 100 identity files once in the proposed private origin stage [C04][C05][C14][C18]. Derive expected ego membership before traversal, independently compare its physical record mapping in link order, and exclude extras by identity alone [C13][C18]. Commit one private index after all coverage checks. The three brokers and pair readers use that closed projection, with exact sequence and length checks [C13][C15][C16][C18][C19].

parent241.py defines prepare and accept for MT-CL1308-a01, 241, /home/thsxw/mtr_formal_241/mt_cl1308_a01, exact binding bytes and approved package digest [C03][C19]. One origin, then separate history and model processes and a closed-prediction CPU pair per seed. Both requested comparison tolerances are zero [C03][C17][C19]. Administrative output is limited to run, host, role, seed, verified exit, roster count and receipt digest [C19]. Require a separately implemented and reviewed controller, immutable snapshot and release checks, durable one-use reservation, isolated workers and channels, GPU priority clearance, actual exits and restricted export review [C03][C19][N01]. Reject replay, omitted or duplicate members, wrong projection, field drift, key mismatch, unclosed prediction and unknown exit. No automatic retry or alternative host [C03][C18][C19][N01].

```claims
C01 | sha | T5\cl1308_keyan10\LOCAL_CL1308_r3.md | f2f604a06f9144e9e1d9b53872a7619b55644d028550d55db1df6c42a692d9a7
C02 | sha | T5\cl1308_keyan10\OWNER_CONTACT_CL1308.txt | c01d3bc12092d0704e38dd0757e1411f15c9de55286834e935bd21ceb64e145e
C03 | sha | T5\cl1308_keyan10\REQUEST_MTR_T_CL1308.md | 5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a
C04 | sha | T5\cl1308_keyan10\mtr\IDENTITY241.tsv | 11a159e8ff7cfb1be64f942639c29f665acc766398bf5871e010b2f39ad7dada
C05 | sha | T5\cl1308_keyan10\mtr\BINDINGS.tsv | 9bcc1d57cc7d5b704651687eb2eae8ba33bf601d972384db406d50621ed57600
C06 | sha | T5\cl1307_keyan10\mtr\ROOTS.tsv | de1128a8f41fe98db3270e5487892eb228cf72044d51369217d21c99a02bcac2
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_job_241_womd_membership_prepare_v1\womd_membership_spec.json | e9a83c20b12890c41e975c0da978ff328a5e725c40fa647fb1e78248a8daa163
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_WOMD_PHYSICAL_MEMBERSHIP.md | 56d268e92a1aa18adf10ed1bd5ba7ab9d8d63f6785392ece5b2ad76a749c6b37
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_241_womd_membership_full_v1_verify.txt | 05534692d9b32573959ea6e7b0b53242b810c0f762d1b2801f4f65823dd3484a
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\recovery16\observed\6252\MTR_WOMD_S20261006_NAS.json | efdd98f83af87e7253b69a13630ef39fe98d30afc99f5137bb6b4b13d6fb9548
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9510_10.4.42.241\stdout.txt | 1e5e64d50227ff93b896b8f9321fb25f9f58cae73d191843fd7c7732485d6690
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr08_ledgers_139_20261211\s08_r2\config_s08_a0004.json | b89c43346325a79f3722abbe6c8c5701104aea4a18188d5a80c0ff1f6c5bef5b
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_mtr\history.py | 46f08aba655ade38e6a39cc2286e83158f700137f99fd85875305369dc7c9ccd
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_mtr\projection.py | 4e267a98eb37c5c47d52917edc926c6e34726ac0e7de596c47bcb08ad6e505fc
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_mtr\calibration.py | f3cc4618d8fcaafb90a3fed9eb58af5986d4bc8be9292b754d4817be8f3fccf6
C16 | sha | T5\cl1307_keyan10\mtr\train.py | df126003eb982fcb1cc83553d3a04d29a15fbcd91e6ac4b5e37f19d50f79d4e1
C17 | sha | T5\cl1307_keyan10\mtr\check_train.py | ddf231953aca1ae50789934b6a0d7ea5ccaf12334a1e2890ab89045fbbb879e2
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_identity241\origin241.py | 59eb0722467c1efb0df352ffaa4c20c1e793a6fc9e9fb0e7882af827535e1da7
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_identity241\parent241.py | 81cc205bdac1e977d07c3799f9d7e869e773e7a77391cd595ff779766542f29e
C20 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_03_CL829_R2_ACCESS_BLOCK.md | d8e8a1eab5e83bdca27d45f40bda7ea44404a586b1cc06d3d1468727b91eeaa4
C21 | sha | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | d62cdc9a86c55a10b5af327587859481f41dc0f1baf5585065663a7384f643b3
C22 | sha | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 205bfbf986db38dfd77ea5f9fbe9acb9466c451878379b4732dd44af9ca3b53a
C23 | sha | T5\cl1308_keyan10\CLAIMS_LOCAL_CL1308_r3.txt | 71cf26b493bf9df5462589426c2a8943fe7d90a95c2d832ab0e9c6838a3ca797
C24 | sha | T5\cl1308_keyan10\CLAIMS_REQUEST_MTR_T_CL1308.txt | e6fc84f8483c88e990fd0a2747934c2b91a28573b135f67cd92a43c2b81b2afd
N01 | nocode | Evidence limits and pending site decisions
```
