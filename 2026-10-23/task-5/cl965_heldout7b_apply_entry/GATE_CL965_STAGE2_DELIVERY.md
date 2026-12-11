# 把关记录：CL965 第二阶段交付（四项绑定、受保护核对、分析代码、删除回执）

Tier 1 - 判错的代价是 7b 凭据第 9、10 项建在没走通的实现上；恢复途径是按交付所列原始输出重核，各部分都可重跑。
Action: none
写于 2026-12-06 00:05，会话「留出线7b」。被审交付 [C01]，回执 [C02]；派发 [C03]，补充 01 [C04]。[N01]

## 核对表

| 项 | 依据 | 结果 [N01] |
|---|---|---|
| 交付摘要与回执 | 本机重算 [C01]；回执 [C02] | 相同；PASS [N01] |
| A1 正对照 | SSH #5956 第 15 行 [C05] | 期望 55、观察 55，逐个同序，遗漏、多余、两侧重复都是 0 [N01] |
| 从 H5 枚举被拒 | #5956 第 13 行 [C06] | REFUSED；比较器四种单项变体各命中对应计数 [N01] |
| 枚举器只读数据库 | #5956 第 12、14 行 [C07][C08] | 3 段录制、4 个分片、55 个键 [N01] |
| 掩码核对 | #5957 第 16 行 [C09] | 55 键、1650 位，位差 0；部分有效排除 0；合格 55 [N01] |
| 决策侧投影 | #5957 第 17、18 行 [C10][C11] | 只有 key、qualified 两列；打开 H5 被拒 [N01] |
| 两份登记源文件 | 资格核对脚本第 71、72 行 [C12][C13] | 载入前核摘要，不符即报错；该脚本在 #5957 跑通，说明两份文件的摘要都相符 [N01] |
| B 合成端到端 | B_run 第 1 行 [C14] | 12 项对比、θ 4 项；签名束与完整性两项性质通过；与 CL949 bands.py 比对 2 项相同 [N01] |
| C 删除回执 | C_run_wsl 第 50、54 行 [C15][C16] | 16/16；用别的清单的回执，退出码 3，整批不删 [N01] |
| 删除时点 | 报告第 10 行 [C17]；回执脚本 [C18] | 同批的独立枚举与场景转换都成功退出之后，由 readers_done.py 写出含清单摘要的回执 [N01] |

## 结论

- 第二阶段接受。[N02]
- 凭据第 9 项：四项绑定的版本与摘要都在 SOURCE_BINDINGS 文件里 [C19]，可以写进第 9 项第 4 版。[N02]
- 凭据第 10 项：日级带调用层与分析代码的摘要，以及合成端到端测试的凭据，都在本交付里 [C19][C14]。[N02]
- 读集分类器漏判 O_PATH 描述符，执行方从原始轨迹补判后通过，没有重开 H5；属工程，接受。[N02]
- 没核：
  - 合成的 16 张表，内容只按 B_run 的汇总行核了；
  - 枚举器的网格规则（15 秒步长、25 毫秒最近映射）只按报告文字核了，我没有读 Task B v3 的源码。这条规则由正对照 55/55 同序间接支撑。[N02]

```claims
C01 | sha | T5\cl965_heldout7b_apply_entry\exec2\REPORT_CL965_STAGE2.md | d2b097ac294cea266d65a52dee5381fd7690fba566c1c77786511f236e07fc29
C02 | output | T5\cl965_heldout7b_apply_entry\exec2\CLAIMS_REPORT_CL965_STAGE2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | sha | T5\cl965_heldout7b_apply_entry\DISPATCH_CL965_HELDOUT_APPLY_ENTRY_STAGE2.md | a28897d620932a81e977498049227e0a4349db6e8029443fbe0b6ce161235161
C04 | sha | T5\cl965_heldout7b_apply_entry\SUPPLEMENT_01_CL965_STAGE2_SOURCE_SCOPE.md | bdcf345216ac59af042b81cf5e368301380e7935c3cd771cb04d640bf180f143
C05 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5956_10.4.42.243\stdout.txt | regex missing.: 0, .observed_duplicates.: 0, .observed_rows.: 55, .ordered_equal.: true | exactly 1
C06 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5956_10.4.42.243\stdout.txt | regex P1_H5.: .REFUSED | exactly 1
C07 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5956_10.4.42.243\stdout.txt | regex db_members_in_approved_recordings.: 4 | exactly 1
C08 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5956_10.4.42.243\stdout.txt | regex keys.: 55, .recordings.: 3, .shards.: 4 | exactly 1
C09 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5957_10.4.42.241\stdout.txt | regex mask_bits_checked.: 1650 | exactly 1
C10 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5957_10.4.42.241\stdout.txt | regex projection_fields.: \[.key., .qualified.\] | exactly 1
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\5957_10.4.42.241\stdout.txt | 18 | contains "protected-open-denied"
C12 | line | T5\cl965_heldout7b_apply_entry\exec2\protected_eligibility.py | 71 | contains "0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945"
C13 | line | T5\cl965_heldout7b_apply_entry\exec2\protected_eligibility.py | 72 | contains "c5a099e586dbe35f20f7b4c1915459c36451b5991524f6dafdec3cd0ad1d23f9"
C14 | output | T5\cl965_heldout7b_apply_entry\exec2\records\B_run.txt | regex contrasts.: 12 | exactly 1
C15 | line | T5\cl965_heldout7b_apply_entry\exec2\records\C_run_wsl.txt | 50 | contains "D16 exit 3 (expected 3)"
C16 | line | T5\cl965_heldout7b_apply_entry\exec2\records\C_run_wsl.txt | 54 | contains "cases 16; CASE PASS 16; CASE FAIL 0"
C17 | line | T5\cl965_heldout7b_apply_entry\exec2\REPORT_CL965_STAGE2.md | 10 | contains "删除点在同批 243 场景转换成功结束之后"
C18 | sha | T5\cl965_heldout7b_apply_entry\exec2\readers_done.py | 120f1f6f719a74d2decdf35007f1217eb53031ad3b9ab261863ab592271f1711
C19 | sha | T5\cl965_heldout7b_apply_entry\exec2\SOURCE_BINDINGS_CL965_STAGE2.txt | f87f5b0c2014f1d9daa9cc9d049f57414e13642ad4eec2561170f18171efd721
N01 | nocode | 核对表的判读
N02 | nocode | 把关结论
```
