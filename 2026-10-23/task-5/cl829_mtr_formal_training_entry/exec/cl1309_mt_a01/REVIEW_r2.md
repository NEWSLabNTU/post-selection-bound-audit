# MT-CL1308-a01 | CPU origin review request
Tier 3 - Wrong data scope or duplicate access invalidates this attempt. Preserve failures and hold the affected stage.
Action: none

CL635 release, research-core and research-analysis, v6 [C01][C02][C03][N01]. Apply owner lines 1–5 and request lines 10–22 only [C01][C02]. Independent local review requested for the exact PACKAGE.tsv and its 13 files [C04]. No site issuance, reservation, real input access, candidate execution or GPU use in this handoff [N01].

The initial review note failed digest citation binding [C29]. This revision binds the expected map separately for PC review only [C28].

## Review targets

Compare the original calibration, parent and origin to the three revised copies [C25][C26][C27][C09][C08][C07]. Direct dataset indexing selects row zero of both history and mask after hard-link, storage, full shape and dtype validation [C09]. Keep training eligibility, first 30 mask and conditional xy, same-stream calculation and independent zero-tolerance check [C09][C22][C23][C08]. Later acceptance requires the verified closed CPU origin once, with no second origin dispatch [C08]. Require GPU0 release and HP07 and queued WF-O priority clearance under the lease before registering each history and prediction pair [C01][C08]. Keep those processes separate and require closed predictions before the independent pair stage [C08][C10][C20]. Downstream controller, transport and live model evidence remain outstanding [C10][C11][N01].

## CPU entry and acceptance

Review launch_cpu.py with cpu_origin.py, origin241.py, history.py and projection.py [C05][C06][C07][C20][C21]. The operator must authenticate the independent review and site proofs externally, bind their digests to canonical release.json and supply independently verified package and release digests in that order to the 241 interpreter with -IB and the absolute code/launch_cpu.py path [C05][N01]. The two arguments bind bytes only, with no authority to issue a release [C05][N01]. Require exclusive new run root mode 0700, code 0500, exact files and release 0400, approved capacity and stability evidence and a valid time window [C05]. No release file is supplied [N01].

The static input map has 407 entries across 100 roots, including 100 identities, 100 completion records, 100 file lists, 100 H5 files, membership, three orders and three configurations [C06][C17][C18][C19][C24]. Expected scope SHA256 over sorted compact JSON plus LF is 25a39acaf7d36bad6ed7c689d8f2a3906d3bb37a5d80c57067b7f4b48c28ae05 [C28][C06][C17][C18][C19][C24]. Require the original 06 a0016, 07 a0008 and 08 a0004 identities [C07][C11][C17]. Historical bindings do not establish current inventory or per-record training consumption [C11][N01].

Check lock, code, dependency list and isolated no-input probe before the durable exclusive START record [C05][C06][C12]. Only then may the parent inspect input paths and bind the listed regular files individually read-only in the isolated worker [C05]. Reject path aliases, digest drift, wrong order or config, incomplete coverage and any repeated identity input [C05][C06][C07]. Read each raw identity once for private scene and SDC projection, hash file lists without deserialization, hash each H5 on the same descriptor before member traversal and check descriptor stability [C06][C07][C21]. Verify 48379 scenes, 486484 members and 507 physical exclusions, then require exact agreement between independent expected ego keys and observed physical sequence membership [C07][C11][C18][C19]. Actual ego count remains unknown [N01].

Review worker exit 71, parent failure 72, observed process return, exclusive files, private digest checks and closure after success [C05][C06]. Missing or conflicting evidence, signal, unknown exit or partial closure holds the stage without retry [C02][C05][N01]. Only run, host, role, exit, count and closure digest may return from this entry [C05]. Keep original projection, roster and downstream products private [C02][C05][C06][C10].

## Site observations and limits

Logged read-only preflights #9515 and #9516 returned zero [C13][C14][C15][C16]. At observation the root was absent, parent writable, free filesystem bytes 1338361450496, personal quota unproven [C14]. The isolated id probe succeeded and low priority was observed with nice 19 and idle I/O [C16]. The runtime list binds 267 observed paths, including interpreter and system tools [C12][C14][C16]. These observations establish neither full worker isolation nor future dependency immutability [C12][C16][N01]. Hold for exact independent review, actual capacity and source stability evidence, trusted exclusive placement and release binding [C01][C02][C05][N01]. No monitoring, change to MTR06 or other host is requested [C01][N01].

```claims
C01 | sha | T5\cl1309_keyan10\OWNER_CL1309.txt | 4ab66b753f2476a93af6e57ccc06f4f745ee8b97bbefb2358943383f0d14b3c6
C02 | sha | T5\cl1308_keyan10\REQUEST_MTR_T_CL1308.md | 5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a
C03 | sha | T5\cl1308_keyan10\CLAIMS_REQUEST_MTR_T_CL1308.txt | e6fc84f8483c88e990fd0a2747934c2b91a28573b135f67cd92a43c2b81b2afd
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\PACKAGE.tsv | 42ccf8464d5034fa63345190b0ac8f70ec2aece92037a4811c252fafe28deaff
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\launch_cpu.py | e17c45efe49c66541646eb15b7b8f74a413a5ee2d790b8583b081995c5bc307f
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\cpu_origin.py | a8ecf14796cbbc1f6893c7085fc8a0c45b6ac1389b941dfcd0d3d84c410760a5
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\origin241.py | 05a63fe7343fee59f023715b4e1430cbdbe59b90962423b5094405ac94dcc3f4
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\parent241.py | 972b822c5e7b89650c131ab54c9d582e1c453c36b7aceab76e473d970d912f20
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\calibration.py | c37496f5ef0a4447ca7594c9c1c50a9dd0ef2c002f0a8e5f4d454a86a6944efa
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_mtr\SITE.md | a555e85bc169b27eceff8bee4eab41aba96dd0eb60f2bcfb0edb68f242fb4134
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_identity241\DELTA_CL1308_ID241.md | 7aa1f02b5e4278739a02ea29b8a4b499d502836aebee8ed829463082042e591a
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\runtime.sha256 | ceb40b0c084a102b1882fda74e38b7226ef9a863d5597e8910901fcf0746a8fe
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9515_10.4.42.241\meta.json | 3ed8c41c00769f891a8101a5609205cb75a2f45cf2da8ed84e01f73629b70d66
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9515_10.4.42.241\stdout.txt | a48b3721edfaa04bd00f3bcfde2f3fae77289d2c2ae4ec01a4b7123655b7dbeb
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9516_10.4.42.241\meta.json | 88fa73feac9d62f07fc08f76a26c28ef44ce588d2cf8373463679cfa40a0f8d1
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9516_10.4.42.241\stdout.txt | 059b27cec52424f5188da9dbb843cf11f9111635f48d8dbbc6039a430af182bc
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\BINDINGS.tsv | 9bcc1d57cc7d5b704651687eb2eae8ba33bf601d972384db406d50621ed57600
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\ROOTS.tsv | de1128a8f41fe98db3270e5487892eb228cf72044d51369217d21c99a02bcac2
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\IDENTITY241.tsv | 11a159e8ff7cfb1be64f942639c29f665acc766398bf5871e010b2f39ad7dada
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\history.py | 46f08aba655ade38e6a39cc2286e83158f700137f99fd85875305369dc7c9ccd
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\projection.py | 4e267a98eb37c5c47d52917edc926c6e34726ac0e7de596c47bcb08ad6e505fc
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\train.py | df126003eb982fcb1cc83553d3a04d29a15fbcd91e6ac4b5e37f19d50f79d4e1
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\check_train.py | ddf231953aca1ae50789934b6a0d7ea5ccaf12334a1e2890ab89045fbbb879e2
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\read_241_s08_entry.sh | 36ae41b141787708c0564d1e71149b9b3f746a023cb4b63a8142ffdd076cd2ea
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_mtr\calibration.py | f3cc4618d8fcaafb90a3fed9eb58af5986d4bc8be9292b754d4817be8f3fccf6
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_identity241\parent241.py | 81cc205bdac1e977d07c3799f9d7e869e773e7a77391cd595ff779766542f29e
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1308_identity241\origin241.py | 59eb0722467c1efb0df352ffaa4c20c1e793a6fc9e9fb0e7882af827535e1da7
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\EXPECTED_SCOPE.json | 25a39acaf7d36bad6ed7c689d8f2a3906d3bb37a5d80c57067b7f4b48c28ae05
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1309_mt_a01\CLAIMS_REVIEW.txt | c4e227712f669b32b4b87db130d9a27438cd8c4a1584dde25a1e2287a25d745d
N01 | nocode | Scope, administrative limits and remaining conditions
```
