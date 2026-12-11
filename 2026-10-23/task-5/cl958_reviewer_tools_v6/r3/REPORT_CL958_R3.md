# CL958 v6 r3 交付报告（补充 04）

级别 1 - 数字覆盖漏检会把无出处的数带入冻结文本；修订版独立存放，供审查方用新增用例复核。
Action: none

r3 已完成 A1–A7、B1–B4 与 C1–C3。在统筹提供的两个原样副本中，u8 检出未覆盖的上端 1.780；u9 分别检出上端 1.780 和无出处的 0.95。上端改成有原件支持的 1.781 并逐项补齐声明后，两份正例均通过。[C13][C14][C15][C16][C17][C18][C19]

## 1 第 0 步、实现与验收计划

补充 04 的摘要与转发值、旁列 PASS 回执一致。收到时逐项核对补充件绑定的摘要、裁定行、原报告行和 r2 的 u8/u9 两份 PASS 回执。首版报告绑定的 34 份文件、r2 报告绑定的 30 份文件，在本轮开始及收尾均与原摘要相符。[C12][C26]

七个生产交付文件中，改动集中在规则模块和使用说明。规则先排除原有豁免写法，再检查同句每次出现的小数、百分数与零短语；在正文和声明之间按显示精度、符号及百分号比较，统一两种负号和百分号字形。每个未覆盖的出现位置均输出一条旗标，同句相同写法的重复出现可共用一个匹配值。nonvalue 需填写数字清单和理由，每次使用这个标签时，清单中的数均须出现在当句。提交入口、统一入口、取号、探针和合成示例五份程序与 r2 同摘要。[C01][C02][C03][C04][C05][C06][C07][C08][C09]

计划与脚本摘要在首跑前记录，收尾复算一致。A1 按补充 01、02 在工作副本执行，先复现 v5，再测 r3，两轮经平台分别核准；其余验收在本机沙箱内。A4 继续使用首轮已保存的相同十份全文副本。A3、B4、C2 都是描述性测量。[C10][C11][C13][C14][C15][C26]

## 2 回归验收

|项目|本轮观察|
|---|---|
|A1|26 个用例加 3 个附加情形，两版原版 Bash 自测均退出 0，两份原始输出逐字节相同。原已拒的 b01 在第 6、10 行，b02、b11、b13 各在第 6 行多出 P10，案例全名与原句在结果索引。[C13][C24][C30][C31][C32][C33]|
|A2、A6|原 r3 候选稿的 0.111 下端、写成零的非零点值及转述归属，以及 CL949 的期望依据和应失败依据，五个目标仍被拒。按原判据检查正向副本，目标旗标消失；整篇旧稿的其他诊断保留。[C13]|
|A3、A4|五份范围内语料按原文逐份复跑，数字计数见下表。十份范围外文件在 v5 与 r3 的退出码及有序旗标逐份相同。全名单和输入位置在结果索引。[C13][C20][C24]|
|A5、A7|原定数值、引语、口径、冻结概率、短路、冻结件身份、取号与绑定正反例通过验收。真实 T5 仅取号一次，输出 962。M2 三类合格依据、三类不合格依据及 launch 边界符合原判据。恒等核对与独立核对对同一注入分别退出 1、0。[C13][C24]|
|B1、B2|禁止删除时连续创建 1、2 两个目录，根内正好两个目标目录。两处标题、三处“由负责人裁定”、一处“负责人没有裁定”保持豁免；两条指定转述仍触发 P3。[C14]|
|B3、B4|描述性应失败句可用 nonacceptance，CL949 两个目标句挂此标签仍分别缺期望依据与管辖行。原样派发相对 v5 仍新增 15 条旗标，v5 共 1 条、r3 共 16 条。[C14][C23]|

## 3 逐数验收与迁移

**C1 的原稿、修复与反例。** 上端独立绑定 CL900 报告第 29 行的 1.78063847，upper 保留三位得到 1.781。给 u8 只绑下端时，上端单独报缺；给 u9 增补上端后，用四段 nonvalue 点名 0.95 并说明示例用途，得到 PASS。这里的 0.95 作为示例豁免，实测上端由 value 验证。[C15][C16][C17][C18][C19][C25]

|单项变化|实际结果|
|---|---|
|上端正文及声明均写 1.780|P2 找到同句写出值，P1 按原件向上取整拒绝。 [C15]|
|正文保留 0.95，说明改点名 0.96|分别报告 0.95 未覆盖、0.96 未出现。 [C15]|
|给 u9 使用旧的三段 nonvalue|声明格式被拒，0.95 仍报未覆盖。 [C15]|
|同一句含“为零”与示例百分数，用同一清单点名|通过，清单中的“零”覆盖该零短语，负号和百分号的两种写法匹配。 [C15]|

**C2 的实际标注负担。** r2 对缺少绑定的句子记一条 P2，r3 对每个未覆盖的数记一条。表中 P3、P4 为 r3 观察值，与 r2 相同。[C13][C14][C20]

|语料|r2 P2|r3 P2|差额|P3|P4|
|---|---:|---:|---:|---:|---:|
|留出补充 r11|13|22|+9|5|0|
|版本页 r8|1|1|0|2|0|
|勘误 r4|8|17|+9|9|0|
|WOMD 冻结裁定|0|0|0|1|0|
|留出冻结裁定|0|0|0|1|0|
|合计|22|40|+18|18|0|

沿用先前逐句处置判断，将对应的本轮 58 项分为 27 项可绑 value、4 项可直接绑 ruling、13 项需 nonvalue 说明、14 项需调整归属或措辞。这是由已有编辑判断汇总的估计；逐数旗标是实际运行结果。[C20][C22]

**C3 的五个迁移用例。** 逐个比较 r2、r3 工作副本中的用例全文，差异仅为新增数字栏。旧理由、正文、其余声明及预定判据保持一致。原声明与新声明全文列于迁移表。[C15][C21]

|用例|新增点名值|r2 → r3 退出码|
|---|---|---|
|a5_nonvalue_ok|1.25|0 → 0|
|a5_nonvalue_bad|1.25|1 → 1|
|a5_probability_ok|75%|0 → 0|
|a5_probability_wrong|65%|1 → 1|
|a5_probability_absent|75%|1 → 1|

## 前提与交付状态

原始输出、处置表、比较脚本和已绑定门禁回显的依赖在前提底单中按陈述编号列出。Codex 扫描覆盖本轮派发至交付索引生成时共 30 次外层调用，无子会话和服务器命令。扫描按命令文本记录，未跟踪操作系统底层每一次文件访问；后续编写本报告及运行现行 v5 提交检查晚于该快照。[C24][C26][C27][C28][C29]

交付停在审查方复核。现行入口为 v5，启用由负责人另行裁定。[C12][C24]

```claims
C01 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C02 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C03 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C04 | sha | T5\cl958_reviewer_tools_v6\r3\new_folder.py | 129280f7c362f782da2c552c80e1a79fb989bb672a222da05f994f7b98184f38
C05 | sha | T5\cl958_reviewer_tools_v6\r3\mutation_probe.py | 4a6166128ff9f4d9b1a055bb5c62beabade9a8818ab2fba32c7a5595c29ce10c
C06 | sha | T5\cl958_reviewer_tools_v6\r3\probe_example.py | 89fd5252b8187bf4ace4d91fc8d2698dd9c922481416d20e15d471f58cbe3dc1
C07 | sha | T5\cl958_reviewer_tools_v6\r3\README_v6.md | 71b8b0878a4a115a1ce4c154fb06b509adb45f06811c5de56345ac809829d2d9
C08 | sha | T5\cl958_reviewer_tools_v6\r3\REVISION_NOTES.md | 99e30f7fb62eec768f258383ebec9883082d6ada0c57c948543b2dbc3e2dbdb0
C09 | sha | T5\cl958_reviewer_tools_v6\r3\records\production.diff | 4bb96483bc7431b7979ecdfbfc487d843b7fb3dc89d6d58eb671eec09f832c34
C10 | sha | T5\cl958_reviewer_tools_v6\r3\ACCEPTANCE_PLAN_R3.md | ac7b65cfe8e1ce9ff2facd0a486c440d4ac28bf09a419eabdf95a5e853dc2e4e
C11 | sha | T5\cl958_reviewer_tools_v6\r3\records\PRE_RUN.txt | 2bd491ff97b64ddf9f2408b1c4cda83bb608e35954b35e2f11984194d629d5de
C12 | sha | T5\cl958_reviewer_tools_v6\r3\records\step0.txt | fb23f93c2e6da7ba696aca2efbb96bc01026c2a30059988f06c16699f22942c5
C13 | sha | T5\cl958_reviewer_tools_v6\r3\records\accept_supp02.txt | 0b3cf83a0f468827df964d49b4d0af932367132e207c8513b2f5a8e7bcf534cf
C14 | sha | T5\cl958_reviewer_tools_v6\r3\records\b_results.txt | 4be6deef3dcf47bc674295735e42cb32b90b6aabcb8dd72a4846e9eba57442c5
C15 | sha | T5\cl958_reviewer_tools_v6\r3\records\c_results.txt | 2662f2746ec1180c775c924d0dacd43e4f79d8402ba387b240ed8df3451d5e24
C16 | sha | T5\cl958_reviewer_tools_v6\r3\records\c1_u8_original.txt | 30dd2888a82df21346635827bc18adf40271f562f1278a97d03d4ac6c3a31a03
C17 | sha | T5\cl958_reviewer_tools_v6\r3\records\c1_u9_original.txt | 38c8c870610a8e45f101356225e6089378fa03011df6e556c384571ad5761d6c
C18 | sha | T5\cl958_reviewer_tools_v6\r3\records\c1_u8_fixed.txt | 97d02214bc6ab5ceb2769cf20a8fbbee99cd77cc1b3fddda8f546e2bf9cbd7c9
C19 | sha | T5\cl958_reviewer_tools_v6\r3\records\c1_u9_named.txt | 6406151edfbabcef118b999b2c999b3d8f7a9f724c1f02e2c68346cdc6223c29
C20 | sha | T5\cl958_reviewer_tools_v6\r3\records\c2_counts.tsv | a3ffa97773ae810bae92d2386200a08763b4289fe47dda97105a3d7ecdea911e
C21 | sha | T5\cl958_reviewer_tools_v6\r3\records\c3_migrations.tsv | 7faf10ba1674c28fa9dab0dd6dbbbee17da2b08450fb5c05f09fe6978f5fbf79
C22 | sha | T5\cl958_reviewer_tools_v6\r3\records\a3_cost_r3.tsv | 3aaa1d57e19f0c09c5a045c31cf06bac989dd4b3ca9453dd76bda4d5f1eb9eaf
C23 | sha | T5\cl958_reviewer_tools_v6\r3\records\b4_delta.json | 81a9ffdf57b5f52307412b6f671d6d97e8cc43e70179199b37f53f902d12dee0
C24 | sha | T5\cl958_reviewer_tools_v6\r3\selftest_v6\RESULTS.txt | 1451f7c862be065da5eaf3ab52d78964aa6e1b81bce7b1a2d519bfab8b7ef0b8
C25 | sha | T5\cl958_reviewer_tools_v6\r3\selftest_v6\check_c.py | a51265481a70a81b1fc7e187d2af6eb4d9651795d0ec7c528c44cef7cb2b44d5
C26 | sha | T5\cl958_reviewer_tools_v6\r3\records\closeout.txt | 88189e2930ba7442116a449324e601e5d5c21455baa57bd3d0706878791df21f
C27 | sha | T5\cl958_reviewer_tools_v6\r3\records\premises.tsv | d158361de2e3ea63ffc7864feb174c7c249a5ef2216de6790da60882f594dc5b
C28 | sha | T5\cl958_reviewer_tools_v6\r3\records\codex_calls.jsonl | eb71b36b1b82b15122d2f2e1bcdc71eff4d3f79be0901696041ece2b300124c5
C29 | sha | T5\cl958_reviewer_tools_v6\r3\records\destructive_mentions.txt | d40d575168b4574f0ccc8530f1739e6621bb544090d0aae1b4a6e4f460dc5f64
C30 | sha | T5\cl958_reviewer_tools_v6\r3\work\a1\bash_v5.out | 596a64f31f95275be0993f32781e101f85f9f012921d79b8df2fbfc72ed468b9
C31 | sha | T5\cl958_reviewer_tools_v6\r3\work\a1\bash_v6.out | 596a64f31f95275be0993f32781e101f85f9f012921d79b8df2fbfc72ed468b9
C32 | sha | T5\cl958_reviewer_tools_v6\r3\work\a1\bash_v5.exit | 5feceb66ffc86f38d952786c6d696c79c2dbc239dd4e91b46729d73a27fb57e9
C33 | sha | T5\cl958_reviewer_tools_v6\r3\work\a1\bash_v6.exit | 5feceb66ffc86f38d952786c6d696c79c2dbc239dd4e91b46729d73a27fb57e9
```

