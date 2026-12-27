# 两轮结果的独立复议范围

Tier 1 - 单次方法咨询。只采用经汇总复算支持的建议。
Action: run T5\cl_mainline_next_keyan11_20261218\consult\one_models.py

CL635 · v6。负责人指定通过 Claude API 征询 claude-fable-5-2。单次调用按使用量计费，输出上限 40000 tokens。请求正文取自已核的匿名方法与汇总问题。[C17][C18] 认证头使用官方端点。[C19][C20]回复只供本会话核验。无自动重试，未授权实验变更。[C01][C02][C03][C15][C16]

复用上轮问题的已核正式量与设计，加入出手与未出手、同窗对照、噪声及符号推论。[C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C14]

```access
READ | pc | T5\cl_mainline_next_keyan11_20261218\consult\QUESTION_MODELS.md
READ | pc | T5\cl_mainline_next_keyan11_20261218\consult\request.json
READ | pc | T5\cl_mainline_next_keyan11_20261218\consult\one_models.py
WRITE | pc | T5\cl_mainline_next_keyan11_20261218\consult\sent_once.json
WRITE | pc | T5\cl_mainline_next_keyan11_20261218\consult\RECEIPT_MODELS.json
WRITE | pc | T5\cl_mainline_next_keyan11_20261218\consult\ANSWER_MODELS.md
WRITE | pc | T5\cl_mainline_next_keyan11_20261218\consult\PARTIAL_MODELS.txt
```

## 证据索引

```claims
C01 | sha | T5\cl_mainline_next_keyan11_20261218\consult\QUESTION_MODELS.md | 8b3a868a780f51ace1e37df48d26fef0daa628d92ec8ced1cac52df04362e2bd
C02 | sha | T5\cl_mainline_next_keyan11_20261218\consult\request.json | deb011e6e3d5ddbdb50b9a941c3ef46b987bb7fd9dbf039da96fef544aa54872
C03 | exec | T5\cl_mainline_next_keyan11_20261218\consult\one_models.py | 3e03473c29093fdf29ce7fb6cc56d862e48db42c2f5f99d7cb323e08a38ee451
C04 | sha | T5\cl_mainline_fable_2models_20261218\QUESTION_MODELS.md | b644fe2e1768c905e139a3656f1d0683421ef42534bc88e6f45031a19c0bb782
C05 | sha | T5\cl1329_keyan11\REPLY_SUPP_W2_KEYAN11_20261218_r3.md | 5b16365a17da7450d7e3bd85cb9d95af502fa67fd62541bebe3d613abd908c4e
C06 | sha | T5\cl_mainline_review_1329_20261218\REVIEW_CL1329_r2.md | b3731e5b5fbc95ebf4ffb838e1e0c70ac11481dc4147202fae5fd8c284606ed4
C07 | sha | T5\cl_mainline_review_1329_20261218\CHECK29.txt | 0464ede03e219e25f1efb030aa98405462a4d15f1d101a48bb87537f6a8e62f0
C08 | sha | T5\cl_mainline_next_after1328_20261218\WF_SUMMARY_ONLY.txt | 75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964
C09 | sha | T5\cl1323_arm241\RECEIPT_9679.json | 55aff196c1efce8552e0afa0de245e4b57facd5cc0e606a9c3c34f5e7001e7ea
C10 | sha | T5\cl1303_keyan10_mainlines\paper\BANDS.tsv | e522b4c344582e938464cf8411bb5749c98971b2d1e58f7e71d9d3c122c4551f
C11 | sha | T5\cl1304_keyan10_execution\paper\CONTROL.tsv | 5181dc44cf5ffbecf8b90d9136bcf32cb191bf3f45fc5d1d2439319c08a5bba3
C12 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C13 | sha | T5\cl1303_keyan10_mainlines\work\MEMO.md | 606c504a07ba05349765eea248754a378bedf10941e30e835cea3ba094e05631
C14 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C15 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C16 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C17 | line | T5\cl_mainline_next_keyan11_20261218\consult\one_models.py | 14 | contains "QUESTION_MODELS.md"
C18 | line | T5\cl_mainline_next_keyan11_20261218\consult\one_models.py | 18 | contains "content=q.decode"
C19 | line | T5\cl_mainline_next_keyan11_20261218\consult\one_models.py | 26 | contains "https://api.anthropic.com/v1/messages"
C20 | line | T5\cl_mainline_next_keyan11_20261218\consult\one_models.py | 32 | contains "content=body"
```
