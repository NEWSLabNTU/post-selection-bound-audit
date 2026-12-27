# CL1273 | Wayformer nuPlan stand-in results on 241 [C01][C12][C25][C49][C50]
Tier 2 - Overstating synthetic coverage could affect a production decision. Keep production closed and preserve the run.
Action: read-only

**06 completed the full stand-in through the unchanged production supervisor. 07 and 08 passed label-free loading and CPU runtime validation.** All three external processes exited 0. The series ran from 15:14:24.514459 to 15:39:41.004329 Taipei on 2026-12-15, including slot waits and transitions, for 1,516.490 seconds. No production start is authorized by this result [C01][C09][C33][C45][C59][C60][C61][C69][N01].

| System | Scope | Taipei start to process exit | Wall seconds | Evidence |
| --- | --- | --- | ---: | --- |
| 20261006 | Stand-in family A, label seed 1273, full supervisor SUCCESS | 15:14:24–15:29:25 | 900.923 | [C34][C59][C61][C65] |
| 20261007 | Independent loader and runtime MATCH | 15:29:25–15:34:35 | 309.150 | [C35][C61][C68] |
| 20261008 | Independent loader and runtime MATCH | 15:34:35–15:39:40 | 305.440 | [C36][C61][C69] |

Each system covered the same 2,915 development windows. Counts below are per system in fold order. The external driver accepted each case before starting its successor. OUTCOMES_241.json links the cases to the binding digests, manifest, 13 input roles each, timing, exits and capture hashes [C06][C07][C08][C45][C57][C59][C60][C61][C69].

| Fold | Days | Recordings | Windows | Replaceable | Evidence |
| --- | ---: | ---: | ---: | ---: | --- |
| 0 | 10 | 47 | 940 | 466 | [C59][C61] |
| 1 | 9 | 34 | 680 | 454 | [C59][C61] |
| 2 | 9 | 27 | 540 | 378 | [C59][C61] |
| 3 | 7 | 23 | 455 | 385 | [C59][C61] |
| 4 | 5 | 15 | 300 | 232 | [C59][C61] |

## Timing and limits [C09][C10][C45][C59]

The supervisor rounds its start up to an integer second at line 179. The worker waits for publication at line 352 after preparing the handoff. The public receipt names 07:29:25 UTC, the first 900-second slot from the rounded launch second. This places handoff readiness by that slot. The 900.923 seconds include process startup, waiting and commit. The receipt does not separate these costs. The sample supports completion within the existing 28,800-second limit for this 06 stand-in. It provides no real-mode time guarantee or estimate of exact compute time [C06][C09][C10][C26][C34][C45][C59][C61][C65].

The 06 receipt has the approved code manifest, six input digests, synthetic binding digest, null H5 digest, zero nonfinite flag and a handoff digest. The PC copy reconstructed from the public event matches its recorded SHA256. No private artifact was inspected. This exercise does not cover real release handling, the split check, H5 content hashing, real reader construction or either launcher. The earlier CL1229C simulation used different code [C04][C05][C09][C10][C13][C18][C19][C20][C26][C59][C65][N01].

For 07 and 08 the harness calls the original LabelFree as at worker line 232 and uses lines 237–247 verbatim. It ends before the phase change at line 249. Neither case exercised the supervisor, label phase, fit or publication. The r2 loader timeout remained unused. These observations give no performance comparison [C10][C11][C29][C33][C35][C36][C45][C61][C68][C69].

## Observations and custody [C02][C03][C12][C49]

- Separate stat #9401 at 15:13:54.849908523 Taipei returned 50,936,357,525 bytes, mtime_ns 1795341705404820130 and inode 44183562. The development file was never opened. Its content digest remains unverified by this observation [C06][C39][C52][C53][C58][N01].
- Request #9402 on newslab-server-241 verified the interpreter and version, 166 ordered package tuples with both file pins each, 43 production code files and the reconstructed manifest. It checked 39 input roles, retaining both uses of the evaluation list. The three formal ledgers were distinct. All 420 observations matched including the five staged files. Missing, conflicting and unchecked counts were zero. EVIDENCE_241.tsv records the individual paths, time, source, measured value and log reference. INPUTS_39_LIVE.tsv isolates the input comparisons [C03][C04][C05][C14][C15][C16][C17][C21][C22][C23][C27][C31][C46][C47][C51][C54][C55][C56][C57][C58].
- The draft remains archived. The confirmed r2 request used the conditional loader timeout and retained the original supervisor ceiling. One tmux sequence used four CPU threads, nice 19, best-effort I/O priority 7 and hidden CUDA devices. The 0700 rehearsal directory /home/thsxw/cl788/cl1273_standin was retained. No operational grants, journal, reservation, production run roots, retries, deletion or external upload by the executor [C01][C12][C24][C28][C30][C31][C32][C37][C38][C40][C42][C43][C44][C45][C46][C47][C48][C49][C50][C54][C62][N01].
- Status observations #9403 through #9410 used the fixed external log reader. The last capture records completion after all three acceptance events. The corresponding stderr captures were empty [C41][C60][C61][C62][C63][C64][C65][C66][C67][C68][C69][C70][C71][C72][C73][C74][C75][C76][C77].

```claims
C01 | sha | T5\cl1273_wayformer_full_standin\OWNER_CL1273.txt | 8d2d4ba958a0d17c3561a3d9f2799d8c93d1585743abfea4dcef2c7d299c9dca
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C03 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\production.manifest.sha256 | 1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8
C05 | sha | T5\cl1271_wayformer_b_issuance\CODE43_CL1271.tsv | dd992124eb77e17ffd6d9948ba724dc69095c3116c2ea50fac0e813388d47a0c
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261006.json | a94915972f50fcebf7bfc64a605ded7ce1a45c1aa17e5b9b3088087bb9ecc85f
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261007.json | 6ebed4e21c9ea6f5ec0b0cad8483c3e99490cad61df9bc626098ae4f0c07a98b
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\20261008.json | 4fd1c852a419e7e80f111671fb47dee3db7077cc064cab82a81215be54a62f21
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\supervisor.py | 9284c359e7ec8885503da13dde3090406fc5c6951948896e139b376c070b1be8
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\worker.py | 15fae2748e3e7d8eca9c3548173cfa8780b8447680114ec9df48430373fe5c30
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\inputs.py | 9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9
C12 | sha | T5\cl1273_wayformer_full_standin\DISPATCH_CL1273_WF241_FULL_STANDIN_r2.md | 2af96f7dc733fa84fd631056e9db82a17d09eb7f207e3b4b85b31851bb281188
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\launch\blindfit_launch.sh | 6e7a282dbc7b733a5471376bd5d381708669fd02a8917db4fde8756d83831c35
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\REPORT_CL1271A_READONLY.md | de4e2cd7a84352c178dc64f85761763159f932fa14288a37b89238c371cb093c
C15 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\LIVE_FILES.tsv | 399cc7b639b7b252d20b46a88bd6fd46ff2793d8ef4c7ba469cfa83cf0090241
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\PLACEMENT_49.tsv | 40d3d1664b50f55730a704552a9a0de5c16fde17eabe2c3f6cfd1630e57216fb
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1267a_members\REPORT_CL1267A_MEMBERS.md | 8caab604a0c0757bfb7804b3c85c727c08483ad254291e05f43e0e0e6b4a71b6
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229c_synth\REPORT_CL1229C.md | 50782edf68608219b09dc12b67d9aec700ec327cea46e210ebfd0747da9518ed
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\launch241.py | 4f3c7b1f0fef5021fbff03736b36587261d9912b4d54e54d7a34848bf8294ed7
C20 | sha | T5\cl1271_wayformer_b_issuance\REPORT_CL1271_B_IDENTITY_AND_CODE43.md | 7c22a1d6b9096997b29aa5c3588c7c391cbafeb44c85c059a65cd1c206fa6862
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\sign.json | e794f27487d55718dc6563a7ba961e5b6fdcb636dd370c235bfba5437ef9853c
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_runtime\SECTION3_RUNTIME.tsv | c0577a15d66e4d017a1c0a554c721c1190e5de0c4e2e971c3aaafbb950a6ad4b
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1271a_readonly\PINS.json | f55317469da08986ea3654292a3b71bb3cd2817d282927517e3175fbf25160af
C24 | sha | T5\cl1270_coordination_record\OWNER_CL1270_ENGINEERING.txt | 4398bea1740f26790d55f4329afe22318918253e72e94dadf2a19f148dde541f
C25 | sha | T5\cl1273_wayformer_full_standin\CLAIMS_DISPATCH_CL1273_WF241_FULL_STANDIN_r2.txt | abc66ef5de47d5a11bfbbb9f4261e93a127a80127bdd2eb40fdc54867d074429
C26 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\receipt.py | 3ba1a4bc4cdc22f90d735eda7e55aad1de4bde9b52f9fb91e38489d0fe08e8ef
C27 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\fit241\code\cl449\codefiles.py | b58b01ed08d8437ecede5a400628f47cc9458e146d06266ecd1146d6a2440990
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\build_pc.py | 14c235bdadeec0338d3000b86e94fe26670d3179b4a513ed3ab34f13d40c5e77
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\load.template | 69963df848329a62fa32b51dc407291e667527863c753c759feeb69acf2efd0e
C30 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\series.template | 903c2ad9d8331eba3d1069d2bb582747509401b2a308840bfd088efb6ea63566
C31 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\stage.py | d2cfa4a83363e39080674fedbaa45bb140f88696495885d261e63276a49006c7
C32 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\series.py | f1636f2958fd4ab5b5201004fc2bf00d2afe159c4257e1296eb9d536fd9ee0e8
C33 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\load.py | ce2a7a56bfcdbbae6b9479835acf24a3191a50fdc0d4d64e5f73bf3d6aecb804
C34 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\20261006.json | 6216c52857c0258b453b9a31ddc0f5b11136aa6c45433af47686d547a329d7de
C35 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\20261007.json | ddb4d83b54cb90797c8898a33f90e4294da8264c6f01541abf3c7e20ca09340e
C36 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\20261008.json | 0c73d1b06b34d3db0ffa4dcab04879830085632f02c52c2eb7736164633f8e71
C37 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\preflight.json | c95abb135f1c7ce0383ca13578b2199f6c12e869ca192f5432089eabc937231c
C38 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\INPUTS_39.tsv | f282f2da9a1a78be721984a3cd98fbbc58468631d4e54608c1bd2e33bc20ecb1
C39 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\stat.sh | 66757c1d1582f8a5ff6c8a0b195af3868096d40dd9527e632715cf6a8ce9c56a
C40 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\activate.sh | 98c5718ff8cabe7c3f631ee91e83f87a76ed646a98b42c3df792eb5af8a6113c
C41 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\status.sh | cd4513d942853cea5d601bbdd2f446490630ed944abbaa9ede41377cd6efb947
C42 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\COMMANDS.txt | 9ea5029415c84bb51836943f54f05503eb207df6f0df4e640c11eb30d5df983c
C43 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\PLAN_CL1273_ACCEPTANCE.md | d427fbed29ce9ec3357652e753c41d2f2793803119d171ce51a1d383f94a017d
C44 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\CLAIMS_PLAN_CL1273_ACCEPTANCE.txt | d5e50e6fdffeb06d12b098ec964837de5409fc4fa349e8e2c17ed0a5b33f6ec6
C45 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\series_r2.py | cdd791864d945f64c472fb41f3be038ccf545016bba61cc3cfad47bd8072000b
C46 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\preflight_r2.json | 8f4ab2afbc7c1f1fe1a0b33ffbbf24f8f56acf1f4b852161fc68672a62655f42
C47 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\activate_r2.sh | 06d8fb6974d430645689cf959b2c47b83fe4f5a64c0e984db828d1bca3c21c17
C48 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\COMMANDS_r2.txt | 5ade953471b0f1e92e9758bfad9538d270fc3ae45b4788a4e08439602608e958
C49 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\PLAN_CL1273_ACCEPTANCE_r2.md | e1a4d2b63451544a76a171897e7ae306281688bea396ba7ea94936b317d922f9
C50 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\CLAIMS_PLAN_CL1273_ACCEPTANCE_r2.txt | 5f55d05c35c74044992aec59746c1909dc65fcc9a3947f03e806548d59c2c09b
C51 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\reconcile_241.py | b3be7a2f2f0943624b5cd5ad07f9b5d482a7c71ec002231a36d6a2363d5a1920
C52 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\stat_241.txt | f2c9a12565245176366371d806845fab40b86adf34f8d2e2ad72920c93a25fe0
C53 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\stat_241.err | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C54 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\activation_241.txt | 793b29fc8d154ac572758ca942e87b02b25b3a765b38a64d88d6934f4db8d29f
C55 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\activation_241.err | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C56 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\EVIDENCE_241.tsv | 0010e7a6668bdd3d1fe4a48932bcc1285c0c0e10dc3e32eac071b93323928507
C57 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\INPUTS_39_LIVE.tsv | 7bec4ec0d2c35b9ece62a7d6a7980cff57f490e9851075173a1985a411ca0084
C58 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\PREFLIGHT_241.json | 42094117b4532f3b7dfa9ed9c16adec1d13aaaeececb5c88a19e3be40fa160ec
C59 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\PUBLIC_20261006.json | 1bfafeca026ca61cd6c7e7d903241f26563db8675379fb96f683edcad7818c5f
C60 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\outcomes_241.py | fb4d4b7d061c2b79da02b34b99a2393db2706663298de62e7761feb33e760c18
C61 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\OUTCOMES_241.json | 6e40ad4464f4805d63f3820f6c8a023cdc9ef385e80d5e25977ec2c0b650f5f1
C62 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\status_001.txt | 38ba1ecc66b3d5c503e0124c758729201a8569abef34e15b121a235c9ac44c51
C63 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\status_002.txt | b6fd534cae78d49ca81f12e16a87599b95eb1ea802c04d43e9f569aac08516dc
C64 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\status_003.txt | 8f7830f1abdbd51b2ad4bcba7841e27b177d8854fe1059d704234d83fe07e0ef
C65 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\status_004.txt | b994bde12c55f521d77bd1102ab19e799d768db89b3cd02843ecdf68b2f7a056
C66 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\status_005.txt | f92fbbb454d36f98d0bc26ec1bd7d104bd9d5bcbdf091db69dd6881e86775f39
C67 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\status_006.txt | 323a0e6f1c2b56a60f2fb56376c8fa8a71b3f70efea22dd4cce08a4e93a155f4
C68 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\status_007.txt | 3d74c105d8b3ef340445e2891026d10adad84473d07bf815ca2e0416a195ff3a
C69 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\status_008.txt | 9f9b96e277433e390ac582589f8edc035f1b93c52488c5a896f26ab58664b7b1
C70 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\status_001.err | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C71 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\status_002.err | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C72 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\status_003.err | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C73 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\status_004.err | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C74 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\status_005.err | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C75 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\status_006.err | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C76 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\status_007.err | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C77 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1273_full\status_008.err | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
N01 | nocode | Executor scope, prospective checks and evidence limits
```
