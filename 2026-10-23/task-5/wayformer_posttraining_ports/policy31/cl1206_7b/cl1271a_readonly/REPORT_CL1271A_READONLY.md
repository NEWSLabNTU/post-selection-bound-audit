# CL1271A | Wayformer nuPlan B read-only precheck on 241 [C35][C43][C44]
Tier 3 - A false pass could compromise an attempt. Preserve the evidence and withhold launch.
Action: read-only

**All three bindings matched at precheck. No attempt started.** The single logged request #9400 on newslab-server-241 returned 0 with empty stderr. Host observations spanned 2026-12-15T14:22:50.938868+08:00 through 14:22:51.385753+08:00. The check covered 58 distinct project and authority files with 153 matching observations across the three bindings [C25][C47][C51][C52][C53][C54][C55][C56].

## Argument and approval evidence [C01][C02][C35][C36][C49]

The PC check verified the dispatch and adjacent PASS, the signed text and source links, the four signed attachments, the two review receipts, the twelve review entries and the prior placement records. The name supplement identifies the signer on line 1 and connects the role to the earlier decision on lines 3–7. All three owner files retain the original signing role. No authority file was regenerated [C01][C02][C03][C04][C05][C06][C07][C30][C31][C32][C35][C36][C37][C38][C39][C40][C41][C42][C43][C44][C45][C46][N01].

The reusable PC script derive.py reads each binding's system value, hashes sign.json and the matching owner file, and checks the issued row by filename, destination, size and digest. ARGUMENTS.tsv records the three positional values in order. PINS.json connects them to the signed inputs and file identities. The live log and local reconciliation independently preserve the same three rows. No manual argument entry or fit invocation is involved [C07][C17][C18][C19][C20][C23][C46][C48][C49][C50][C52][C54][C56].

| Attempt | Arguments line | Issued owner line | Host log lines | Ordered packages | Code entries | Result |
| --- | --- | --- | --- | --- | --- | --- |
| wf20261006_a01 | 2 | 4 | 6–60 | 166/166 | 43/43 | MATCH [C08][C09][C10][C18][C49][C52][C56] |
| wf20261007_a01 | 3 | 7 | 61–115 | 166/166 | 43/43 | MATCH [C11][C12][C13][C19][C49][C52][C56] |
| wf20261008_a01 | 4 | 10 | 116–170 | 166/166 | 43/43 | MATCH [C14][C15][C16][C20][C49][C52][C56] |

## Launcher predicates before directory creation [C17][C23][C24][C47]

- The independent probe verified the hostname, three arguments per seed, approved seed set, canonical launcher location, launcher and shell digests. It used the pinned interpreter with -IBS and optimization disabled. The executable path, resolved binary digest and full sys.version matched. Lines 11, 66 and 121 record the tuples in distribution path order with name, version and RECORD digest or null [C17][C23][C24][C47][C51][C52][C56].
- The production manifest is a PC reference. The 49-file placement contains its 43 members and six administrative files. For each binding, the probe matched the complete code map and hashed all members. It reconstructed the manifest bytes in the original order using measured hashes. The digest matched the PC reference, signed system entry and release for each seed. Reconciliation repeated the reconstruction from the log [C17][C18][C19][C20][C22][C45][C46][C47][C50][C52][C54][C55][C56].
- Each live configuration matched its signed digest, system, real mode, label kind and CPU device. The probe checked the plan path and digest, scoring unlock, full release object and approval links to the decision, role, time, scope, seed, attempt, sign table, binding and release. It compared each configured run root as text against the seed path beneath /home/thsxw/cl788/wf1206/runs [C01][C02][C07][C17][C21][C23][C29][C46][C47][C50][C52][C56].
- Before and after the checks, the root, authority and runs retained their identities and 0700 modes. The runs emptiness checks returned true without reading child content. All nine issued regular files matched their placement identities, sizes, digests and 0600 modes. LIVE_FILES.tsv links the observed values to timestamps and log lines [C26][C39][C40][C41][C47][C52][C55][C56].

## Limits [C27][C28][C35][C43]

This was a point-in-time comparison of the conditions preceding directory creation. The probe checked the launcher path and arguments independently. It did not exercise the actual launcher call, directory creation or fit. Package evidence covers the ordered metadata tuples used by the launcher. No host writes, project imports or execution, reservation, journal, research inputs or outputs, other host access or external upload occurred [C23][C24][C25][C33][C34][C43][C47][C51][C52][C56][N01].

The coordinator retains the review follow-up and order drafts. Separate owner approval is still required. The conditions for later seeds and the unknown-exit rule remain in force [C01][C27][C28][C35][C36][N01].

```claims
C01 | sha | T5\cl1271_wayformer_b_issuance\OWNER_CL1271_B.txt | 6758d85b7ec89c3fbf1f23dbc83781236a4d95c99aa3698b08ed4e720349b017
C02 | sha | T5\cl1271_wayformer_b_issuance\SOURCE_CL1271.json | 224fb1449fc764cbc2978fee46aec68b9054d12245dc9e4ee3d4bf34bfb8761e
C03 | sha | T5\cl1267_wayformer_b_live_and_issuance\SIGN_CL1267_B_NINE_ITEMS_r3.md | 5877086a6dad9af96442879a3ceb16056f80d6fa459a6fe776a530e27e023431
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1267_live\ISSUANCE_INPUTS.tsv | 1428b2ae686a4075c6b9ac0c62ad1aa56601e12ea1b708899add12bed0f5596a
C05 | sha | T5\cl1267_wayformer_b_live_and_issuance\GATE_CL1267_B_FINAL_AND_7B_SCHEDULE.md | 1abfc93b116d9cbc6f108140af7fb3ac9e81bede1c78d41d004024518aeea0a0
C06 | sha | T5\cl1267_wayformer_b_live_and_issuance\independent\REVIEW_CL1267_B.md | 2912d38561e4a9d0531461e309a5f491ca0dcb5994caf56408b25432baa36cc7
C07 | sha | T5\cl1271_wayformer_b_issuance\ISSUED_CL1271.tsv | e44a582e750e143326a35a4993e187db98f83ad30faae24d3599e047c0373f0f
C08 | sha | T5\cl1271_wayformer_b_issuance\authority\20261006.unlock.json | 7a15dd83c7229f25cc6a9ef29beaf6f3d49e9d670fef4bfcdada7dfd5cf31de6
C09 | sha | T5\cl1271_wayformer_b_issuance\authority\20261006.release.json | 91cbc34b62f8e05a285e4d36664e93dfc2a00c07fc5d388196181954b7dcf04c
C10 | sha | T5\cl1271_wayformer_b_issuance\authority\20261006.owner.json | 88416efcc72bca3d7e43d1dd547fec91c7a335a4db2583eec6510e1cbc4d6540
C11 | sha | T5\cl1271_wayformer_b_issuance\authority\20261007.unlock.json | 31146a31c7feab0cbbdf1f8a5ea5f83e9b5ad395c36fbbc6efd3a2d374782c62
C12 | sha | T5\cl1271_wayformer_b_issuance\authority\20261007.release.json | 6c84252e9292dbb531cd2e942bf76f680a0d258b8271d94125a163f29469ea6f
C13 | sha | T5\cl1271_wayformer_b_issuance\authority\20261007.owner.json | d85a8eb2815ca4ae3ba2b75ce30b76ab1b8cf6701b5d72fe7bfc93913e4ca53d
C14 | sha | T5\cl1271_wayformer_b_issuance\authority\20261008.unlock.json | 70628d516972e673a5914affae45d40dad386cd0270977cf0763b83bc419554a
C15 | sha | T5\cl1271_wayformer_b_issuance\authority\20261008.release.json | 5e665a8c3df77f5113dd2bb5b08ccd5729df0bca7197c64a50125c8efe4d0e9e
C16 | sha | T5\cl1271_wayformer_b_issuance\authority\20261008.owner.json | c1793b7c950642d6d072234b0d65cc0228eeb42cf7a83edd89e74a3818ad39bb
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\sign.json | e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261006.json | a94915972f50fcebf7bfc64a605ded7ce1a45c1aa17e5b9b3088087bb9ecc85f
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261007.json | 6ebed4e21c9ea6f5ec0b0cad8483c3e99490cad61df9bc626098ae4f0c07a98b
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261008.json | 4fd1c852a419e7e80f111671fb47dee3db7077cc064cab82a81215be54a62f21
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206C_LOG_r2.md | dccdfd4e26ddb3d4e41aef1ba799e2e1a7cddc63479dd029b7271c3a90f9f879
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\production.manifest.sha256 | 1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\launch241.py | 4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\launch\blindfit_launch.sh | 6e7a282dbc7b733a5471376bd5d381708669fd02a8917db4fde8756d83831c35
C25 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C26 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C27 | sha | T5\cl1226_wf_unknown_exit_and_B\SIGN_CL1226_B_241_FIRST.md | 56c6692315eb04ae45bcf5e2d9b66b5df2b3d02b8b8c31b2c997c226d105e237
C28 | sha | T5\cl1226_wf_unknown_exit_and_B\ADDENDUM_CL1226_O4_UNKNOWN_EXIT_r3.md | 25edf593ede7c4e7c290beeccfa497234c703f1e77bd968ddb2b7bf375ec0ebf
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\plan.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C30 | sha | T5\cl1267_wayformer_b_live_and_issuance\CLAIMS_GATE_CL1267_B_FINAL_AND_7B_SCHEDULE.txt | cd29d2f12491bf2795551a8b9d2ab663b7d15f36394feba1960e16351a644dc7
C31 | sha | T5\cl1267_wayformer_b_live_and_issuance\independent\CLAIMS_REVIEW_CL1267_B.txt | 8c01562ed079fbd865edb1e46f668968c54423c3ff674f12f335708c42ddfa04
C32 | sha | T5\cl1271_wayformer_b_issuance\issue71.py | a062a25b1349bf7cec2b11d122d496ae0dafda3d341d9f89f42f3910f0f12301
C33 | sha | T5\cl1270_coordination_record\OWNER_CL1270_ENGINEERING.txt | 4398bea1740f26790d55f4329afe22318918253e72e94dadf2a19f148dde541f
C34 | sha | T5\cl1266_mtr_womd_highest_139\OWNER_CL1266.txt | 7c4f3522bfa1eba777b3232ee32f17154027180339f14bda6a9b7708afdca55c
C35 | sha | T5\cl1271_wayformer_b_issuance\OWNER_CL1271_REVIEW.txt | 7e5daac7f5e254ba04f62353548acb1e57df7487ddf1a38e448d9a2c6b29da72
C36 | sha | T5\cl1271_wayformer_b_issuance\SIGNER_CL1271_B.txt | dc597dcb23779c255c8205d7e966455afd198a461c5b9a7d18e92b56b66ce143
C37 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271_place\REPORT_CL1271_PLACEMENT.md | f453c52adac4a314c095ab68e5645a86c2f416338474318244d1b844c396f826
C38 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271_place\CLAIMS_REPORT_CL1271_PLACEMENT.txt | e468cad4e75288738757318b94ace572806e5b049ec2c9813dcb2fb039ddb9be
C39 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271_place\PLACEMENT_9.tsv | 14c206aa1493e58d6b603648f1e9065b4d22ce65b5416ebc64865d7b9d11d7b1
C40 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271_place\RECEIPT.json | 53a5b1621211892d6178b270f66c9193bdd6bc4f90416d8549c3164f0703a667
C41 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271_place\DEPENDENCIES.tsv | 0060a2d8b05ce3657f4008ef7087a9d32c5e35cb6ad835673fd16d26dbd1e923
C42 | sha | T5\cl1271_wayformer_b_issuance\REVIEW_FILES_CL1271.tsv | 54dc5ef63200d2e404ade4461daea0241ca2eaa821f25fe3e175181f4a3e6db3
C43 | sha | T5\cl1271_wayformer_b_issuance\DISPATCH_CL1271A_241_READONLY.md | 1d574a73eb553b8d8df5b133d4eed573d2175ac30235d47e3a7909a905b1e7a0
C44 | sha | T5\cl1271_wayformer_b_issuance\CLAIMS_DISPATCH_CL1271A_241_READONLY.txt | 06001193c36594f0313db23564bae2f8d3465a2936ba5730d08d01f0351d880a
C45 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\PLACEMENT_49.tsv | 40d3d1664b50f55730a704552a9a0de5c16fde17eabe2c3f6cfd1630e57216fb
C46 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\derive.py | ee4837f086e72505f00d61c8662d4a7bd13dcdd666120d369f81a12198439f6a
C47 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\inspect241.py | 1b5639b91cf35421e85c7e6fb388eb56841d9b1e0b43abc627d2acab5e1fec89
C48 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\build_pc.py | d1ccd133350cf2d42e1eabfd8f1a2f6c27942ca931f684fc56f8d5f0e1f6c289
C49 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\ARGUMENTS.tsv | 0f2bf09c0237a38063bdfd876de3eca5361f6aed285b222a176b0af7a7aa25a2
C50 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\PINS.json | f55317469da08986ea3654292a3b71bb3cd2817d282927517e3175fbf25160af
C51 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\readonly.sh | 20fb8804e0fada1f324e4ca7996c7566a752f18e0903b7ec33d0c9c054686334
C52 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\route.txt | ba71f31f0dbde7cd021e751b5343027457b1693e50f1c0e9aa2b0fe04a01f788
C53 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C54 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\reconcile.py | 2345bb3e8b2bc1f8a05d225a5d6d4581865ff8050bc87b84f952de59f38de067
C55 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\LIVE_FILES.tsv | 399cc7b639b7b252d20b46a88bd6fd46ff2793d8ef4c7ba469cfa83cf0090241
C56 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\FINDINGS.json | 9ba6952e5e919db10287e86306787f436ed8048d605c7f592d16675e52b85d48
N01 | nocode | Executor declaration, scope and limits of the read-only precheck report
```
