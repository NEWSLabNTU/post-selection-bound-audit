# 派发｜请 Codex 答复 NDPNet 零幅判据问询包
Tier 1 - 判错的代价是一轮问询作废；恢复途径：重问。本件只读文件、写一份答复，不起任何作业。
Action: none
写于 2026-12-19 22:36，主线总表（Claude 接手）。收件：一个新的 Codex 会话，会话名「NDPNet零幅判据问询·Codex」 [N01]。
**负责人转发本件即可开始** [N01]。

## 要做的事
读完问询包全文 [C01]，回答它第 8 节的八个问题 [N01]。这是一次独立意见问询：我们要的是你自己的判断和理由，不是对某个方案的背书 [N01]。

## 范围
- 可以只读打开问询包第 9 节列出的原文来核对事实；发现问询包与原文不符，请在答复里逐条指出，写明文件与所在段落 [N01]。
- 不要去找或猜起草方的判断，也不要读清单以外的文件来推断它 [N01]。
- 不连服务器，不运行任何程序或脚本，不读标签、真值、封存件 [N01]。
- 可以用子代理帮你读原文；进入答复的每一点由你自己核过 [N01]。

## 答复的写法
- 写成一个 Markdown 文件，放在下面访问块的写入目录里，文件名 RESPONSE_CODEX.md [N01]。
- 每题写：结论、理由、依据问询包的哪一条事实、把握有多大（用 0 到 1 的数）[N01]。
- 分清三类话：从条文和数据能推出的；你的判断；需要补量才能回答的。补量请写最小规模和它能区分什么 [N01]。
- 末尾列出：你读了哪些文件的哪些部分，哪些没读 [N01]。
- 写完就停，把文件路径和 SHA-256 报给负责人。不要顺手起草条文终稿或派发 [N01]。

## 防错
- 看不懂的地方写“看不懂”并说明卡在哪，不要猜 [N01]。
- 不要因为问询包的排列顺序推断哪条思路更受青睐；第 6 节的排列不分先后 [N01]。
- 你自己草稿过闸时只涉及标注的拒绝算工程问题：补标签或改措辞而不改实质，重新过闸，保留被拒回执；出现 MISMATCH 须停下 [N01]。
- 检查纪律照 v4 [C02]。

```access
READ | pc | T5\cl_mainline_ndpnet_zero_consult_20261219
READ | pc | T5\cl275_noise_controls_v0_2
READ | pc | T5\cl337_noise_addendum03
READ | pc | T5\cl428_womd_addendum04_freeze
READ | pc | T5\cl134_registration_amendment
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ | pc | T5\cl1197_proposal_ndpnet_zero_arm_criterion
READ | pc | T5\cl1277_ndpnet_v
READ | pc | T5\cl1298_ndp_v_scope
READ | pc | T5\cl1265_ndpnet06_243_zero_parallel
READ | pc | T5\cl1303_keyan10_mainlines\womd
READ | pc | T5\cl_mainline_review_243_20261219
READ | pc | T5\cl_mainline_supp_243_20261219
READ | pc | T5\cl_mainline_supp_243_replay_20261219
READ | pc | T5\cl1329_keyan11\ndp243\replay
READ | pc | T5\cl635_skills_release_active
WRITE | pc | T5\cl_mainline_ndpnet_zero_consult_20261219\response_codex\*
```

```claims
C01 | sha | T5\cl_mainline_ndpnet_zero_consult_20261219\PACKET_NDPNET_ZERO_CRITERION_20261219.md | d3f75bedef788f274f3d1245ae46f8b4fc86516a0ce182161f9da8b0aa64134f
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 起草方的要求与范围说明
```
