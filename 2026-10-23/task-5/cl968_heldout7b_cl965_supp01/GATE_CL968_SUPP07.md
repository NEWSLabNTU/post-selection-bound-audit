# 把关记录：留出H5前提 补充 07 交付（241 写 55 锚点 H5，与 dev H5 逐键比较）

Tier 1 - 判错的代价是 7b 第 9 项写 H5 这一段的处置定错；恢复途径是按交付原始输出与 241 上留着的 `cl968_h5rehearsal/` 重核。
Action: none
写于 2026-12-05 21:17，会话「留出线7b」。被审交付 [C01]，回执 [C02]。[N01]

## 核对表

| 项 | 依据 | 结果 [N01] |
|---|---|---|
| 交付摘要与回执 | 本机重算 [C01]；回执 [C02] | 相同；PASS [N01] |
| 记录双向对得上 | r21 第 100、101 行 [C03][C04] | 684 / 684 [N01] |
| 归不进两类的差异 | r21 第 117 行 [C05]；第 133 行停下 [C06] | 10 条记录；按补充 07 第 3 节第 5 条停下，做法正确 [N01] |
| provenance 差异只在槽位对象 | r21 第 123 行 [C07] | slot_object_ids 10 条 [N01] |
| 差异槽位都在最后历史帧无效 | 诊断摘要第 18 行 [C08] | 10/10；其余槽位对象相同；共有对象逐行相等 [N01] |
| 写入器对这类对象设同一距离 | 写入器第 629、630 行 [C09][C10] | 1e10 后 argsort 取前 15，确为并列取舍 [N01] |
| 两个场景的情形 | 诊断摘要第 12、17 行 [C11][C12] | 6652… 只是顺序互换；efe8… 槽位里各有 1 个对象不同；两条的中心都是 ego [N01] |

## 结论

- 交付可信，停下是对的。差异只出现在一种地方：最后一个历史帧无效、写入器给了同一个哨兵距离的对象。这类对象谁排在前面、谁能进最后两个槽位，靠并列取舍决定。最后一帧有效的对象全部相同。[N02]
- 对科学结论的影响：留出 H5 只建一次，而且留出没有逐条可对照的 dev 记录，所以这类取舍不影响留出结果是否有效。dev 当初同样是按某个键顺序取舍的，两边用的是同一个写入过程。它影响的只是“dev 子集重建能否与旧 dev H5 逐字段相同”这一项比对。[N02]
- 处置我拟为第三类允许差异，交负责人定。判据是：不同只出现在最后历史帧无效的槽位；最后一帧有效的槽位对象全部相同；两边共有的对象逐行相等；其余字段没有差异。[N02]
- 执行方的申报：在本机会话里打印过一行未过滤的 dev 清单，内容是 dev、不是留出，没有写进任何文件，记下即可。[N02]

```claims
C01 | sha | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\REPORT_CL968_H5PRE_SUPP07.md | 9fde82156b833081dc5ae06a1b41253e46e3a933ac1ef5d669181140a8dc03e6
C02 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\CLAIMS_REPORT_CL968_H5PRE_SUPP07_2.txt | 145 | contains "RESULT: PASS"
C03 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 100 | contains "dev_scope_records: 684"
C04 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 101 | contains "new_records: 684"
C05 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 117 | contains "unclassified_records: 10"
C06 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 133 | contains "STOP: differences outside the two allowed classes"
C07 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r21_241_console.txt | 123 | contains "{'slot_object_ids': 10}"
C08 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\summarize_s07_01.txt | 18 | contains "differing_slots_all_invalid_at_last_frame_both 10"
C09 | line | T5\cl133_dev_to_241_and_783\tools\base_dataset_provenance_cl133.py | 629 | contains "object_dist_to_center[obj_trajs_mask[..., -1] == 0] = 1e10"
C10 | line | T5\cl133_dev_to_241_and_783\tools\base_dataset_provenance_cl133.py | 630 | contains "topk_idxs = np.argsort(object_dist_to_center, axis=-1)[:, :max_num_agents]"
C11 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\summarize_s07_01.txt | 12 | contains "valid id sets equal True"
C12 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\summarize_s07_01.txt | 17 | contains "valid id sets equal False"
N01 | nocode | 核对表的判读
N02 | nocode | 把关结论与拟定处置
```
