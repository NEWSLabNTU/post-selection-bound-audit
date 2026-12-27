# 补正同门选择对照并追问额外改善与避免损失
Tier 1 - 经负责人明确要求补充更正。外部推断风险由独立复核处理。
Action: run T5\cl_mainline_fable_followup_20261217\one_followup.py

限本轮用户授权的科学复询。经 Anthropic 官方 Messages API 向 claude-fable-5-2 发送一次自含的更正问题，按实际用量付费，最多 64,000 输出 tokens。只传去标识设计和获准的已有汇总，不传原件、路径、账号、逐例、私表、真值或标签。密钥经环境送认证头。无自动重试，不影响任何实验进程。[C01][C02][C03][C18][C19]

更正上次遗漏的 S−U 7.076 mm，传入前次独立复算与逐系统分组贡献、全体权重和可识别性问题。依据为登记 1.0 的 145–147 行、补充 1.1 的 31–42 行、原解读 33–34 与 55 行、原汇总、上轮咨询及独立复算。只限现有结果的分析，不增加读取或授权。[C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C14][C15][C16][C17][C20][C22]

```access
READ | pc | T5\cl_mainline_fable_followup_20261217\QUESTION_FOLLOWUP.md
READ | pc | T5\cl_mainline_fable_followup_20261217\request.json
READ | pc | T5\cl_mainline_fable_followup_20261217\one_followup.py
WRITE | pc | T5\cl_mainline_fable_followup_20261217\sent_once.json
WRITE | pc | T5\cl_mainline_fable_followup_20261217\RECEIPT_FOLLOWUP.json
WRITE | pc | T5\cl_mainline_fable_followup_20261217\ANSWER_FOLLOWUP.md
WRITE | pc | T5\cl_mainline_fable_followup_20261217\PARTIAL_FOLLOWUP.txt
```

---

```claims
C01 | sha | T5\cl_mainline_fable_followup_20261217\QUESTION_FOLLOWUP.md | e33f3a8fa9effd2471f0d5937e5d7e1eb8a18b97ba0e87aaab8daff92f343dab
C02 | sha | T5\cl_mainline_fable_followup_20261217\request.json | 33761e000a37c96d4b216c18d90278d0871768fc89898acd887b5b07ae0c8eff
C03 | exec | T5\cl_mainline_fable_followup_20261217\one_followup.py | 0b0ada76dca863763b9d9cafe54abd7fd0ea575bff0840dfb3960222675fb92a
C04 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C05 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052
C06 | sha | T5\cl999_heldout_protected_build_prep\READING_7B_HELDOUT_SUMMARIES_20261211.md | f21c2c8a0cba7a06b8de57dfd7c4e2027c9ad9c98bf40f7e1b8334f06f31c048
C07 | sha | T5\cl1303_keyan10_mainlines\paper\REPORT_TABLE_r2.md | 9400e27c6d3454297ab72aabe7cd183ac561609d4fe06f581de8039891437422
C08 | sha | T5\cl1304_keyan10_execution\paper\CONTROL.tsv | 5181dc44cf5ffbecf8b90d9136bcf32cb191bf3f45fc5d1d2439319c08a5bba3
C09 | sha | T5\cl1303_keyan10_mainlines\paper\DISPLACEMENT.tsv | 3e143c5d0531f78a086a33db6bde472a6bb6c5a61458a3ddf4bc802c7fc22a75
C10 | sha | T5\cl1303_keyan10_mainlines\paper\BANDS.tsv | e522b4c344582e938464cf8411bb5749c98971b2d1e58f7e71d9d3c122c4551f
C11 | sha | T5\cl_mainline_fable_after1318_20261217\WITHIN_GATE.txt | 3edce01a2eddb794377d311a91a84174c123325a256e5124209abab8cb4be190
C12 | sha | T5\cl_mainline_fable_after1318_20261217\CHECK_FABLE.txt | 7600df712eca3879a2a53c2b9690587489312904d37f8993eac0695ebd98002b
C13 | sha | T5\cl_mainline_fable_after1318_20261217\ANSWER_FABLE_1318.md | b53db4b0d0e0097b57f9c3c1a18b6ee99195c2e1cefc6f35de053f54fc6ba7d6
C14 | sha | T5\cl_mainline_fable_after1318_20261217\REVIEW_FABLE_1318.md | 51add2c3331bf40d7831697b7537887ec6f568d500d68271b8766b9044b6701f
C15 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\contrasts_theta.json.indexed | bfbb88ccc73c875710ef6eec1da6f3c554b1417180c54793c687f67f1f77b6ce
C16 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\displacement_v11.json.indexed | 9c3b8fe6f9b05889f26756cec5da179f26fb4057c4069c98bb1ea203f355d57d
C17 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\summaries\registered\action_rates.json | 6b3c9b3b162f79cc67ffdfb4749ba13f7399b180eb3209ba9b3e5574831e2001
C18 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C19 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C20 | sha | T5\cl_mainline_fable_after1318_20261217\POINTS_AND_EXAMPLE.txt | 1e09f63bfdf43878c1dbfd772a6a859215bec5c0c03c93c52c838b2906745771
C22 | sha | T5\cl1303_keyan10_mainlines\paper\MEANS.tsv | c8b0df87be1e26516c66f13db3f1da24066e81157e3a9a939e38efd8fa378425
```
