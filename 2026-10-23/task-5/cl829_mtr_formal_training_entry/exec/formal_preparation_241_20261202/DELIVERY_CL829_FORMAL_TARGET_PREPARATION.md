# CL829 WOMD formal inputs prepared on host 241

Tier 1 - Target-side preparation and pre-runtime parsing. Errors remain recoverable before the formal launch.
Action: none

All three final configurations passed the existing configuration resolver, flow check, MTR options check and formal application loader on 241. Final configuration, registration, application and receiver-readiness bytes were fetched from the target and verified against their file digests. The existing Tier 2 launch gate remains with review (4) [C01][C02][C03][C04].

| Seed | Final configuration | Target checks |
|---|---|---|
| 20261006 | observed/final/MTR_WOMD_S20261006_FINAL.json | PASS |
| 20261007 | observed/final/MTR_WOMD_S20261007_FINAL.json | PASS |
| 20261008 | observed/final/MTR_WOMD_S20261008_FINAL.json | PASS |

The byte manifest lists the exact target paths, local bundle members, sizes and SHA-256 values for the 11 delivered files. Each configuration binds its corresponding registration, shared formal application and actual PC receiver-readiness receipt [C03][C04][C05][C06][C07].

## Target results and field correction

The target used the accepted archive_entry_r2 modules and checked 236 distinct path/digest bindings, including its 17 entry modules, 99 MTR source/extension bindings, the frozen membership and root records, all three orders, training anchors, import files, site-path file and 100 product certificates [C03]. It also resolved the 100 training directories and existing H5 file paths. The frozen membership count was 486,484. These reads used the real Linux paths [C02][C03].

The actual formal application loader first rejected the candidate stage label mtr_training, because its bound implementation requires wayformer_training. The original application and failure are retained. The repair saved control/womd_formal_application_r2.json with that required legacy label, and rebound all three configurations to its path and digest [C03][C08]. The application’s three rows retain 64 GiB per-seed reservations, a 192 GiB shared cap and the specified sub-reserves. The three configurations’ other recorded changes fill the receiver-ready SHA-256 values [C02][C03][C08][C09].

The preparation kept the local budget backend. The three output roots were absent at the check. The smallest observed target free space was 2,798,474,629,120 B, approximately 2.55 TiB, sufficient for the stated 206,158,430,208 B stage allocation at that observation. GPU 0 matched UUID GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f and PCI 00000000:02:00.0. Its final preparation snapshot showed 28,211 MiB free, with other compute activity recorded. This preparation made no training admission decision from that snapshot [C03].

The target process used the existing CL870 interpreter with site loading disabled for these standard-library parsers. Its final module inventory contained no Torch, NumPy, Lightning or h5py runtime imports. It returned before runtime initialization, model construction or training. The execution and raw command are recorded in SSH 5455, and the file readback in SSH 5456 [C02][C03][C10][C11].

## PC receiver and receipt routing

The actual PC receiver is pc_archive_one_241_formal.py. Its 12,600 s binary-transfer timeout matches the final configuration’s receipt wait. The actual PC imports were Torch 2.8.0+cpu and NumPy 2.0.2. The existing component-digest implementation and replica protocol were imported and their paths/digests recorded. CUDA was uninitialized [C12][C13][C14].

Three empty approved directories are prepared on LAPTOP-70AEVA30, under the existing task archive root.

| Seed | PC replica directory |
|---|---|
| 20261006 | exec/checkpoint_archive/womd_241/formal_s20261006 |
| 20261007 | exec/checkpoint_archive/womd_241/formal_s20261007 |
| 20261008 | exec/checkpoint_archive/womd_241/formal_s20261008 |

The three readiness files were generated from these actual directories and receiver imports, then installed in the corresponding 241 control directories. The last PC preparation reading was 121,288,671,232 B free, approximately 112.96 GiB. The existing receiver checks each incoming file against the 20 GiB free-space floor. Its archive link retains the transferred inode, so the transfer log and archive link refer to one payload allocation [C12][C13][C15][C16][C17].

For each serial seed, the request directory is /home/thsxw/mtr_formal_241/control/cl829-mtr-womd-s<seed>/requests and the acknowledgement directory is the sibling acks. The receiver derives that same acknowledgement path from the bound request location. A pending request is handled by the existing single-file command in the attached execution session.

    python -B pc_archive_one_241_formal.py <absolute_request_path> <request_sha256> --free-floor-bytes 21474836480

The readiness receipts describe this installed receiver and reuse the previously completed per-tensor protocol evidence. This preparation produced configuration files and small receipts, with no checkpoint payload. The prior short-run PC payload cleanup remains recorded in the accepted delivery. Formal operation will use the receiver under the existing final launch decision [C01][C12][C13][N01].

## Delivery and scope

The observed directory contains the target-returned final configurations, registrations, application and readiness files. CANDIDATE_TO_FINAL_DIFF.json records the actual field differences. The candidates directory preserves the received originals. prepare_pc.py, prepare_target.py and deploy_and_parse.sh record the producers and invocation. Step 0 checked the review’s supplied digest, adjacent PASS receipt and all 19 file/code claims [C04][C08][C18][C19][C20][C21].

Closed evidence roles are the governing review and bindings, actual PC preparation, actual target parse, original failure and repair, final byte readback, and candidate-to-final differences. Full runtime initialization and the Tier 2 WALK/EVIDENCE remain for the existing launch review. The accepted scientific checks are reused [C01][C02][C03][N01].

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_womd_short\REVIEW_CL829_S1_AND_FORMAL_PREPARATION.md | 4090c1b8615f0d429a8f6ed19259e55f64b74975f3d1525e4e6e703d11f39e03
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5455_10.4.42.241\stdout.txt | 69a00d0587d22cd13b8d756dbc1cae7c37ffd897452bc5bcca63b0a25edf2dd1
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_preparation_241_20261202\observed\final\TARGET_PARSE_RESULTS.json | d5820416866ec064ab854cdb61621cf69c304a1c7064878a8300eedc265d25e6
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_preparation_241_20261202\observed\BYTE_MANIFEST.json | 6ca673176f72633c7e0402a0f59220eb647e56c32764169e2d8243bd5f3ea40d
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_preparation_241_20261202\observed\final\MTR_WOMD_S20261006_FINAL.json | b45939c5ea7d4fa35451febc0efd11b9506172f48b6f43faf201c50ff8e0c34f
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_preparation_241_20261202\observed\final\MTR_WOMD_S20261007_FINAL.json | 5ae8ea7106c6ef528a198e4add9d85516ceb2cce8d07e45cdd2d593a61bcd470
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_preparation_241_20261202\observed\final\MTR_WOMD_S20261008_FINAL.json | 7d0f0fd85e353e58e6647802b69f4f62c00f863a4597042b8a16267c8b77230b
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_preparation_241_20261202\CANDIDATE_TO_FINAL_DIFF.json | ce8cdccbe872e0db8ae586c8648364c448df5d1ed57b2b5eb4e0b5bbcab55e69
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_preparation_241_20261202\observed\application\womd_formal_application_r2.json | c387315ac5a4009306701c17d61aaf7073bea5aaa9b908059c486bf95660c705
C10 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5455_10.4.42.241\meta.json | 7b38e87c65a29a36903a1d94992dc64cc8ea6cf01d313228355aeb461f603a11
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5456_10.4.42.241\meta.json | 0b903f8615a7a1b0b9c4481a3e0307711798c29621498287138849311572155e
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_preparation_241_20261202\PC_RECEIVER_PREPARATION.json | a7085829942af5f568206686870ea4ad0985d5279da344e64c0180d60e74d38b
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\pc_archive_one_241_formal.py | 49ec0863ca23cf3382cf4f6dc8b9f7b5cad61a60c07eada5c86c34c523d2904c
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_preparation_241_20261202\observed\control\s20261006\receiver_ready.json | adb66f960754e1ea656658268389682bbb6450fc8e41a491f757897be0d83e35
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_preparation_241_20261202\observed\control\s20261007\receiver_ready.json | ecf386039d0894c53d552484623a792422db7a53e72322a27be1f73159de499c
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_preparation_241_20261202\observed\control\s20261008\receiver_ready.json | a73c3ba2d8e0ff3fc9f9afc7c4eb5efcd67a3aa3db5edbf1bd63d7b9bb25539c
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\pc_archive_one_241_formal.py | 49ec0863ca23cf3382cf4f6dc8b9f7b5cad61a60c07eada5c86c34c523d2904c
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_preparation_241_20261202\prepare_pc.py | ee4971f8f401106174bdf95e6d6c4545d5a52b883d9f9ea196eee8943ca34b3b
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_preparation_241_20261202\prepare_target.py | ab29ca3155969dc696d2e7b02a61301b4a5a05655e20261c48cd6bb9d9eaaed1
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_preparation_241_20261202\deploy_and_parse.sh | ae9750969001f9751314a5e7749825c55caa02d9b9820c55f03ba0d13c53c0ef
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_preparation_241_20261202\step0.json | f14e68faa1d5e7a560e21dc2bc1a11fd3c39415719ff7312bc46a1787acef037
N01 | nocode | Current authorized scope, receiver handoff arrangement and responsibility of the existing formal launch gate
```
