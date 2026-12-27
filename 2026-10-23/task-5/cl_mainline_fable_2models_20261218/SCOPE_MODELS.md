# 两模型科学咨询范围

Tier 1 - 单次匿名汇总咨询，评议由本会话复核后供负责人参考。
Action: run T5\cl_mainline_fable_2models_20261218\one_models.py

按负责人本轮直接授权，调用一次 Claude API 的 claude-fable-5-2，按实际用量付费，上限 40,000 输出 tokens。只发送已核过的自含方法问题和经负责人授权用于咨询的汇总数字。密钥只用作官方端点的认证头。不转发回执原件、身份、路径、逐窗、私表、标签、真值，不接实验进程，不自动重试。[C01][C02][C03][C16][C17]

咨询依据为两套正式主表、分解、出手、均匀替换对照、原判读和既有上界审计记录。咨询意见不变更注册、结论或读取权限。[C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C14][C15]

```access
READ | pc | T5\cl_mainline_fable_2models_20261218\QUESTION_MODELS.md
READ | pc | T5\cl_mainline_fable_2models_20261218\request.json
READ | pc | T5\cl_mainline_fable_2models_20261218\one_models.py
WRITE | pc | T5\cl_mainline_fable_2models_20261218\sent_once.json
WRITE | pc | T5\cl_mainline_fable_2models_20261218\RECEIPT_MODELS.json
WRITE | pc | T5\cl_mainline_fable_2models_20261218\ANSWER_MODELS.md
WRITE | pc | T5\cl_mainline_fable_2models_20261218\PARTIAL_MODELS.txt
```

---

## 证据索引

```claims
C01 | sha | T5\cl_mainline_fable_2models_20261218\QUESTION_MODELS.md | b644fe2e1768c905e139a3656f1d0683421ef42534bc88e6f45031a19c0bb782
C02 | sha | T5\cl_mainline_fable_2models_20261218\request.json | 140609aa1e778b83177cf3faf127c7eccb81d6f6bcb491c8598f864d5b15bdc3
C03 | exec | T5\cl_mainline_fable_2models_20261218\one_models.py | 41c167ee23c34f67e4e9ac425003b24d0cf59fe0e0889a3d311bcd1c6062df3d
C04 | sha | T5\cl_mainline_next_after1328_20261218\WAYFORMER_WOMD_FIRST_READ.md | 5f42b7040c21f25bc80d2d760c801eabd0b330f185c0b79b3f25084a6d3d8761
C05 | sha | T5\cl_mainline_next_after1328_20261218\WF_SUMMARY_ONLY.txt | 75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964
C06 | sha | T5\cl1324_keyan10\AUTOBOT_MAIN.tsv | 748e54c6f6055651ea37b327bb23aab696728bb72f7d14184796404aabe4e090
C07 | sha | T5\cl1323_keyan10\AUTOBOT_WOMD.tsv | 4e160f8749c6b2256e95cef9e564c40af141e7ce924a844f55e01669d3372701
C08 | sha | T5\cl1303_keyan10_mainlines\paper\DISPLACEMENT.tsv | 3e143c5d0531f78a086a33db6bde472a6bb6c5a61458a3ddf4bc802c7fc22a75
C09 | sha | T5\cl1304_keyan10_execution\paper\CONTROL.tsv | 5181dc44cf5ffbecf8b90d9136bcf32cb191bf3f45fc5d1d2439319c08a5bba3
C10 | sha | T5\cl1320_keyan10\OWNER_SECTION2.txt | bc4287382f3e7898c9f6e4d49e2da2e252a6a69cfc48f4c4db175ee67704b191
C11 | sha | T5\cl_mainline_fable_followup_20261217\QUESTION_FOLLOWUP.md | e33f3a8fa9effd2471f0d5937e5d7e1eb8a18b97ba0e87aaab8daff92f343dab
C12 | sha | T5\cl1325_keyan10\SUMMARY_CL1325_r2.md | ed1e61298246bdc94306199f1374512b0854eb46953977f614b584942579dcb2
C13 | sha | T5\cl1320_keyan10\SUMMARY_CL1320_r2.md | e28f31a147447d27bc245d264da8e85bda6f05f0c326aa3df33f086bb825aca9
C14 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C15 | sha | T5\cl_mainline_fable_after1318_20261217\QUESTION_FABLE_1318.md | 710cd72376a08c327852570def096e70575f1cc3c260bc00cdaa615005ddbede
C16 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C17 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
```
