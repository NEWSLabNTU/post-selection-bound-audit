# W15　NDPNet 零幅校验例外审议材料 [C1800][C1802]

Tier 1 - 若将小样本鉴别外推到全账本，会误报原闸通过。以下按原参照分项审议 [C1800][C1803]。
Action: none
Kind: disclosure

**建议保留 N1、N2 原判失败，闸 R、V 继续停止。** 本次只请裁定两项诊断证据各可支持什么解释。原判后件在本次可用材料中**未查到**。十窗严格鉴别按总报告第六节第二小节收为已完成，不再追件 [C1800][C1802][C1803][C1807][C1809]。

## 1　N1　同窗正式 S0 为参照 [C1803][C1813]

**原判失败。** 06、07、08 各核 2,996,460 行。前 30 帧三颗均无坐标差超过原线的行。06、07 无首选变化，08 的 12 行首选变化集中于第 18 片同一窗。正式 S0 中两模态分数并列，首选轨迹前 30 帧的平均距离为 1.95 毫米 [C1820][C1803][C1813]。

**解释界限。** 坐标核对按同一模态比较，首选核对按各行最高分选轨迹。分数微扰足以切换模态。因此坐标未超线仍可能换首选。12 行共享一个窗，不能作为 12 个独立场景。非严格复放中相同程序也会换首选，现有材料未定位具体算子 [C1803][C1809][C1813]。

**请裁定。** 是否只允许把 08 该窗作为“并列附近的首选对执行波动敏感”的诊断例。建议限于此窗，不豁免首选检查，不从复放极值另定容差 [C1800][C1803][C1809]。

## 2　N2　正式账本同键动作为参照 [C1803][C1813]

**06 原判失败。07、08 未跑。** 06 的 3,150,786 行中，逐字节相同的有 0 行，未达到闸 V 的逐位一致要求。前 30 帧按原线有 3 行超线，集中于第 17 片一个窗，最大坐标差为 0.7437 毫米 [C1821][C1800][C1802][C1803][C1813]。

另有 10 行替换动作换了首选，涉及 9 个窗。两行分数并列，另八行相差一至两个计分单位，单改并列时的取法解释不了全部变化。按报告的无标签上界，每窗将 S0 距离加上替换行最大距离，无替换行时该项计 0。按全部 5,858 窗平均为 0.201 毫米 [C1822][C1803][C1813]。单窗最大为 255.4 毫米 [C1823][C1803][C1813]。这一上界描述输出变化，不能代作有标签误差变化或放行阈值 [C1803][C1809]。

**请裁定。** 是否仅接受严格鉴别作为所查窗内两路径一致的证据，继续保留全账本逐位失败。建议限于所查窗。若要改变原闸条件，应另案复核和裁定。此件不启动 07、08 [C1800][C1802][C1803][C1813]。

**两项共同的证据边界。** 首批四窗含每片各一异常窗、一对照窗，随后十窗来自 N2 06 的其余异常窗。严格设置下，所查 14 窗两路径按各自参照逐字节相同。与历史存档的比较仍有差异。所选窗并非全账本随机样本，不能据此推断其他窗、其他种子或认定历史某一边出错。总报告第 165–229、376、391、443–454、535–552 行 [C1802][C1803][C1809][C1813]。

### 核对记录 [C1804][C1805][C1816]

第零步六件摘要及相邻回执绑定、末行相符，未见派由与指定报告冲突。只核纸面引证，无新增实验性质。原件定位沿第 3 答，未开所指文件。第 07 版两技能、v4 及本岗 Codex 前提分类和原样扫描见 records/session_15.json、records/audit_15.txt。取页前 20 条命令、5 项变更，未命中破坏性操作或直连。取页后手补底单保存、扫描、本文、文证脚本与相邻回执。未接站或读取研究件 [C1800][C1801][C1802][C1806][C1807][C1808][C1809][C1810][C1811][C1812][C1813][C1814][C1815][C1816]。

**修订说明。** 本稿接替首稿供审议。首稿前言缺类型头，四条原值声明未被识别。首稿、首拒回执与首次输出原样留存 [C1832][C1833][C1834]。按修订单补入披露类型头并附本说明和文证，沿用原级别、动作、四条原值声明、依据与原判 [C1830][C1831][C1835][C1836][C1837]。

```claims
C1800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_W15_REVIEW_28I.md | dc3e498a16b13d036d094b4242c5270069a9462e7ac13e6431f317019c5a5a6d
C1801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_W15_REVIEW_28I.txt | 4b50d0a4ce6b20e0a836966d4afe8e515fbdf0b3952fafdc0dca100eb285e543
C1802 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_28i_q3.txt | 777eda860d281b9c705f454a67a2ae19b9fd710b5a8bc9f2504e3b6a30993497
C1803 | sha | T5\cl1329_keyan11\REPORT_TOTAL_KEYAN11_20261221.md | 90771f918118cf7be1aaa396a1963f2995a6ec4ea894ce9df1e5bad84ef39529
C1804 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1805 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1806 | sha | T5\cl1329_keyan11\w15_review_28i\zero_15.py | 8cf11c8cbb6bb8816780d54ca4cfa1e4236fb36eb6f280e45747d7b9a2f66883
C1807 | sha | T5\cl1329_keyan11\w15_review_28i\records\zero_15.txt | b7a4bcdcb3fb9e11b053a88bc487fc52b81150dee66a159c785adab58e8819bd
C1808 | sha | T5\cl1329_keyan11\w15_review_28i\source_15.py | 04e408cc595bf0d4002c1c91369710c8587c69a7018bede7884b6850d148f9e7
C1809 | sha | T5\cl1329_keyan11\w15_review_28i\records\source_15.txt | ea5719a06dff6f403737db22675caacc5c3b72f9ccca09416f5025804890a36c
C1810 | sha | T5\cl1329_keyan11\w15_review_28i\gate_i.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C1811 | sha | T5\cl1329_keyan11\w15_review_28i\pages_15.js | b5a9a1ada681794c72086df745756bb4c4d90ac2c62db782987424b96c6042f8
C1812 | sha | T5\cl1329_keyan11\w15_review_28i\citations_15.py | f207ac76594f9ffeb314316746dd3c3cc4b91652669c3984f5df312edad33a26
C1813 | sha | T5\cl1329_keyan11\w15_review_28i\records\citations_15.txt | 2ef343bbe5a63d2a2141ff2cd77a4d0b1d8e2a913abb8134b1060c760a7ac870
C1814 | sha | T5\cl1329_keyan11\w15_review_28i\records\session_15.json | 29e56664c543134884e7a598e8237772e945290d7b08f12a95df843275b95eb4
C1815 | sha | T5\cl1329_keyan11\w15_review_28i\audit_15.py | 74a1460865db45a8d38c3214602944982d58e00bb870181e3aa5a84ad4bf27f4
C1816 | sha | T5\cl1329_keyan11\w15_review_28i\records\audit_15.txt | beb5b01fc1a4aeadd5b6ea388dc64f4f154e6bef25fd068c0a67f1131822138c
C1820 | value | T5\cl1329_keyan11\REPORT_TOTAL_KEYAN11_20261221.md | 541 | \s(1\.95)\s | 1.95 | exact | single
C1821 | value | T5\cl1329_keyan11\REPORT_TOTAL_KEYAN11_20261221.md | 447 | \s(0\.7437)\s | 0.7437 | exact | single
C1822 | value | T5\cl1329_keyan11\REPORT_TOTAL_KEYAN11_20261221.md | 550 | \s(0\.201)\s | 0.201 | exact | single
C1823 | value | T5\cl1329_keyan11\REPORT_TOTAL_KEYAN11_20261221.md | 550 | \s(255\.4)\s | 255.4 | exact | single
C1830 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_W15_VALUE_KIND_28I.md | 4ff399c1207e39664149a6d792714d487baa95bea4c21959cc1229ae6fbeebd0
C1831 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_W15_VALUE_KIND_28I.txt | ca9abd31bbcf313df0b1207ebbfa9179c6b3e99b5b241a832e3db74976b65838
C1832 | sha | T5\cl1329_keyan11\w15_review_28i\W15_REVIEW_28I.md | 171c9d9e07a09e4e46a07c255748f4997b717e8fd89931f5ffed3d5913558585
C1833 | sha | T5\cl1329_keyan11\w15_review_28i\CLAIMS_W15_REVIEW_28I.txt | 8fec77f4fdcb1c4257199171f9d10f573c86e91b297a99daad95be372596da16
C1834 | sha | T5\cl1329_keyan11\w15_review_28i\records\gate_15.txt | 8eb0fff95c72baabe8d0c3e4fa34faa85c274e95ab584d9807d483f1873f14e2
C1835 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C1836 | sha | T5\cl1329_keyan11\w15_review_28i\zero15_r2.py | eb60ade52308f5ba04e6fcf5834472eb5989dcc28be9238b9cafb7c00e78155e
C1837 | sha | T5\cl1329_keyan11\w15_review_28i\records\zero15_r2.txt | 39982631db367481fa7b59ca8e1c272e7fdcf85ad8013c884b5f15c6ed253007
```
