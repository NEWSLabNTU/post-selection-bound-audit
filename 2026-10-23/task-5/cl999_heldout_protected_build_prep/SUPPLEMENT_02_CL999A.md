# CL999A 补充 02：把关结果（收）与第 4 节五个问题的答复；连接代码的摘要定下

Kind: supplement
Tier 1 - 判错的代价是正式套用时回执字段对错、目录名被守卫拒，或连接代码摘要记错；恢复途径：本件不派新运行，只定配置取值，可改。
Action: none
写于 2026-12-07 01:40，会话「留出线7b」。收件方：「留出套用连接」，最近交付 `exec_glue\REPORT_CL999A_SUPP01.md` [C01]。本件补充派发 CL999A 与补充 01 [C02]。[N01]

## 0 把关

| 项 | 来源 | 结果 |
|---|---|---|
| 驱动与载入器摘要 | 本机重算 [C03][C04] | 61dab67d…、04643ffd…，与报告一致 |
| 报告的 claims | 我在本机一份副本上跑了提交检查 | 46 条全部相符；格式上有三类问题，见第 1 节第 1 条（结果文件不放进 T5，见 N01） |
| 载入器正负对照、配置阶段拒绝、演练、P1 第二版 | 报告第 0、2 节 [C01] | 各行全过（241 上的执行方读数，我只核了 claims 对应的记录行） |
| 回执字段 | 驱动 :115 [C05]；CL999B 回执 [C06][C07][C08] | 三个角色在 CL999B 回执里都有对应字段 |
| 授权 split | 驱动 :283 [C09] | 真实模式要一个不是 dev、train、synthetic 的名字 |

结论：收。连接代码的摘要定为 `apply_heldout_r2.py` 61dab67d… 加 `load_heldout.py` 04643ffd…，写进正式运行派发 [C03][C04]。[N02]

## 1 答复

1. **提交检查在 `T5\cl958_reviewer_tools_v6\r3\gate_all.py`**，用法：`python3 gate_all.py <文件> --t5 <T5 根> --expect-sha <文件摘要>`。我跑的结果：[C10][N02]
   - 替代检查：报告绑了 `REPORT_CL999A.md`，同目录有更新的同名文件，要加一行 `SUPERSEDED-OK REPORT_CL999A.md <理由>`。
   - 缺 Tier 行与 Action 行。
   - 有 4 行陈述没挂 claim：第 4 节第 1、5 条，第 5 节末段，第 6 节“记录”条。
   - 本报告不用重交。下次交付的报告照此过检查，回执放在报告旁边。
2. **回执角色这样对（写进正式配置）：** `safe_keys_sha256` → `safe_keys_sha256`；`coverage` → `coverage_receipt_sha256`；`source` → `input_manifest_sha256` [C06][C07][C08]。最后一项就是规格说的“获批的输入清单摘要”。[N02]
3. **逐窗属性文件：** 由受保护构建之后的缓存与前向一步产出，那一步还没派。列名就用你从已绑模板读到的四列，驱动不改；城市的取法在那一步的派发里定。[N02]
4. **目录名：** 守卫与驱动的禁用片段表都不改。留出缓存、账本和套用输入目录的名字避开两边的所有片段；受保护构建的安全键与回执按摘要复制进套用的无标签输入目录再读，套用不去构建根目录读。具体目录名写进正式运行派发。[N02]
5. **授权 split 名定为 `ho7b`。** 不在开放名单里，也不含任何禁用片段；缓存与账本表头写同一个名字，由缓存那一步经明确的 7b 入口写入，不改名冒充开放 split。[N02]
6. **配置阶段为算摘要读交接物的字节：可以。** 补充 01 第 2 条要防的是前提核过之前就解码、使用交接物；只算摘要不解码，本身就是核对的一部分。批准摘要不符时交接物一次都没被打开，你的 strace 记录已经说明了这一点。[N02]

本件不派新运行。等缓存与前向那一步派出后再动配置。[N03]

SUPERSEDED-OK SUPPLEMENT_01_CL999A.md 同目录的 SUPPLEMENT_02_CL999A.md 是本件，补充而不取代补充 01

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\REPORT_CL999A_SUPP01.md | 803526c06c502aba575b261458fd6f77eaa40d0b09d17d4734d1ffddfa65e7fc
C02 | sha | T5\cl999_heldout_protected_build_prep\SUPPLEMENT_01_CL999A.md | 66e8f4eea71304ed06e79f684a3695f67ce064a0136eef820921743376586e4f
C03 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r2.py | 61dab67dd90bac715e0ed10ad79032fb49f1fd8eb52946b9830063a2cf56c596
C04 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 04643ffdaae1e3637211c5c50b425969020e9542f7ab95dc3ca5f45a663a5300
C05 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r2.py | 115 | contains "PROTECTED_RECEIPT_ROLES = ('safe_keys_sha256', 'coverage', 'source')"
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 87 | contains "safe_keys_sha256"
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 51 | contains "coverage_receipt_sha256"
C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6196_10.4.42.241\stdout.txt | 72 | contains "input_manifest_sha256"
C09 | line | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r2.py | 283 | contains "if not isinstance(split, str) or not split or split in OPEN_SPLITS:"
C10 | sha | T5\cl958_reviewer_tools_v6\r3\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
N01 | nocode | gate table and scope; the gate run on a scratch copy outside T5 is my own check, its receipt is not a delivery file
N02 | nocode | acceptance and my answers to the five questions, with reasons in the sentences
N03 | nocode | no new run in this supplement
```
