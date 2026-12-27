# 派发｜请一个 Claude Code 会话把 NDPNet 零幅判据第二轮问询包分别送给 Fable 与 GPT 两个接口并取回答复
Tier 1 - 判错的代价是一轮问询作废；恢复途径：重问。本件只读四个文件、每家调用一次接口、写回答复，不起任何服务器作业。
Action: none
写于 2026-12-20 00:09，主线总表（Claude 接手）。收件：一个新的 Claude Code 会话，会话名「NDPNet零幅判据问询·第二轮」 [N01]。
**负责人转发本件即可开始** [N01]。

## 要做的事
把第二轮问询包和它的三份附件拼成一份材料，分别经接口发给 Fable 与 GPT，各取回一份答复，原样存盘 [N01]。两次调用互相独立：不把一家的本轮答复给另一家看 [N01]。你是传递者，不是答复者 [N01]。

## 怎样发
1. 先核四个文件的摘要与本件声明块所记相同；任何一个不同就停下报告，不发 [N01]。
2. 用户消息按下面的顺序拼成，各部分之间空一行，除此之外不加任何字 [N01]：
   - 固定的开场白，逐字如下：`下面是一份独立意见问询包（第二轮）和三份附件。请通读后回答问询包第 8 节的十个问题。每题写结论、理由、依据的是哪一条事实、把握有多大（0 到 1）。请分清：从条文和数据能推出的、你的判断、需要补量才能回答的。你无法打开文中引用的文件，只依据这里的文字作答；认为事实不足，请在第 10 题说明。`
   - 第二轮问询包的全部字节，按 UTF-8 解码后原样放入，包括末尾的出处清单与声明块 [C01]。
   - 单独一行 `===== 附件一：第一轮问询包全文 =====`，然后是第一轮问询包全文 [C02]。
   - 单独一行 `===== 附件二：第一轮 Fable 的答复全文 =====`，然后是该答复全文 [C03]。
   - 单独一行 `===== 附件三：第一轮 GPT 的答复全文 =====`，然后是该答复全文 [C04]。
3. 两家收到的用户消息必须逐字节相同；把这份消息体的 SHA-256 记下来 [N01]。
4. 不设系统提示词；不附带别的文件、你的看法、历史对话或任何摘要 [N01]。
5. 模型用上一轮两份请求记录里记的那两个模型标识 [N01]。两家都用该接口允许的最高一档推理强度，输出长度上限设得足够大，免得截断；实际用的参数照记 [N01]。上一轮 GPT 一侧的推理量只有几百，本轮请先确认推理强度的参数确实生效再发 [N01]。
6. 每家只发一次。接口报错可以用完全相同的请求体重发一次；仍失败就停下报告，不改写请求 [N01]。

## 存什么
放在访问块的两个写入目录里，一家一个目录 [N01]：
- 答复正文一份：接口返回的正文，逐字，不润色、不删节、不加标题 [N01]。
- 请求记录一份：模型标识、时间、参数、消息体摘要、返回的用量（含推理用量）与结束原因 [N01]。
写完把四个文件的路径和 SHA-256 报给负责人，然后停 [N01]。

## 防错
- 不要自己回答问询包里的问题，也不要在答复后面加评语或对比 [N01]。
- 不要去找或读起草方的判断与草稿；除访问块列出的文件外不读 T5 下别的文件 [N01]。
- 接口密钥照你们已有的安排取用，不要把它写进任何文件、日志或答复，也不要在对话里显示 [N01]。
- 答复被截断（结束原因不是正常结束）时，照实记录并报告，不要用“请继续”续写后拼接，等我定 [N01]。
- commit_gate 对你自己未交付草稿的拒绝，只涉及标注的，算工程问题：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执；出现 MISMATCH 仍须停下 [N01]。
- 检查纪律照 v4 [C05]。

```access
READ | pc | T5\cl_mainline_ndpnet_zero_consult2_20261220\PACKET_R2_NDPNET_ZERO_CRITERION_20261220.md
READ | pc | T5\cl_mainline_ndpnet_zero_consult_20261219\PACKET_NDPNET_ZERO_CRITERION_20261219.md
READ | pc | T5\cl_mainline_ndpnet_zero_consult_20261219\response_fable
READ | pc | T5\cl_mainline_ndpnet_zero_consult_20261219\response_gpt63astra
READ | pc | T5\cl635_skills_release_active
WRITE | pc | T5\cl_mainline_ndpnet_zero_consult2_20261220\response_fable\*
WRITE | pc | T5\cl_mainline_ndpnet_zero_consult2_20261220\response_gpt\*
```

```claims
C01 | sha | T5\cl_mainline_ndpnet_zero_consult2_20261220\PACKET_R2_NDPNET_ZERO_CRITERION_20261220.md | e8b26ef22c010c9fb22e954eb52c0e919769a7a4e72c139e83ce1ab8c9e18568
C02 | sha | T5\cl_mainline_ndpnet_zero_consult_20261219\PACKET_NDPNET_ZERO_CRITERION_20261219.md | d3f75bedef788f274f3d1245ae46f8b4fc86516a0ce182161f9da8b0aa64134f
C03 | sha | T5\cl_mainline_ndpnet_zero_consult_20261219\response_fable\RESPONSE_FABLE.md | 4b09e7c617b7855ad6d04d9a0c8b781c31310174a7cc3d5c0d56117ad28ae559
C04 | sha | T5\cl_mainline_ndpnet_zero_consult_20261219\response_gpt63astra\RESPONSE_GPT63ASTRA.md | 0f3600c30ca526729f722bc2b472f5730c36243eaf14cd3821fbb000ea2656fb
C05 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 起草方的要求与范围说明
```
