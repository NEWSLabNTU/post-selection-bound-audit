# MT-CL1308-a02 | Independent review of the proposed CPU replacement
Tier 3 - A duplicate or out-of-scope access invalidates the attempt. Preserve a01 permanently and hold a02 pending approval [C001][C006][C031].
Action: none

**Static repair logic PASS. Issuance HOLD.** This verdict covers CHAIN.tsv 97441f9d1cca3451a9dd8745b2f492aec61b8cd693e02eddf718df1429008079 and code/PACKAGE.tsv a15ac82c86900fdf2607a2ee2e7fc9b8267e2bf668a680d885e37f9fbfd4ed66 [C033][C110][N01]. Owner lines 1–5 allow local correction review. Recovery r2 lines 14–20 remain a proposal [C001][C031][C032]. CL635 research-core and research-analysis, v6 [C002][C003]. I inspected source, templates, historical administrative evidence and metadata commitments on the PC. No live metadata check, server access, training data, private output, candidate execution, deployment or issuance [N01].

## Required before any future activation

The exact package cannot reach input metadata inspection or START. OWNER is unset. The launcher rejects it at lines 12–13, 67–68 and 132–135 even with a filled outer template [C107][C119]. REQUEST still identifies the original scientific scope [C004][C107]. This is an intentional hold for a draft [C034]. The staging template can create the new root and issue can write a release before this guard, so the guard itself supplies no permission to stage or issue [C117][C119][C107].

If the owner approves, bind the new decision and its exact recovery scope while preserving the original scientific constraints [C004][C031][C107]. Refresh the package and its embedded stage digest together, then the change record, chain and corresponding review and release bindings [C107][C110][C116][C117][C118][C119][C033]. The assembler checks the embedded package digest [C118]. A change to the launcher alone would break that binding [C110][C117][C118]. The future activated bytes and external proofs remain unreviewed. No other mandatory correction identified for this draft [N01].

## Source and input checks

- All 21 chain items and the 14 package members match their digests. I reproduced the supplied diff from the original and proposed sources [C033][C110][C116][C014][C015][C020][C021][C029][C035][C036]. Ten package members are unchanged, including three input tables, the training logic, projection, roster reconciliation, calibration and the runtime list [C020][C026][C027][C101][C102][C103][C105][C106][C109][C112][C113][C114][C115]. The changed worker, launcher and parent and the new metadata module are covered here [C104][C107][C108][C111]. Later GPU operation is outside this review [N01].
- I independently reconstructed both 407-entry maps byte for byte. The logical map retains all paths and digests. Exactly 100 identity paths change physical prefix and 307 remain unchanged [C019][C101][C106][C113][C104][C121]. Only the recorded CL829 directory relocation is permitted [C016][C017][C031][C108]. The host checks the literal link target, ancestors, effective permissions, regular nonempty files, logical and physical inode equality and in-scope uniqueness. Other links and unresolvable paths fail. This metadata pass contains no training-content open or sibling listing [C108].
- Authority, full metadata success and release recheck precede exclusive START. A failed count produces PRECHECK before reservation. START binds logical and physical maps and a metadata fingerprint [C107]. The parent rechecks the entire state before individual read-only physical-to-logical binds. In the worker namespace the original names are mount destinations. The worker verifies read-only mounts and the same ordered fingerprint before BOUND and checks each opened descriptor against the registered identity [C107][C108][C104]. Actual link state, namespace behavior, stability and availability remain unknown [N01].

## Handoffs and acceptance

The assembler and placement template agree on fifteen files including the package list [C118][C117][C110]. The issue and collection argument order, embedded observer, launcher phase names and worker marker protocol agree on source inspection [C118][C119][C107][C104][C120]. The outer observer now serializes to bytes before the exclusive binary write [C119]. The no-input probe returns before real input work. ENTERED records interpreter handoff, and BOUND precedes reconciliation. Neither measures how many inputs were read [C104][C109].

The launcher records the observed child status before checking success. It distinguishes setup, worker, protocol, exit-write and closure failures [C107]. Missing markers or interrupted receipt writes can still leave progress unknown [C107][C119][N01]. Acceptance requires the bound supervisor and release, successful parent completion, START linked to a bound zero EXIT, matching CLOSED, expected counts and chronology, and no failed precheck or hold [C120][C107]. Empty or incomplete required receipts cannot close [C120]. No actual exit, roster or successful read is claimed [N01].

```claims
C001 | sha | T5\cl1309_keyan10\OWNER_CL1309.txt | 4ab66b753f2476a93af6e57ccc06f4f745ee8b97bbefb2358943383f0d14b3c6
C002 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C004 | sha | T5\cl1308_keyan10\REQUEST_MTR_T_CL1308.md | 5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a
C006 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\REPORT_MT_HOLD.md | 68f86d6ab6f32de4e9b3981f8a7a93f4ff1bddd260cb0632d7a680f80d2869ed
C014 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\launch_cpu.py | e17c45efe49c66541646eb15b7b8f74a413a5ee2d790b8583b081995c5bc307f
C015 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\issue.sh | 8056ffd9c4fe79e9e4820774754e523e7f75e6320c45845f52edcac451cdc671
C016 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\MIGRATION_COMPLETION_SUMMARY.json | 9048bf53b03a410478f4195ed33c0d938061f1db428bc190f316e10999b96326
C017 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\completion_readback\COMPLETION_READBACK.json | 1eca843df879848b7a6603bbf123865b1d54896b471bbeb08623eda2ef349d7d
C019 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\EXPECTED_SCOPE.json | 25a39acaf7d36bad6ed7c689d8f2a3906d3bb37a5d80c57067b7f4b48c28ae05
C020 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\PACKAGE.tsv | 42ccf8464d5034fa63345190b0ac8f70ec2aece92037a4811c252fafe28deaff
C021 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\cpu_origin.py | a8ecf14796cbbc1f6893c7085fc8a0c45b6ac1389b941dfcd0d3d84c410760a5
C026 | sha | T5\cl1309_mt_independent_review\REVIEW_MT_CL1308_CPU.md | cc5b799f39f2c17a84956be96eb0bb125ff37018cabbbc4bd6e97741e1a9a840
C027 | sha | T5\cl1309_mt_independent_review\CLAIMS_REVIEW_MT_CL1308_CPU_2.txt | 6cb9f9480e6c314ab5c0ce6f0d1fcfcae065722a41046f7b78874f0d956247f0
C029 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\parent241.py | 972b822c5e7b89650c131ab54c9d582e1c453c36b7aceab76e473d970d912f20
C031 | sha | T5\cl1309_keyan10\REQUEST_MT_RECOVERY_CL1309_r2.md | b3dc6f1052f93c67a136fe84ff031002f55fb049821f336581f79d752254e3d7
C032 | sha | T5\cl1309_keyan10\CLAIMS_REQUEST_MT_RECOVERY_CL1309_r2.txt | 23542887e7561970ad1a388a9e126511125db7d520ce424cfa1e16a6c52bc4b0
C033 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\CHAIN.tsv | 97441f9d1cca3451a9dd8745b2f492aec61b8cd693e02eddf718df1429008079
C034 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\REVIEW_A02.md | 4c30f1301abb354e86df1ef87a0db0b56b4303d7d4a94f5cd0165370b5e033fc
C035 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\collect.sh | fec5622051764d8f0f4e1a258842dcf7e1cb6e82286af069ed3bf414c07e51c6
C036 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\stage.template | 913ee3c6803c5327e99d3cdea1a1ab866bb6d4501e6d9944f5f56a3493c371e5
C101 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\code\BINDINGS.tsv | 9bcc1d57cc7d5b704651687eb2eae8ba33bf601d972384db406d50621ed57600
C102 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\code\calibration.py | c37496f5ef0a4447ca7594c9c1c50a9dd0ef2c002f0a8e5f4d454a86a6944efa
C103 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\code\check_train.py | ddf231953aca1ae50789934b6a0d7ea5ccaf12334a1e2890ab89045fbbb879e2
C104 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\code\cpu_origin.py | 415711a75133c7e0a9309f76fe1c0c49501fb25e1a824bdb5cbcc7c887f99bf8
C105 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\code\history.py | 46f08aba655ade38e6a39cc2286e83158f700137f99fd85875305369dc7c9ccd
C106 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\code\IDENTITY241.tsv | 11a159e8ff7cfb1be64f942639c29f665acc766398bf5871e010b2f39ad7dada
C107 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\code\launch_cpu.py | 9ef5e78dbedcc35314700b33f3dd9ec5a3ff6d1a478e486e5d903b6b8f396ee9
C108 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\code\metadata_only.py | 88fb6714f1d4d21a8631a3830e5588bd1e52dfce378e43f9bef8db1a9c09ac14
C109 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\code\origin241.py | 05a63fe7343fee59f023715b4e1430cbdbe59b90962423b5094405ac94dcc3f4
C110 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\code\PACKAGE.tsv | a15ac82c86900fdf2607a2ee2e7fc9b8267e2bf668a680d885e37f9fbfd4ed66
C111 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\code\parent241.py | c087dbe90aafb73f15057a271070c5aa2bd05797d6e5b5a23715655ca812f2d5
C112 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\code\projection.py | 4e267a98eb37c5c47d52917edc926c6e34726ac0e7de596c47bcb08ad6e505fc
C113 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\code\ROOTS.tsv | de1128a8f41fe98db3270e5487892eb228cf72044d51369217d21c99a02bcac2
C114 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\code\runtime.sha256 | ceb40b0c084a102b1882fda74e38b7226ef9a863d5597e8910901fcf0746a8fe
C115 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\code\train.py | df126003eb982fcb1cc83553d3a04d29a15fbcd91e6ac4b5e37f19d50f79d4e1
C116 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\changes.diff | 3340f9302e236a206ba2d60952ada182306b359483cf3f6cc433c9b9196875d9
C117 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\stage.template | 5c5c3e0856a9d0868d79182623cbd53dbb654f6590595d4160b49fb658c3c516
C118 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\call_chain.py | 2b3d63b3461dff8ae2fbc29c759d4dda612aee89acb751f2793bdd118c30fd59
C119 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\issue.sh | 6e6786ca548d5344a12f577fa91e0db3e380e07a41762a25775cd77f5fdf87fd
C120 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\collect.sh | c660c9330a2aa408484c472ef04b51b7f4ab24abd16691a8631be40cc4761fb9
C121 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_repair_local\PHYSICAL_SCOPE.json | 7039cdc8a1ddb96fc30a9e2b302a56e09506276ae4946890a931aaad6f76a358
N01 | nocode | Static review judgment and limits of local observations
```
