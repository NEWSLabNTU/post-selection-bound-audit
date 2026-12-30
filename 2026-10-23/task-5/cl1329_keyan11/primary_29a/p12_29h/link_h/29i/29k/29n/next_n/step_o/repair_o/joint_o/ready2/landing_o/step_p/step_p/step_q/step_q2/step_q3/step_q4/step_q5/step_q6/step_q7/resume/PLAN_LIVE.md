# 30A 独核单一入口验收计划 [C5314][C5340][C5358]
Tier 1 - 错接独核来源会影响原岗受理，出现差异即保留原证停报 [C5314][C7012]。
Action: none

## 第零步 [C5314][C5340]
本机已核两份派单的相邻回执、尾行及填时摘要，新增同单指向沿用原令 [C5314][C5315][C5317][C5340][C5341][C5343][C5357]。
原岗已交单一可对接的普通程序，因此只核该版，取代本岗未运行草稿 PLAN_R.md，原稿保留，旧版只比差异 [C5355][C5357][C5358][C5359]。
只在本机读指定普通软件与行政依据，取原装配入口及登记的公开结构，不运行发令分支，不取现场身份、旧双流或实物，不改任何研究判据 [C5363][C5365][C5314]。

## 验收计划 [C5363]
每行的检查文件都在本目录，运行前锁定计划及检查文件，原输出进 records，以下反例只改一项行政字段 [C5363][C7012]。
|性质与来源|文件及 SHA-256|必须通过|必须拒绝|
|---|---|---|---|
|本次窗口、换版与同一登记 [C5340][C8419][C5358][C5362]|check_live.py 1d7e3e23f145380bc1cc278f948b5fd0af4f5312fd4f15ebd22fa112c3efa262 [C5363]|机器行与四件具名程序、登记公件和原三件一致，未点名启动壳只核摘要格式 [C5363][C5362]|只换旧截止点 [C5363][C5359]|
|原审签与软件来源 [C5314][C7980][C7981][C7925][C7926]|check_live.py 1d7e3e23f145380bc1cc278f948b5fd0af4f5312fd4f15ebd22fa112c3efa262 [C5363]|审核程序沿原令取固定原版，两项独立原锁在五槽内 [C5265][C1575][C5359]|只少一项原锁 [C5363][C1575]|
|审核身份与独立构建 [C5314][C7310][C1606][C5359]|check_live.py 1d7e3e23f145380bc1cc278f948b5fd0af4f5312fd4f15ebd22fa112c3efa262 [C5363]|仅四个行政关键字，依原加装与独立函数构建，保管人另核 [C5359][C5328][C7310]|仅增提案参数 [C5363][C5314]|
|本批回比与消费 [C5358][C5359][C5360][C7948]|check_live.py 1d7e3e23f145380bc1cc278f948b5fd0af4f5312fd4f15ebd22fa112c3efa262 [C5363]|原审核段七字段，保管端复构，身份核验保留在前台 [C5359][C5360][C7948]|只删 trust [C5363][C5360]|
|同根同源 [C5314][C5319]|check_live.py 1d7e3e23f145380bc1cc278f948b5fd0af4f5312fd4f15ebd22fa112c3efa262 [C5363]|指名原相对位置及软件原锁相符 [C5359][C5319]|只换文件名 [C5363][C5319]|

## 前提与扫描 [C7012]
本次只对普通程序版本和调用关系作出判断，真实角色凭据由原域随用随核，不生成替身签认 [C5314][C5363]。
原输出、本会话命令扫描及前提底单随终交，原程序按自身固定清单读本机普通依赖 [C5365][C5363][C7012]。

```claims
C1575 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\kit_o.py | d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b
C1606 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\owner_p.py | 09170a423a17b16e11e3c6c8c8cc8c81d3c489299069e99b96e8f6d32564c00a
C5265 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\review7.py | fde0a8997ae9929d591ce6bc34cec0d740f55698850b3a0c866d84d47f476649
C5314 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NDP_REVIEW_AND_WITNESS_30A.md | 1c65704de559654f7e69106a2f6e2964c2a520ba0b543e247181cbf311e3c399
C5315 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_NDP_REVIEW_AND_WITNESS_30A.txt | 68975f3ad32abcea238ec35000b6b9fde6d34f4b8da058bfec7f18d6481f4b69
C5317 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\records\zero30.txt | 6fc1ca30b11e6c06ddb99b6060c7c580ab279d10aa2ea6426425b0fd9381ae22
C5319 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\records\proof30.txt | a6a5ae805a9366becd5ebf754a97853817a3351121d4b26716e16d92cbf1d5c3
C5328 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\service_q3.py | 01bedb289774f01412c04cf359d55c6e33e0ca0f85320ceb17acef7bf594405d
C5340 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ND_BOOK_30A.md | 8cc50d0d82285f56b1b0104d8333835a892b6caebcffc78aa60ba42e7d3328ba
C5341 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ND_BOOK_30A.txt | ec76e44bb500e034165bb99db4a852947382152f337c5811d1890c7de36ded61
C5343 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\records\book30.txt | 13628c466afcf865ae2a990e5eb6c2bd1e07fed99d91cd43af9511137450c786
C5355 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\PLAN_R.md | bb562198900500ec1c7250878f37629e472c9ca4477a0f8d05eb76dfaaddf3ca
C5357 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\records\live30.txt | 45be4b82cc55986cbb0f07e2847149e81b06691caa26f5659802b54e10c0ec72
C5358 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\step_q8\bind8\CALL_LIVE.txt | c2adcfc471010e297716c7ce323eff41ccb5b01464fa2f2d3097bc8c07ab2cfa
C5359 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\step_q8\bind8\join_live.py | 0d7983f5d63eef6ce9d90f4fd172fbe48f593d9ae239ea60bdcff66213ec8b6c
C5360 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\step_q8\bind8\pack_live.py | 32710db2035612145ca5d454de78d5db93ea9e6de729521ac778833cf3d7f9f8
C5362 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\step_q8\bind8\records\link.txt | e11b30dd9bbf2bc264471e5e4959c72a0963039fd2d05d965c57f9adb1cc6440
C5363 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\check_live.py | 1d7e3e23f145380bc1cc278f948b5fd0af4f5312fd4f15ebd22fa112c3efa262
C5365 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\records\import_map.txt | b95936210782c2d7e8e1e8e9b97fdb6f96da75dd346d06fa741b8e9ae0d95727
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7310 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\owner_q2.py | ea9f60f072babc3b45e5dd961d42da99254e52adae4dcf90bed950833fab83b3
C7925 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n2\load_n2.py | fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7
C7926 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\SOFTWARE.tsv | 8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790
C7948 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\foreground6_r3.py | bb5956f4d2e34c4aa948c7202cf991353a5afea8b7db98eff164d8f4c0f45c4e
C7980 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\HANDOFF_ND_29Q7.md | 52f887df9265c4e354f7a992dcb9114a9b34af2db5a2c03de2dec0150796d4b8
C7981 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\CLAIMS_HANDOFF_ND_29Q7.txt | d653d8e1d7b47a8114774d4091ead09e3f72ba6605f6d57a0cecfa7a10fca9cf
C8419 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\nd_resource_30a.json | aa9cf31659ca3c19bc8b266d31353fde74d0a6979e4bb455d3002b79491d5ca7
```
