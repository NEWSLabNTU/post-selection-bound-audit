# MT-CL1308-a01 | Independent CPU entry review
Tier 3 - Excess or duplicate access invalidates the attempt. Preserve failures and hold the affected stage [C030][C031].
Action: none

SUPERSEDED-OK REVIEW_MT_CL1308.md The original verdict identifies the two earlier holds. This CPU delta addresses their fixes [C052][C060].
SUPERSEDED-OK CLAIMS_REVIEW_MT_CL1308.txt The prior receipt authenticates that earlier comparison baseline [C053].

**PASS for the CPU origin entry and the two specified source corrections** under owner lines 1–5 and request lines 10–22 [C030][C031][C032][C060][N01]. This review covers PACKAGE.tsv SHA-256 42ccf8464d5034fa63345190b0ac8f70ec2aece92037a4811c252fafe28deaff [C060]. The original source review and its receipt remain separate [C052][C053]. Local non-sensitive static review using CL635 research-core and research-analysis and v6 [C002][C003]. No candidate import or execution, host connection, private input, deployment, issuance or change to the work under review [N01].

## Binding and path

All thirteen member hashes match [C060][C061][C062][C063][C064][C065][C066][C067][C068][C069][C070][C071][C072][C073]. The three input tables and the history, projection, training and independent calculation sources match the earlier review [C015][C017][C020][C021][C019][C022][C026][C052][C060]. The CPU worker supplies the concrete snapshot proof in place of the earlier abstract flag [C040][C064][C068].

I reconstructed 407 distinct input paths with their expected digests from the tables and the configuration paths in cpu_origin lines 9–10 and 29–42 [C061][C066][C071][C064]. One membership, three orders, three configurations and 100 sets of identity, completion, file list and H5 form the scope. Both sides hash the path-to-digest map using sorted compact JSON and a terminal LF [C064][C067][N01].

- The launcher checks the host, UID, interpreter, flags, exact root contents and directory lock, then checks the package and 267 distinct runtime paths [C067][C072]. Its isolated probe receives no training inputs or output mount and returns before reconciliation [C067][C064]. The runtime list includes the interpreter, bwrap, h5py and NumPy [C072]. This is a listed-file check. The parent also imports the standard library shutil for disk space without a separate shutil entry in the runtime list [C067][C072]. No dependency conflict is apparent on the normal source path [N01].
- Release validation and the exclusive START precede real inputs [C067]. The child receives read-only bindings for the input files, the private output mount and the start record [C067]. It verifies the package, start digest and scope, then calls reconcile once [C064]. Duplicate paths or inodes fail, and a registered root cannot pass the new-root inventory again [C064][C067].
- Each original identity file feeds the hash and two-column projection in one pass [C064][C068][C070]. The completion and file-list checks match the original writer [C054][C055][C064]. The worker hashes H5 bytes on the same read-only descriptor used for the identity traversal, checks descriptor stability and reads scenario and center fields for membership [C064][C065][C068]. This is a file digest followed by member-key access. The one-pass identity JSONL rule is preserved [C031][C064][C070].
- The worker requires full input coverage, 48379 scenarios, 486484 members, 507 exclusions and exact ego reconciliation [C064][C068]. Only after observed exit zero, code revalidation, output inventory, private digest and candidate checks does the launcher create CLOSED linked to EXIT [C067][C064]. A nonzero child exit leads to a hold. An interrupted or uncertain close cannot authorize another attempt [C067][C031].

## Corrections and limits

Both original holds in the source review are resolved in this package [C052][C060][C062][C069]. Calibration lines 35–45 check slot zero and directly slice each H5 dataset at that slot before materialization [C062]. Parent lines 67–70 and 97–120 reject a second origin dispatch, resume from verified closure and check the GPU lease and priority before reserving history and prediction [C069]. The actual GPU entry remains outside this verdict [N01].

No further required source change identified [N01]. Live origin evidence for release authenticity, capacity, isolation, immutable inputs, full 07 configuration, actual counts, exit and closure remains with the authorized executor [C030][C031][C064][C067][C068][N01]. This receipt carries no live execution result or signing authority [N01].

```claims
C002 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C015 | sha | T5\cl1307_keyan10\mtr\ROOTS.tsv | de1128a8f41fe98db3270e5487892eb228cf72044d51369217d21c99a02bcac2
C017 | sha | T5\cl1308_keyan10\mtr\IDENTITY241.tsv | 11a159e8ff7cfb1be64f942639c29f665acc766398bf5871e010b2f39ad7dada
C019 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_mtr\projection.py | 4e267a98eb37c5c47d52917edc926c6e34726ac0e7de596c47bcb08ad6e505fc
C020 | sha | T5\cl1308_keyan10\mtr\BINDINGS.tsv | 9bcc1d57cc7d5b704651687eb2eae8ba33bf601d972384db406d50621ed57600
C021 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_mtr\history.py | 46f08aba655ade38e6a39cc2286e83158f700137f99fd85875305369dc7c9ccd
C022 | sha | T5\cl1307_keyan10\mtr\train.py | df126003eb982fcb1cc83553d3a04d29a15fbcd91e6ac4b5e37f19d50f79d4e1
C026 | sha | T5\cl1307_keyan10\mtr\check_train.py | ddf231953aca1ae50789934b6a0d7ea5ccaf12334a1e2890ab89045fbbb879e2
C030 | sha | T5\cl1309_keyan10\OWNER_CL1309.txt | 4ab66b753f2476a93af6e57ccc06f4f745ee8b97bbefb2358943383f0d14b3c6
C031 | sha | T5\cl1308_keyan10\REQUEST_MTR_T_CL1308.md | 5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a
C032 | sha | T5\cl1308_keyan10\CLAIMS_REQUEST_MTR_T_CL1308.txt | e6fc84f8483c88e990fd0a2747934c2b91a28573b135f67cd92a43c2b81b2afd
C040 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_identity241\origin241.py | 59eb0722467c1efb0df352ffaa4c20c1e793a6fc9e9fb0e7882af827535e1da7
C052 | sha | T5\cl1309_mt_independent_review\REVIEW_MT_CL1308.md | 110cb441cab5678b6e935dd7219960c3c9c0e2fa2ab11ec784e8f0d77462973d
C053 | sha | T5\cl1309_mt_independent_review\CLAIMS_REVIEW_MT_CL1308.txt | 6ec86463abded7c1af57f9700e939694bb3edd2b6e052b67fc8568c838a74d9e
C054 | sha | T5\cl722_mtr_trial_dispatch\supp06_build_train.py | 6de9f356410739ebab3365decb81c120c12498a186ed3cb4a589d519d9219c8b
C055 | sha | T5\cl722_mtr_trial_dispatch\supp06_pack_training.py | 34a330c11b44fe0aa6279fa4d50a17c66808534b6aeca6d582731eb573724475
C060 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\PACKAGE.tsv | 42ccf8464d5034fa63345190b0ac8f70ec2aece92037a4811c252fafe28deaff
C061 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\BINDINGS.tsv | 9bcc1d57cc7d5b704651687eb2eae8ba33bf601d972384db406d50621ed57600
C062 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\calibration.py | c37496f5ef0a4447ca7594c9c1c50a9dd0ef2c002f0a8e5f4d454a86a6944efa
C063 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\check_train.py | ddf231953aca1ae50789934b6a0d7ea5ccaf12334a1e2890ab89045fbbb879e2
C064 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\cpu_origin.py | a8ecf14796cbbc1f6893c7085fc8a0c45b6ac1389b941dfcd0d3d84c410760a5
C065 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\history.py | 46f08aba655ade38e6a39cc2286e83158f700137f99fd85875305369dc7c9ccd
C066 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\IDENTITY241.tsv | 11a159e8ff7cfb1be64f942639c29f665acc766398bf5871e010b2f39ad7dada
C067 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\launch_cpu.py | e17c45efe49c66541646eb15b7b8f74a413a5ee2d790b8583b081995c5bc307f
C068 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\origin241.py | 05a63fe7343fee59f023715b4e1430cbdbe59b90962423b5094405ac94dcc3f4
C069 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\parent241.py | 972b822c5e7b89650c131ab54c9d582e1c453c36b7aceab76e473d970d912f20
C070 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\projection.py | 4e267a98eb37c5c47d52917edc926c6e34726ac0e7de596c47bcb08ad6e505fc
C071 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\ROOTS.tsv | de1128a8f41fe98db3270e5487892eb228cf72044d51369217d21c99a02bcac2
C072 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\runtime.sha256 | ceb40b0c084a102b1882fda74e38b7226ef9a863d5597e8910901fcf0746a8fe
C073 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\train.py | df126003eb982fcb1cc83553d3a04d29a15fbcd91e6ac4b5e37f19d50f79d4e1
N01 | nocode | Independent static conclusion and evidence boundaries
```
