# MTR WOMD 首读　241 原岗本机一次填件与实装准备

Tier 3 - 批示已至。填件一次，时分和绑定不可误，实装与开读另据衔接单 [C16][C41][C81][N01]。
Action: approve fill_ruling44.py
台北 2026-12-26 14:37。替代前两稿。验收沿三项，R1.P1 原岗独占，R1.P2 原填写程序单次生成且只变四格，R1.P3 安装清单与原读回逐字相同。原岗 MTR WOMD 241 codex 唯一接办 [C89][C90][C95]。核对本单、相邻回执和以下具名依据，沿用两项研究规范、第 0 步及纪律 v4。原先只核资源的范围至此扩至本机填件，站点仍不发 [C10][C11][C27][C41][C85][C86][N01]。

1. 通读 [C16] 全文、核其回执 [C17]，本人消息原文、分钟与同发条件见 [C18][C19][C01][C02][C88]。原十三句与更正、正控、演练及值守见 [C20][C21][C36][C67][C38][C39][C46][C47][C24][C74][C08][C09][C81][C82]。登记和签字按 [C25][C26]。已绑定程序按自身设计读，填写时含核原批示目录中原文件名大小写 [C73]。
2. 本单只给原岗在本机独占新增 T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc 下的 RELEASE.json，按 [C73] 第 5 行用 python -B -X utf8 仅调用原 fill_ruling44.py 一次 [C90][C91][C96]。六参数依次为 [C37] 原路径、该项完整摘要、[C16] 原路径、该项完整摘要、字符串 “2026-12-26 14:21, UTC+08:00”、上述新件路径。候选下四格应空、原新件未占。只填 owner_ruling 的路径与摘要和两时限，逐字段独核其余完全相同，核起止纳秒 1798266060000000000、1798525260000000000，原未填件与批示不动 [C16][C37][C48][C50][C73][N01]。
3. 随即在该新目录下做单独的本机部署适配和替身。仅装 [C28] 清单原 81 件、[C29][C30] 两件独立 watch、五件 signed 中缺的四件 [C16][C21][C25][C26]、新放行件与空备用目录 [C92][C93][C94][C97]。原更正件 [C20] 只核绝不覆盖。脚本与数据分开，原口首句 nvidia-smi，禁卡、排他、按权限逐字回核。保留原 tmux 命令和程序 [C31][C32][C33][C34][C35][C40][C74]。不夹带演练件，不启动程序。准备本机部署、只读分片计数及大小、启动与看守接线，列明发送确切范围、脚本摘要、同版替身及原口静核证据，供发站前统筹核审。允许先交填件和部署，后交起跑。不要等待下一单才做适配 [C85][C86][N01]。
4. 把十二本分片在免标签前的计数和逻辑总字节作为本轮基线，和新放行件下逐片读验、既有同口径记录以及起 06 和 all 前检查交叉核。不得把含附属文件总数当分片字节。先从本机本任务已有记录找可对的依据，不为取旧数新开站点。授权时间见 [C16]，首读程序、原规范、服务器实况及连续看守由下单接续。助手出错与异常按纪律保留停报，原号不重填 [C53][C74][C86][N01]。

```access
RUN | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\fill_ruling44.py
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\fill_ruling44.py
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json
READ | pc | T5\cl_mainline_owner_mtr_womd_20261226\OWNER_RULING_MTR_WOMD_20261226_1421.md
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc
```

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\CONDITION_CHECK_MTR_WOMD_FIRST_READ_20261226.md | df0e08b99d719ec590dba8884f7035437ea868abd6ddb777b77a9e19c3bb56b0
C02 | sha | T5\cl_mainline_threeway_20261226\CLAIMS_CONDITION_CHECK_MTR_WOMD_FIRST_READ_20261226.txt | 3c796321cc2e31994d395d48874a5fa55d896a2d8c8379236b33d7de58b90c97
C08 | sha | T5\cl_mainline_coord_resume_20261226\takeover\TAKEOVER_RECEIPTS_20261226_r2.md | 195cba5bc8156b06031c919c6c0c3743a4de504845328d147b53318ffa4f0246
C09 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_TAKEOVER_RECEIPTS_20261226_r2.txt | 6e07d5dfcf603d6401219cc152f09b1867fea35a5ac7beb2c0c4e326fde10e89
C10 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PREP_AND_GATE_20261226.md | c59594390dea5f1ad469189b7c208c3962187fcf9f6963acf5376fe68a45939f
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PREP_AND_GATE_20261226.txt | bf53ddc34c5ecf4242adc157b5cad26ccfd36e47606e04957397586f795da6d5
C16 | sha | T5\cl_mainline_owner_mtr_womd_20261226\OWNER_RULING_MTR_WOMD_20261226_1421.md | c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3
C17 | sha | T5\cl_mainline_owner_mtr_womd_20261226\CLAIMS_OWNER_RULING_MTR_WOMD_20261226_1421.txt | c0344f1a7c75782e7ebe519182742b7c30e7a614a480dc0735458c8acbc9391a
C18 | sha | T5\cl_mainline_owner_mtr_womd_20261226\OWNER_MESSAGE_20261226_1421.txt | fc71842b9f2afe979e268a7d786a5193d60e081b08b26913068db5f189f49fb6
C19 | sha | T5\cl_mainline_owner_mtr_womd_20261226\MESSAGE_MINUTE_20261226_1421.txt | 3032a92ff837c625c26f7b5466c279d4cda950e2d41e91fb9abd8d8c6db36938
C20 | sha | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | b0fa36a346192385139e420d2ecefbf25c1aa9f05e32ab2ec5924ddda44c2be0
C21 | sha | T5\cl_mainline_mtr_first_read_20261224\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md | cc4bfe90daa3f26d1d4c3de72cfb3f1a9ef857b61fbb12710b215a8c89bfc3c9
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\CLAIMS_WATCH_MTR_WOMD_FIRST_READ_20261225_r4.txt | 395474f991c7b864f7ccdee915d4e96efc6a1237fc2a43b61c92aeccde093015
C25 | sha | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 6d87b6c79d0abfd6946aeecab82b5e5f86642babc92edeec12beca97ce697c95
C26 | sha | T5\cl1340_signatures_womd_pages\SIGNATURE_RECORD_MTR_NDPNET_WOMD_20261223.md | 082df4f1d2ed953b91dde31d87a3d3c74a3e02881118ac74601e908eedbfca8b
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C28 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\PROGRAMS_MTR_WOMD_20261225_r3.json | 43617e0aa5526aa4e2aac70c4983e4dda2680128eb083edad3904737a9491533
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\watch\look41.py | 3f10cc3920c6a44b0ecee43ec3f4d73b1045ae4f52e31da0a6a37efb4c48d4f1
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\watch\answer41.py | c64d02a4929464b79d094e636ee1d9d5628f8527c9aaca35a7e92687d6796ce6
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\parent41.py | 95356fcb8fbe3397730eed710829b9d09b74dc39af7e775e68992b959274ccc1
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\release41.py | a96a48572ff818ffbcdb1c61b65ebc0faa6ba147412514777fa5982dd9a09787
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\seed41.py | 19a0a0d1b144eb0c2cb31f83a6b011029002f0159a5775314099b05f061eab76
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\prelabel41.py | b1aab53ca9d5c12e1512463212bf65e781c3bc1149f0281795a6ae643ef8f096
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\store41.py | a99c7dd7132c0119c2e1b1f82c6744007ac4a3966e923923e216690c5f57a669
C36 | sha | T5\cl_mainline_mtr_sign_20261226\SIGNATURE_CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261226.md | ae781e4ff3cb3ff966dcbb47d651f50db5c6be8050880b649727e60eb73f8ffd
C37 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json | 73966b19d84de9d742fdc21b78910a3aea397e866b3f1abcf81bd412d8ad7bd9
C38 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md | 104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec
C39 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\CLAIMS_DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.txt | ae511986df02db2ac3dca0bcec888533ea15f03f14be0dfe6d50f867f18faab8
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\joint41.py | 0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92
C41 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C46 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\DELIVERY_JOINT_AND_TWO_RETAINED_MTR_WOMD_20261225.md | 1323d5387058e07b299b503bd25a0b72aecb8cfd7c0c1f1cb0b93cde8da3bdf7
C47 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\CLAIMS_DELIVERY_JOINT_AND_TWO_RETAINED_MTR_WOMD_20261225.txt | 78c6fefb0d978c6174c2e616d635a0a2992f33752965865a8f29f2c13b0e3e47
C48 | sha | T5\cl_mainline_coord_resume_20261226\takeover\review_1421.py | ff05dc2ac284ee3f58675e5497e81cc8353d0e028ae41f5d3f5a7deaebde5669
C50 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\review_1421_01.txt | 7d30d7fc0f01456a64457a4e79512c487c0cb519875dfaa5be6f59acbf60dc5f
C67 | sha | T5\cl_mainline_mtr_sign_20261226\CLAIMS_SIGNATURE_CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261226.txt | 4174e9dc65d55377c981f206ea250474357a0d0a2e360a0ca3d1a5c6fcfcdd46
C73 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\fill_ruling44.py | 7ce8983b3475933154d64c40bc0858bba92dd32d3ff97ff5b4c87b1165c4c8a8
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952
C81 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DESIGN_MTR_WOMD_EXECUTION_20261226.md | 3593c68dedc3adc9e217e3834de13b9cbf49d20848b80a381a5c68f702cc1034
C82 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DESIGN_MTR_WOMD_EXECUTION_20261226.txt | 8a88d938bb0d3881c0a6ff4f60d96886935c7c64dd887c80603339a76b930f28
C85 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\pc_prep_1226_b\records\kit.txt | 5ae7360f53a59d448f3768ee0222d33385a2155d39887b9dd2963f3786f01bb9
C86 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\pc_prep_1226_b\records\evidence.txt | 5e46457c55b8e8bcb17b1316060dce236dc08af4f8b571f3ef45e26fb89d3b0e
C53 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\ledger41.py | 94bdfa52393123cb3730429c1db79975fe2de49d24c7aecf758e79dd6db6eb24
C88 | ruling | T5\cl_mainline_owner_mtr_womd_20261226\OWNER_MESSAGE_20261226_1421.txt | 1 | contains "我批 MTR WOMD 首读。"
C89 | line | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | 4 | contains "工程、排期、资源和验收你代批"
C90 | line | T5\cl_mainline_owner_mtr_womd_20261226\OWNER_RULING_MTR_WOMD_20261226_1421.md | 48 | contains "填写程序只据该候选、批示原件及其摘要和实际分钟生成新件"
C91 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\fill_ruling44.py | 5 | contains "Usage: -B -X utf8 fill_ruling44.py"
C92 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | 13 | contains "登记页、签字件、解除科学锁的文件、更正件、首读批示"
C93 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | 15 | contains "look41.py"
C94 | line | T5\cl_mainline_coord_resume_20261226\takeover\DESIGN_MTR_WOMD_EXECUTION_20261226.md | 7 | contains "实核 81 件"
C95 | plan | R1.P1
C96 | plan | R1.P2
C97 | plan | R1.P3
N01 | nocode | 统筹明确原岗唯一操作、PC目录、步骤和后续许可边界
```
