# CL1271 | 三颗 B 的身份、正式清单与 241 放置记录 [N01]
Tier 3 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 14:24 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**结论**　九件实放两次回读相符。CL1229C 的两次成功用同一演练清单。它和本次正式清单同序，43 项中 39 项相同，4 项有别。演练结果不能证明正式入口已跑通。此次补证不签启动令 [C01][C08][C10][C11][C12][C13][C18][C19][C20][C21][C48]。

## 1　姓名与原决定 [C01][C02][C03][C04][C05][C06]

签署人 **陆一铭**。实名在 SIGNER_CL1271_B.txt 第 1 行，第 2 行保留本人原话，第 3 行为直接答复来源，第 4–6 行对应原签署及原件摘要。14:07:39.636 的签署只写角色，14:18:54.195 本人补明姓名。两时间均按各自消息编号换算为台北时间。对应 SIGN_CL1267_B_NINE_ITEMS_r3.md 第 50 行及定版附件第 29、31 行，按补记处理，原件未重写。三份 owner 的角色字段仍为“负责人”，分别对应原决定的三条尝试。姓名来源是本次直接答复，原消息和 JSON 未载姓名 [C01][C02][C03][C04][C05][C06][C37][C40][C43]。

## 2　changed 的两列与演练代码 [C08][C18][C19][C24][C25][C48]

prepare241.py 第 6、47–52、98–99 行以 CL1025 的 blindfit_wf_a01 为原始基线。changed 每一项第一个摘要来自该原件，第二个摘要来自正式发布候选。derive_review.py 第 88–98 行保留第一列并更新 supervisor 的第二列。三份系统配置中的 43 项与正式清单逐项相同。CODE43_CL1271.tsv 给出全部位置、原始摘要、演练摘要、当前摘要和 CL1258 记录行。第 5、6、7、43 位分别对到 CL1258 行号 44、45、46、82 [C08][C14][C15][C16][C17][C18][C24][C25][C26][C27][C28][C29][C30][C44][C45][C46][C48]。

- 本次正式 production.manifest.sha256 的文件摘要为 1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8 [C08][C18]。
- 两份 trial_A、trial_B 成功回执的 code_manifest_sha256 均为 877298ea42d7edc4b66cab48be4bee6d345969c6236c5f0935041c056928462c，对应 success.manifest.sha256。两次的 handoff_sha256 相同。sign.json 的 rehearsal 另保留更早的两次输出摘要，不能用作本次代码清单或生产结果 [C08][C19][C20][C21][C22][C23][C24][C25]。

| 位置 | 相对路径 | 正式现行 SHA256 | CL1229C 两次成功使用的 SHA256 | 原件 |
|---|---|---|---|---|
| 5 | cl449/supervisor.py | 9284c359e7ec8885503da13dde3090406fc5c6951948896e139b376c070b1be8 | f3f72163c8f1f50c9b30c72296c8255066ed4723480e2207b79023d2f078d364 | [C14][C31][C48] |
| 6 | cl449/worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30 | 0cd5cbd856aef7750e27d5077b9a4a8afb275ede27758d7d9777f66022c92c38 | [C15][C32][C48] |
| 7 | cl449/realbind.py | 6a1555a5d543e31b6532949d2f4a8ff2e7b85ed603bf9e6fedb63e7de8b1667f | b0deecdf6f9b16fe6586eab18d1e6e52bab659fe53ea30e418d3559f4f53b09d | [C16][C33][C48] |
| 43 | launch/blindfit_launch.sh | 6e7a282dbc7b733a5471376bd5d381708669fd02a8917db4fde8756d83831c35 | 3e9a6c58e844a32a36aefda8f1a3aecd595d22a3954de3664d3c672d7d9a8c0c | [C17][C34][C48] |

- supervisor 的演练版本限定虚构系统、模式、配置和两个试验根。正式版本按真实配置约束运行。worker 的演练版本另钉 CPU、线程、nice 和虚构系统，完整录制常数为空。正式 worker 恢复该常数和正式分支 [C14][C15][C31][C32]。
- realbind 的演练版本拒绝真实绑定，正式版本逐颗对批准配置和运行根。shell 在演练中指向 simulate.py，在正式部署中指向 launch241.py。演练不覆盖正式授权、真实输入、读取成功或实际计次 [C16][C17][C22][C33][C34][C47][N01]。

## 3　241 放置回执 [C07][C10][C11][C12][C13]

#9399 在台北 14:15:55–14:15:56 返回 0。原根 /home/thsxw/cl788/wf1206 下 authority、runs 均先确认不存在，再独占建立，均为 0700。九个常规文件总计 3,906 字节，全部在 authority 内。逐件核计划值、立即回读及最终回读的摘要与字节数。最终 runs 条目为零。无启动、预约或第 13 项放行 [C07][C10][C11][C12][C13]。

| 文件 | 字节 | 241 最终 SHA256 | 权限 |
|---|---:|---|---|
| 20261006.unlock.json | 400 | 7a15dd83c7229f25cc6a9ef29beaf6f3d49e9d670fef4bfcdada7dfd5cf31de6 | 0600 [C35][C12] |
| 20261006.release.json | 331 | 91cbc34b62f8e05a285e4d36664e93dfc2a00c07fc5d388196181954b7dcf04c | 0600 [C36][C12] |
| 20261006.owner.json | 571 | 88416efcc72bca3d7e43d1dd547fec91c7a335a4db2583eec6510e1cbc4d6540 | 0600 [C37][C12] |
| 20261007.unlock.json | 400 | 31146a31c7feab0cbbdf1f8a5ea5f83e9b5ad395c36fbbc6efd3a2d374782c62 | 0600 [C38][C12] |
| 20261007.release.json | 331 | 6c84252e9292dbb531cd2e942bf76f680a0d258b8271d94125a163f29469ea6f | 0600 [C39][C12] |
| 20261007.owner.json | 571 | d85a8eb2815ca4ae3ba2b75ce30b76ab1b8cf6701b5d72fe7bfc93913e4ca53d | 0600 [C40][C12] |
| 20261008.unlock.json | 400 | 70628d516972e673a5914affae45d40dad386cd0270977cf0763b83bc419554a | 0600 [C41][C12] |
| 20261008.release.json | 331 | 5e665a8c3df77f5113dd2bb5b08ccd5729df0bca7197c64a50125c8efe4d0e9e | 0600 [C42][C12] |
| 20261008.owner.json | 571 | c1793b7c950642d6d072234b0d65cc0228eeb42cf7a83edd89e74a3818ad39bb | 0600 [C43][C12] |

审查方已经读过 C09 的 12 件，要求先核启动条件。本页不把落地与放行合并。本次只认首次签发范围，仍须另核 241 现场条件并逐颗签署 [C01][C03][C09][C10][N01]。

```claims
C01 | sha | T5\cl1271_wayformer_b_issuance\OWNER_CL1271_REVIEW.txt | 7e5daac7f5e254ba04f62353548acb1e57df7487ddf1a38e448d9a2c6b29da72
C02 | sha | T5\cl1271_wayformer_b_issuance\SIGNER_CL1271_B.txt | dc597dcb23779c255c8205d7e966455afd198a461c5b9a7d18e92b56b66ce143
C03 | sha | T5\cl1271_wayformer_b_issuance\OWNER_CL1271_B.txt | 6758d85b7ec89c3fbf1f23dbc83781236a4d95c99aa3698b08ed4e720349b017
C04 | sha | T5\cl1271_wayformer_b_issuance\SOURCE_CL1271.json | 224fb1449fc764cbc2978fee46aec68b9054d12245dc9e4ee3d4bf34bfb8761e
C05 | sha | T5\cl1267_wayformer_b_live_and_issuance\SIGN_CL1267_B_NINE_ITEMS_r3.md | 5877086a6dad9af96442879a3ceb16056f80d6fa459a6fe776a530e27e023431
C06 | sha | T5\cl1267_wayformer_b_live_and_issuance\GATE_CL1267_B_FINAL_AND_7B_SCHEDULE.md | 1abfc93b116d9cbc6f108140af7fb3ac9e81bede1c78d41d004024518aeea0a0
C07 | sha | T5\cl1271_wayformer_b_issuance\ISSUED_CL1271.tsv | e44a582e750e143326a35a4993e187db98f83ad30faae24d3599e047c0373f0f
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\sign.json | e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c
C09 | sha | T5\cl1271_wayformer_b_issuance\REVIEW_FILES_CL1271.tsv | 54dc5ef63200d2e404ade4461daea0241ca2eaa821f25fe3e175181f4a3e6db3
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271_place\REPORT_CL1271_PLACEMENT.md | f453c52adac4a314c095ab68e5645a86c2f416338474318244d1b844c396f826
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271_place\CLAIMS_REPORT_CL1271_PLACEMENT.txt | e468cad4e75288738757318b94ace572806e5b049ec2c9813dcb2fb039ddb9be
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271_place\PLACEMENT_9.tsv | 14c206aa1493e58d6b603648f1e9065b4d22ce65b5416ebc64865d7b9d11d7b1
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271_place\RECEIPT.json | 53a5b1621211892d6178b270f66c9193bdd6bc4f90416d8549c3164f0703a667
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\supervisor.py | 9284c359e7ec8885503da13dde3090406fc5c6951948896e139b376c070b1be8
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\realbind.py | 6a1555a5d543e31b6532949d2f4a8ff2e7b85ed603bf9e6fedb63e7de8b1667f
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\launch\blindfit_launch.sh | 6e7a282dbc7b733a5471376bd5d381708669fd02a8917db4fde8756d83831c35
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\production.manifest.sha256 | 1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\success.manifest.sha256 | 877298ea42d7edc4b66cab48be4bee6d345969c6236c5f0935041c056928462c
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\trial_A_receipt.json | 2e62bbc760b49a82fa30eab70599cfd2c097d8d51cc2f434c32ec2a25540bfdc
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\trial_B_receipt.json | 45585bf30ffd8501524fc449a52b294054c54e8d9b57a546ebc5b0265c0396fb
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\REPORT_CL1229C.md | 50782edf68608219b09dc12b67d9aec700ec327cea46e210ebfd0747da9518ed
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\CLAIMS_REPORT_CL1229C.txt | 6ebb14a4375f40665080a7122c457dfc15cec238d88a460ced9f1586a60cc8c5
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\prepare241.py | 252835378f24e11c8f5b7caa8275cf9cd6414ee9da06dbeb61982cc53057fc65
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1251_review\derive_review.py | 21698a97b881b6347c615c520c23dcea558167266688dfd7a21e24d11748dca9
C26 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\PLACEMENT_49.tsv | 40d3d1664b50f55730a704552a9a0de5c16fde17eabe2c3f6cfd1630e57216fb
C27 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\blindfit_wf_a01\cl449\supervisor.py | abde232c88d75a5db341bfa7df3554199f71c49e4ee2501c2cc8b0d3ab2f6c7c
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\blindfit_wf_a01\cl449\worker.py | 87eadd1f6de5f745b92811cecc233bf7b4a82a9b30f99dce2261788c4daf02a4
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\blindfit_wf_a01\cl449\realbind.py | 2895a0017e2dd8dd77d6f6e030443efdacedd7d9dcf2838addaa85a7a447f2df
C30 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\blindfit_wf_a01\launch\blindfit_launch.sh | 7a17dd4fc755ea8e6ff26849eb47feec08f44936aa156ecfa4bffac6cfddbe29
C31 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\code\cl449\supervisor.py | f3f72163c8f1f50c9b30c72296c8255066ed4723480e2207b79023d2f078d364
C32 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\code\cl449\worker.py | 0cd5cbd856aef7750e27d5077b9a4a8afb275ede27758d7d9777f66022c92c38
C33 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\code\cl449\realbind.py | b0deecdf6f9b16fe6586eab18d1e6e52bab659fe53ea30e418d3559f4f53b09d
C34 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\package\code\launch\blindfit_launch.sh | 3e9a6c58e844a32a36aefda8f1a3aecd595d22a3954de3664d3c672d7d9a8c0c
C35 | sha | T5\cl1271_wayformer_b_issuance\authority\20261006.unlock.json | 7a15dd83c7229f25cc6a9ef29beaf6f3d49e9d670fef4bfcdada7dfd5cf31de6
C36 | sha | T5\cl1271_wayformer_b_issuance\authority\20261006.release.json | 91cbc34b62f8e05a285e4d36664e93dfc2a00c07fc5d388196181954b7dcf04c
C37 | sha | T5\cl1271_wayformer_b_issuance\authority\20261006.owner.json | 88416efcc72bca3d7e43d1dd547fec91c7a335a4db2583eec6510e1cbc4d6540
C38 | sha | T5\cl1271_wayformer_b_issuance\authority\20261007.unlock.json | 31146a31c7feab0cbbdf1f8a5ea5f83e9b5ad395c36fbbc6efd3a2d374782c62
C39 | sha | T5\cl1271_wayformer_b_issuance\authority\20261007.release.json | 6c84252e9292dbb531cd2e942bf76f680a0d258b8271d94125a163f29469ea6f
C40 | sha | T5\cl1271_wayformer_b_issuance\authority\20261007.owner.json | d85a8eb2815ca4ae3ba2b75ce30b76ab1b8cf6701b5d72fe7bfc93913e4ca53d
C41 | sha | T5\cl1271_wayformer_b_issuance\authority\20261008.unlock.json | 70628d516972e673a5914affae45d40dad386cd0270977cf0763b83bc419554a
C42 | sha | T5\cl1271_wayformer_b_issuance\authority\20261008.release.json | 5e665a8c3df77f5113dd2bb5b08ccd5729df0bca7197c64a50125c8efe4d0e9e
C43 | sha | T5\cl1271_wayformer_b_issuance\authority\20261008.owner.json | c1793b7c950642d6d072234b0d65cc0228eeb42cf7a83edd89e74a3818ad39bb
C44 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261006.json | a94915972f50fcebf7bfc64a605ded7ce1a45c1aa17e5b9b3088087bb9ecc85f
C45 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261007.json | 6ebed4e21c9ea6f5ec0b0cad8483c3e99490cad61df9bc626098ae4f0c07a98b
C46 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261008.json | 4fd1c852a419e7e80f111671fb47dee3db7077cc064cab82a81215be54a62f21
C47 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\launch241.py | 4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7
C48 | sha | T5\cl1271_wayformer_b_issuance\CODE43_CL1271.tsv | dd992124eb77e17ffd6d9948ba724dc69095c3116c2ea50fac0e813388d47a0c
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
