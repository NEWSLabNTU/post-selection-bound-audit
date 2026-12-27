# 复审请求 CL1135：AutoBot 多对象 WOMD 开标签前的走查表与证据清单，请找我漏掉的步骤

Tier 1 - 判错的代价：复审若只确认我已写的行，漏掉的步骤仍会在访问用掉之后发作；恢复途径：本件只读，不改任何文件，不连服务器，可重做 [N01]。
Action: read-only

写于 2026-12-13 23:46，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：一个没有参与过这条线的 GPT 家族会话（Codex）[N01]。执行方和我都是 Claude 家族，所以要跨家族看一遍 [N01]。

接替同目录的 `REVIEW_REQUEST_CL1135_MULTIOBJ_WOMD_WALK.md`：那一份被提交检查拒收（正文里写了一串没有绑定的摘要），没有交出过；本件去掉了那串摘要，其余不变 [N01]。

## 0 背景，只讲事实

- 这项分析要为三颗种子打开 WOMD 评估标签一次；访问记录一旦写下，任何失败都算这一次已用，不能重读 [C01]。
- 程序是一个标签进程加一个关在沙箱里的前向子进程，代码是冻结包 v4 [C02][C03]。取标签这一步调用登记读取程序里的类，只替换了构造函数 [C04]。
- 执行方做过的：无标签的全窗口比对、合成标签的完整演练与故障用例、一次真实取标签路径的无标签预检 [C01]。
- 我做了走查表和证据清单，并据此给执行方派了两件补做的事 [C05][C06][C07]。
- 我自己的判断已在发出本件之前另存；它的摘要由负责人在转发时一并给你，路径等你答完再给 [N01]。

## 1 请回答

1. 按真实次序读代码，走查表有没有漏掉的步骤、等待、共用资源或读完标签之后的写入？重点是访问记录写下之后 [C05]。
2. 走查表第 3 节说的那处次序问题，你读代码后同意吗？派发里的性质 P-1、P-2 照字面做，能不能把它演练到？不能的话差在哪里 [C05][C07]。
3. 证据清单有没有漏掉设计页、派发 CL1020-29、补充 CL1020-33 里要求“核对、相同、记录”的东西 [C06][C08][C09][C10]？
4. 起跑脚本要满足的性质 P-4 到 P-9 里，有没有一条照做了仍然挡不住它要挡的事 [C07]？
5. 你回答上面几问时缺哪些事实？请列出来 [N01]。

每条意见请给文件和行，并说它会造成什么后果；不涉及后果的措辞意见不用写 [N01]。

## 2 你可以读的

- 本件所在目录的四份：走查表、证据清单、派发、签字单 [C05][C06][C07][C11]。
- 冻结包 v4 的代码目录、预检脚本、交付报告与它的结果目录 [C01][C03][C12]。
- 登记读取程序的本机副本目录 [C04]。
- 设计页、派发 CL1020-29、补充 CL1020-33 [C08][C09][C10]。

不要读、不要列：任何真值、封存、确认集的目录；`T5\cl250_womd_eval_ledger_forward`；名字以 `cl` 加数字加 `s_` 开头的目录 [N01]。不连服务器 [N01]。

## 3 交回

写一份 `REVIEW_CL1135_MULTIOBJ_WOMD_WALK.md` 到下面访问块的写入目录，逐问作答，末尾附 claims 块并通过 commit_gate [N01]。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪些地方。出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C13]。

```access
READ   | pc  | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign
WRITE  | pc  | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\codex_review\*
READ   | pc  | T5\cl1005_multi_object_autobot_dev
READ   | pc  | T5\cl1005_multi_object_design
READ   | pc  | T5\cl1020_mtr_resume_release
READ   | pc  | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35
READ   | pc  | T5\cl635_skills_release_active
FORBID | pc  | T5\cl250_womd_eval_ledger_forward
FORBID | 241 | *
FORBID | 142 | *
FORBID | 118 | *
FORBID | 243 | *
```

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | c7c0f16068935f793c3b483120fd2e7bf03a7038e442dbb1b265e8d4d1909fbc
C02 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\deploy_womd_v4.tar | c870ea671892d7ed1a2df2c4b809cb251d54ce3715c436e1d327d080ef3cec73
C03 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_label.py | 1 | contains "Label process of the WOMD multi-object analysis"
C04 | line | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_gate.py | 58 | contains "class OnceReal(PV.RealProvider)"
C05 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\WALK_CL1135_MULTIOBJ_WOMD_20261213.md | 18738d82c373521404a12f5fb8d68c69097437c178103b77658e735455433e33
C06 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\EVIDENCE_CL1135_MULTIOBJ_WOMD_20261213.md | d26b78b38fa66d5f0df1e1490a4051d429020026c952d039fdb08a519f00e281
C07 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\DISPATCH_CL1135_MULTIOBJ_WOMD_PREFLIGHT_B_AND_LAUNCHER.md | a75232e077f145882df992e18ed9723b20666cf1511016b85d9197dd3ad23ff8
C08 | sha | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e
C09 | sha | T5\cl1020_mtr_resume_release\DISPATCH_CL1020_29_AUTOBOT_WOMD_MULTI_OBJECT.md | 0f1d2bbe085856b65e01a57750c13d737bd4744c94f98781e4715b4f72dc0e52
C10 | sha | T5\cl1020_mtr_resume_release\SUPPLEMENT_CL1020_33_MULTIOBJ_WOMD_CHECK_LAYOUT.md | d014b0df629f3f0621752ed437bd9cf6d0f047546dfba16358ba693e4e6f609c
C11 | sha | T5\cl1135_owner_2334_rulings_and_multiobject_womd_sign\SIGN_SHEET_CL1135_MULTIOBJ_WOMD_LABEL_ACCESS.md | 4f0cbb2dbf1c3ad6da30481116f5619113c4bd1090e3b062d412bff81437bafd
C12 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\preflight\preflight_real.py | cd97be3b2f379d61e3a0af067c737b619bf02e815ef434b2d6fb4703b00e7e25
C13 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的请求、范围、禁止事项与说明
```
