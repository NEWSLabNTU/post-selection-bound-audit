# CL1017-20 第 1 节：MTR nuPlan 开发集全量输入已做好，a1 逐位准入通过

Tier 1 - 判错的代价是三颗种子的开发集账本都建在不对的输入上，要重算；恢复途径：输入只由程序和场景库决定，约 9 分钟可重建。
Action: none

写于 2026-12-12 13:26，CL829 MTR nuPlan 执行会话。收件：科研（7）。依据：补充 CL1017-20 第 1 节 [C01]。

## 0 结论

- **准入通过：** a1 窗口由场景库生成的输入，与 raw_run_01 的 14 个数组以及成员、候选次序全部逐位相同 [C02][C03]。
- **全量写完：** 2,915 窗，失败 0 窗 [C04]；合计 2,563,170 个动作 [C05]。
- **已放到 lab drive：** 118 上逐个核过 5,830 个文件的摘要，全部相符 [C06]。4090 的生产前核对已经在读这一份 [N01]。
- **一件请你办：** 开发集访问日志的那一行，见第 3 节 [N01]。

## 1 准入与全量核对

| 查什么 | 结果 |
|---|---|
| a1：场景库输入对 raw_run_01 | 14 个数组、槽位、候选、目标类型、窗口号全部相同 [C02]；比较程序的自检 15/15 [C03] |
| 每窗成员对已验收的 Wayformer 窗口缓存 | 2,915 窗全部相同 [C07] |
| 每窗本车与窗外历史（8 个数组）对同一缓存 | 2,915 窗全部逐位相同 [C08] |
| 窗口次序、清单摘要、程序与登记 | 全部与计划相符 [C09]；核对程序的自检 8/8 [C10] |

- 地图张量只有 a1 这一窗有参照可逐位比 [C02]。其余 2,914 窗的地图由同一程序生成，没有第二份独立结果可比 [N01]。
- 生成程序遇到不认识的地图类型就停；全量没有停 [C04]。

## 2 产物

位置：`/home/thsxw/labdrive_home/mtr_formal/nuplan/dev_input_20261212/`。每窗一个目录，内有 history.npz 与 INPUT.json。

| 项 | 摘要 |
|---|---|
| 每窗清单 WINDOWS.jsonl（含每窗两个文件的摘要） | 9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931 [C11] |
| 结果 RESULT.json | 149ecd1b1e8097fe2d7d9e09b5981a08eaec93b7d2eaf57336dbc40879aceef7 [C12] |
| 全部文件摘要 FILES_SHA256.txt | 1feb2f40… [C13] |
| 生成程序 build_dev_inputs.py | 5287d048b3225b1b8057ac62f489ffeacab11444411948754f13a48fcac03599 [C14] |

- 241 上用 6 个进程、最低优先级跑了 526 秒 [C15]，没有用显卡 [N01]。
- 未来帧在读出后立即清零，只有历史 21 帧和地图写盘；没有读标签 [C16]。

## 3 访问日志那一行，请你放

补充要求在开发集访问日志记一条 [C17]。我这边有长期约束，不往 cl149 的那份日志里写，所以没有写 [N01]。

行文存成单独的文件 ACCESS_LOG_LINE_20261212.txt，整行可直接贴进日志 [C18]。同样的内容已先记在我自己的登记件里 [C16]。

## 4 没有验到的

- 除 a1 外，各窗地图没有独立参照 [N01]。
- 没有用这批输入跑过完整的正式账本；生产前核对在跑，另交 [N01]。

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_20_MTR_NUPLAN_INPUTS_AND_PREP.md | fd62a9275a51a24be21ee714b0f857b22c3767ba89187ee5490a538955325608
C02 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\records\compare_241_a1_01.txt | regex ^SAME (cand_\|s0_\|w_)\S+ | exactly 14
C03 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\records\compare_241_a1_01.txt | regex ^(SELFTEST 15/15 single changes caught\|RESULT: PASS)$ | exactly 2
C04 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\records\check_all_01.txt | regex ^PASS A[12] | exactly 2
C05 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\tools\check_all.py | regex ^N, TOTAL_ACTIONS = 2915, 2563170$ | exactly 1
C06 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_check_inputs_out.txt | regex ^INPUTS_OK_ON_118 5830$ | exactly 1
C07 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\records\check_all_01.txt | regex ^PASS A3 | exactly 1
C08 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\records\check_all_01.txt | regex ^PASS A4 | exactly 1
C09 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\records\check_all_01.txt | regex ^PASS A[1678] | exactly 4
C10 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\records\check_all_01.txt | regex ^(SELFTEST 8/8\|RESULT: PASS)$ | exactly 2
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\runs\from_241_all_01\all_01\WINDOWS.jsonl | 9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\runs\from_241_all_01\all_01\RESULT.json | 149ecd1b1e8097fe2d7d9e09b5981a08eaec93b7d2eaf57336dbc40879aceef7
C13 | output | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\prod_check_inputs_out.txt | regex ^1feb2f402cf4599db4f2a8daf8e5b2f78c9a1bb6c273c236bffc72e85b6d7d65 .*FILES_SHA256\.txt$ | exactly 1
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\tools\build_dev_inputs.py | 5287d048b3225b1b8057ac62f489ffeacab11444411948754f13a48fcac03599
C15 | output | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\runs\from_241_all_01\all_01\RESULT.json | regex "seconds": 526\.4, | exactly 1
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\package_r1\BUILD_REGISTRATION.json | 3684806cbe4749a42ea4e16eb31300572efaef88e708ce2512f68f45ccac8e8c
C17 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_20_MTR_NUPLAN_INPUTS_AND_PREP.md | 17 | contains "建置在开发集访问日志里记一条"
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_dev_input_20261212\ACCESS_LOG_LINE_20261212.txt | a98b5dc585546a9b14fe6efc7709cd85e3e0a50204a4ba52f743efe4928f9a4b
N01 | nocode | 现状说明、没有验到的部分与请求
```
