# MTR WOMD 28H · A04 本机适配验收计划 [C01][C02]
Tier 1 - 误丢窗、截短原池或将缺证判成否会改变支持。用合成投影核实，再由原岗另核实用依据 [C01][C13]。
Action: none

## 0　范围

第 07 版两技能、纪律 v4 及本单等七对正文和回执核妥。上单给本岗字段定义，共用距离沿修订，计数沿 28E，均无逐格实用证明。未见本岗冲突证据。此处只定虚构字段适配的事前计划，W21 和 A03 分开交文证 [C01][C02][C03][C05][C07][C09][C11][C13][C14][C15][C20][C21][C31]。

## 1　每行用同目录脚本及固定手例 [C38][C39][C40][C41]

输入为 casebook_h.tsv 定义的虚构手例及 example_h.py。正例同一份 BASE 和 TIME，一次进入适配，随后逐个单改。缺必要字段时报 Missing，矛盾报 Invalid，未知资格保留 None。把单改错误接为正例或吞掉缺项都算失败。输出留 records/check_projection_h.txt。文证先过再核一次，程序及计划前后按同摘要核验。核对不运行汇总、计数、距离或旧试验 [C01][C22][C38][C39][C40][C41]。

|性质|路径与 SHA-256|正例与独立预期 [C38][C41]|单改反例及须识别的结果|根据|
|---|---|---|---|---|
|授权范围和同批字段|check_projection_h_r2.py cee58cf4f5d992af3027a4aad57681b534bcab3626d505f368f3c60cf0aedf65|BASE 原序、主视图、全窗、独立历史声明齐，接同一虚构批|E01–04 撤一位须分别报缺，E07 换一批名拒接|派发第 9、11 行，共用 28D 和 28E [C01][C07][C11][C38][C41]|
|原评测序|check_projection_h_r2.py cee58cf4f5d992af3027a4aad57681b534bcab3626d505f368f3c60cf0aedf65|三列保持 z、a、m，不按字典位改排|E05 交换支持列顺序、E06 重键、E08 改原位，分别拒 order、duplicate-key、source-id|本岗 28D 第一节 [C13][C38][C41]|
|截断前对象池|check_projection_h_r2.py cee58cf4f5d992af3027a4aad57681b534bcab3626d505f368f3c60cf0aedf65|首末窗各有 31 个非自车槽与两名候选，按原排名还原，另窗只一名非自车|E09–11 改排序、删原池末名、换候选顺序，E20、24 改占用或首槽，均按手表拒绝|本岗 28D 第一、二节 [C13][C38][C41]|
|实际动作和资格|check_projection_h_r2.py cee58cf4f5d992af3027a4aad57681b534bcab3626d505f368f3c60cf0aedf65|首窗合法对逐个比对，中窗无替换，末窗缺独证为未知|E12–14、22–23 的缺动作、错槽、错签收、错候选和改类型均拒。E18 撤动作列须报缺，判不可换须失败|本岗 28D 第二节与 AM2 第 03 项，沿共用三态 [C07][C13][C18][C22][C38][C41]|
|槽外历史与锚速|check_projection_h_r2.py cee58cf4f5d992af3027a4aad57681b534bcab3626d505f368f3c60cf0aedf65|TIME 早退与锚帧出现分列，保留 21 格、自车锚速与缺速及零速，手例有效位逐项比对|E15、16、19、21 缺坐标、有效位、有效点或整轨须报缺；E17 改入未来时格拒 clock|本岗 28D 第三节及距离续件第一节、28E 第一节 [C09][C11][C13][C38][C41]|

## 2　前提与记录

共用类型和资格接点为距离续件 history_d1.py。软件预先核名与绑定。本计划纳入本轮交班的 Codex 可见调用扫描与逐件底单。所有新增件在本岗 range_a04_28h 内。原评测签收、实用菜单、完整历史及实际办理均在本次以外 [C01][C13][C22][C31][C33][C39][C40][C41]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_RANGE_AND_SOURCES_28H.md | b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_RANGE_AND_SOURCES_28H.txt | 35b58e2f6c3aa321d1e44287dbb2dd91395e818e6ca4094aed22146761d7510f
C03 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_A04_COUNTS_AND_VIEWS_28E.md | 3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218
C05 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.md | 4087ce68730744abcac658ad4c8c208ebdae3daf0422b7ae8c1c0a2246ba121e
C07 | sha | T5\cl1329_keyan11\range_a04_28d\HANDOFF_A04_28D.md | 66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec
C09 | sha | T5\cl1329_keyan11\range_a04_28d_distance\HANDOFF_A04_DISTANCE_28D_01.md | ead42cd66ba4c23cde7087bd0d09f1d692243469d8865295a874e2fc93d8d09c
C11 | sha | T5\cl1329_keyan11\range_a04_28e\HANDOFF_COUNTS_28E.md | 2286d1bacf22732e6a92c281eec49d5ece95ed9dd7d8fc99d84cae627be005ae
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28d\HANDOFF_MTR_WOMD_A04_28D.md | de771827df93a931aa488b3df32207243ab3fb3077e65d0643cec0eb402221d9
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28d\CLAIMS_HANDOFF_MTR_WOMD_A04_28D.txt | 142a84441f1671f3556959eea8dc42d8f690ad798b1f5e63c283d88ccf6c0c3e
C15 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_resume_28h.json | 29bbd2c5bc4f756ef07d583bb4ff298573c86344da72a3f985937d6f39560acb
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\aux_am2_pc28\W21_AM2_28.tsv | 6bb2db7516a43b1a1e91f4c17e7c6840093fcdb9d57279a0959c0807503a21d7
C20 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C21 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C22 | sha | T5\cl1329_keyan11\range_a04_28d_distance\history_d1.py | 7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281
C31 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\step0h.txt | 31bdd0a75a58cb58959fe3bd2cc7052c06f4795314f5d877d6537bc88cc24dc0
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\records\sources_h.txt | 02255a32f688bfa01165cb99084c9fad81e5f06b3adc85d029763d7368815dcd
C38 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\casebook_h.tsv | 36386ef1f0b597a88ed8c801638bc14e5142b168f51c66436f2f435b387dc78b
C39 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\mtr_projection_h.py | 8d1113f0663d6bc5777d701fcc2b4ec96155c4742012dfbfc77f26204f5417b8
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\example_h.py | 42e91bd4e4664351867eefd66ac5531048e1efbba3d7b67a8a21249da4cd0d07
C41 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\check_projection_h_r2.py | cee58cf4f5d992af3027a4aad57681b534bcab3626d505f368f3c60cf0aedf65
```
