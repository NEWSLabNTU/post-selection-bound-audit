# CL1221 | B 单次补发并先保存事件流 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: run T5\cl1221_scientific_consultations\stream_b_once.py

科研（9） · 2026-12-14 22:44 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

C03 为负责人在 C04 保存失败后对原问题的补发授权。原问题 C01 字节不变，无新附件，无工具。C05 所记未补发是批准前状态。C06 的旧客户端不再使用。仅执行 C02，取代旧的保存程序 [C10][C02][C03][C06][N01]。仅限一次，官方 Anthropic，使用同一模型 [C10][C02][C03][N01]。上限调高至 128000，流式接收，每块落盘，末尾同步，然后按顺序提取所有可见正文。无自动重试，独占新建锁定，原响应流仅在本机保留，不外传 [C10][C02][N01]。完成条件为模型吻合、正文非空且闭合、正常终止和写后原字节相符，网络异常只保存收到的部分，不再请求，不挑选答案 [C01][C02][C03][C04][C05][C06][N01]。

```access
READ | pc | T5\cl1221_scientific_consultations\QUESTION_CL1221_B_r2.md
READ | pc | T5\cl1221_scientific_consultations\stream_b_once.py
WRITE | pc | T5\cl1221_scientific_consultations\B_SECOND.sse
WRITE | pc | T5\cl1221_scientific_consultations\RAW_CL1221_B.md
WRITE | pc | T5\cl1221_scientific_consultations\B_SECOND_RECEIPT.txt
```

```claims
C01 | sha | T5\cl1221_scientific_consultations\QUESTION_CL1221_B_r2.md | 964d7347a07694fcd42cb1b6957e01f7fe4314edb41c1acc164d9bfd19905ba5
C02 | exec | T5\cl1221_scientific_consultations\stream_b_once.py | c9b147b6fafb948bc8dee0375a567e8fb7aebbbfccd554c16df06ffdfdaac617
C03 | sha | T5\cl1221_scientific_consultations\OWNER_B_ONCE.txt | f23ca2a16605e2b02efbc631483cc21dbe8c6917e12a3735ac1d682ec3fb97aa
C04 | sha | T5\cl1221_scientific_consultations\B_FIRST_FAILURE.txt | 7bd4bf4f691ef3c1fbf8da04f112132ea2c3bf414b719cf3d828c1f1f039c18d
C05 | sha | T5\cl1221_scientific_consultations\GATE_CL1221_ADVICE.md | e772da575c60c8f670f514a9d3d2d0d60ae5411bbcc91836608cfdfdb09b8f37
C06 | sha | T5\cl1221_scientific_consultations\PLAN_CL1221_B_RECOVERY.md | 81d0b090c89f23b719ae06637e49e1c9eb8d73e386ce4ee43dd6de3f40c475de
C10 | plan | CL1221.B.once.same-prompt-model.no-retry.persist-before-parse
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
