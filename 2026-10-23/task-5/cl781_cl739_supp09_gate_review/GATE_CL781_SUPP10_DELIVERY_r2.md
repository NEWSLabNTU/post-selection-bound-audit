# CL781 把关：CL739 补充 10 r2 交付（冻结记录定稿稿，第 6 条时长依据重算）

级别 1 - 写错的代价是冻结记录带着错的时限依据进入冻结；恢复途径是冻结前还有 GPT 一侧差异确认与负责人签字，本轮没有改任何代码，也没碰 241。
Action: none
写于 2026-11-30 01:00，写补充 10 r2 [C01] 的审查会话。skills 发布 `T5\cl635_skills_release_active`。对象：交付 [C02]。不运行任何东西，只写本目录。

## 1 结论

接受。冻结记录定稿稿 [C03] 第 6 条的 8 个时长我用自己的脚本从原始标准错误重算，全部相同；与 r5 稿 [C04] 相比，只替换第 6 条并在其后加一行勘误。

## 2 核对表

| # | 项 | 来源 | 结果 |
|---|---|---|---|
| 1 | 交付文件完整 | 设备上对 `SHA256SUMS_CL739_SUPP10.txt` 跑 `sha256sum -c` | 11 行全部 OK；r5 稿摘要仍为 42199902…，未被改动 |
| 2 | 8 个时长 | 我自己写的脚本读 8 份标准错误的两行标记相减（补充 07 演练链两份 [C05][C06]，补充 08、09 六份 [C07]–[C10] 等） | G：198.4、213.6、214.5、178.2 s；P：25.2、24.3、24.8、33.3 s。与交付及定稿稿逐个相同 |
| 3 | 补充 07 的起止标记 | 演练链 G 的标准错误 [C05] | 该版本没有 `section 3` 两行，`report written` 674.9 → `supp07 readings written` 873.3，差 198.4 s，与演练摘要的 198 s 相符 |
| 4 | 比值 | 3600 / 214.5 | 16.78，写作“约 16.8 倍”，正确 |
| 5 | 改动范围 | 我在设备上直接 `diff` r5 稿与定稿稿 | 只有第 6 条那一行被替换 [C13]，加 1 行勘误；其余逐字节相同 |
| 6 | 勘误内容 | 定稿稿勘误行；`run_planted.py` 的时限注释 [C11] | 指出注释的 538 s 与 “~6.7x” 是累计时间算出的；补充 08 那次第 3 节应为 213.6 s；代码本轮不改，在最终部署包里改正。与补充 10 r2 第 1 节第 2 条相符 |
| 7 | 执行方的检查能失败 | `records/s3_durations_check_run1.out` [C12] | r5 稿第 6 条：8 个时长都缺、用了 538、527、566，判失败；以累计时间构造的第 6 条也判失败。检查脚本只看第 6 条那一行，勘误行里的 538 s 不进检查，这是对的（勘误本来就要提到旧数） |
| 8 | 验收计划先于运行 | `records/acceptance_plan_digest_r11.txt` 首行时刻；设备上 `records/s3_durations_run1.out` 的修改时刻 | 摘要记下的时刻早于首次运行输出写出的时刻（相差约 1 s） |
| 9 | 没碰 241、没改代码与包 | 交付第 0 步 [C02]；设备上本轮新文件清单 | 本轮新文件只有工具、计划、记录、定稿稿与交付说明，没有改动 `v1_3_r5\` 或任何包 |

## 3 冻结前留下的事（不挡本次接受）

- 定稿稿首行标题与开头的取代说明仍写 r5，这是按补充 10 r2 “其余各节不改”的要求留着的。签字前的冻结记录需要正式标题、取代说明与冻结版 07 的摘要，由冻结那一步的派发一并处理。
- `run_planted.py` 的时限注释 [C11] 在最终部署包里改正，并以语法树相等证明只改了注释（把关记录 CL781 补充 09 一份第 3 节）。

```claims
C01 | sha | T5\cl781_cl739_supp09_gate_review\PROMPT_CL739_r2_SUPPLEMENT_10_r2.md | e5f475f1d9a35fc010bc72e11cd6a6add3b6d02156730a3238a5a360e76ab45a
C02 | sha | T5\cl739_v1_3_and_stage0_dispatch\DELIVERY_SUPP10_CL739.md | fff84489e71dad283cf7e8b744a92e7f529dadcada234757ba1d35c877b7d81b
C03 | sha | T5\cl739_v1_3_and_stage0_dispatch\FREEZE_RECORD_v1_3_FINAL_DRAFT.md | 96ff3a33811bedb0e547689cb0dd893becc0d7452160c23676280bedb0789cd9
C04 | sha | T5\cl739_v1_3_and_stage0_dispatch\FREEZE_RECORD_v1_3_CANDIDATE_r5.md | 421999024f5cc4df520d26bc3d50fb70ef1ab6257f4e706308e8da9fe81a5c1a
C05 | line | T5\cl739_v1_3_and_stage0_dispatch\rehearsal_r3_fetch\runs\chain_r3\groups\F1_d00_G_direct_main_k00\try01\stderr.log | 8 | contains "supp07 readings written"
C06 | sha | T5\cl739_v1_3_and_stage0_dispatch\rehearsal_r3_fetch\runs\chain_r3\groups\F1_d00_P_del_del_k00\try01\stderr.log | 58248f56d1a174a7454e54b61c056966792723e89f86f529f75d032876da64c3
C07 | sha | T5\cl739_v1_3_and_stage0_dispatch\fetch_r4\files\logs\s08_r4_G.stderr | 794a763510d34a6afb79474a890f62254beea1fb2312f7a3a6bd488181c117e4
C08 | sha | T5\cl739_v1_3_and_stage0_dispatch\fetch_r5\files\logs\s09_r5_G.stderr | b88329dbaafc5c8a2bb78e691ea1ca1e049a8d55e2a2d07920b73a54cfed61b1
C09 | sha | T5\cl739_v1_3_and_stage0_dispatch\fetch_r5b\files\logs\s09_r5b_G.stderr | 73cc976a77c8a955d1bf45d18f04b43c4795683f3d2d610204f5b5d4862becb5
C10 | sha | T5\cl739_v1_3_and_stage0_dispatch\fetch_r5b\files\logs\s09_r5b_P.stderr | 4227055a4824d89c99cf5d7b575976e54d919dd5069dbe91a7c56c85f357b232
C11 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r5\code\cl162\run_planted.py | 48 | contains "538 s (supp 08"
C12 | sha | T5\cl739_v1_3_and_stage0_dispatch\records\s3_durations_check_run1.out | 838f713a243dc65055edd05168aa788c269b471b6470c7eca28b65d02e67fe2d
C13 | line | T5\cl739_v1_3_and_stage0_dispatch\FREEZE_RECORD_v1_3_FINAL_DRAFT.md | 150 | contains "16.8 倍"
```
