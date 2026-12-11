# FREEZE_CANDIDATE_CL436_dev32：WOMD 一次读取的读取器，冻结候选（未冻结）

2026-11-22（UTC+08:00），按补充 10、10A、10B、10C。**本文件取代 `FREEZE_CANDIDATE_CL436.md`（`355ec5ac3aaf11b0413d5d1c87e686743123954cb4bc73b2d84d6967fa4e99e1`）及其候选 `dev29.tar`（`c38b1237…`）。** 原文件不改。`dev30.tar`（`38d84eb4…`）与 `dev31.tar`（`a641b53b…`）是中间包，未部署、未运行，作废但原样保留。

本文件只记录候选，不是冻结。冻结只做一次最终审阅，然后由用户批准。

## 1 候选

| 项 | 值 |
|---|---|
| 部署包 | `s10/stage/dev32.tar`，SHA-256 `9285466893a08a1bd3680a9258e957719e0c49a61aed482eb5717f729601ea3b`，97 个成员 |
| 成员清单 | `CODE_SHA256SUMS_CL436_dev32.txt`，`097e00a79f87615be8fc80e7d5cc2a0d530d3212f009c2e0b73caefae775219c` |
| 相对 dev29 | 改 10、增 10、删 0、未改 77；`womdr/`、`standin/` 以外的 46 个成员逐字节未改（`s10/records/S24_change_list.txt`）。diff：`s10/stage/dev32_vs_dev29.diff` |
| 规格 | `SPEC_WOMD_READER_v0_3.md`，`6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12`，不改 |
| 规格修订（草案） | `SPEC_WOMD_READER_v0_3_AMENDMENT_01_r2_projection_sign.md`，`322b14268f0fb9000ed6c40614139d93f0b038d11310d21ef038bd59b1b0983c`；取代草案 `79406ee0…` |
| 登记与冻结记录（随包） | v0.10 `3c21d155…`；冻结记录 `3fb122e4…`；实现规格 `fa00ddd2…`；均在 `governing/projection_sign/` |
| 入口 | `python -B -m womdr.entry --config CFG --mode {standin,real} --root ROOT [--release P --release-sha S] seed SEED \| joint`，与 dev29 相同 |
| 返回码 | 与 dev29 相同。S1 分析失败不改返回码：以 S1 自己的失败状态写出 |
| 环境 | 与 dev29 相同：241，Python 3.10.22，numpy 2.2.6；`CUDA_VISIBLE_DEVICES=`；三个线程数变量为 1；`nice -n 19 ionice -c2 -n7`；`TMPDIR` 与运行根在 `task_root` 内；`-B` |
| `PYTHONPATH` | `<包根>:<包根>/cl298:<包根>/frozen:/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code`。`<包根>/frozen` 必须在内：S1 的核心从这里导入 |

## 2 正式配置相对 dev29 候选的改动

- `stages = [arms, item12, noise, projection_sign]`。四项都是必需阶段，缺一项或多一项都拒绝放行（`womdr/release.py:259`）。
- `budget.ram_bytes` 须容纳 S1 的附加内存：replace 组三口径的动作数组约 170 MB（摸查的估算），另加汇总时的临时数组。正式规模未实测。
- 其余各键沿用 `FREEZE_CANDIDATE_CL436.md`"正式配置须新增的键"一节。

## 3 放行新增的绑定（补充 10 约束 8）

- `governing_specifications` 凭据的证据须包含下面两份文件（`release.py:221-222`）：
  - 冻结记录 `3fb122e4…`；
  - 规格修订第 2 版 `322b1426…`。
- 同一凭据的 identities 须有 `projection_sign`，与下面这个对象完全相等（`release.py:219-220`）。它由脚本从包内 `womdr/projection_bindings.py` 读出：

```json
{
 "adapter_sha256": {
  "womdr/projection_sign.py": "45998e39b3cfd6b9568dbb1b5c380a5c857a2f4437a027681a8b3ef45259f4ef",
  "womdr/projection_sign_joint.py": "7bd7144bb2fb334a403a7b1c494c0510e8257a819535f86f2d76dbeb192dda2c"
 },
 "addendum_sha256": "3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b",
 "coordinate_system": "target agent heading-aligned at prediction time; first two coordinates in metres",
 "core_sha256": {
  "cl298/cl240_core.py": "00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40",
  "frozen/cl474_core.py": "5998c8fea6c6321c06d7ebbfe775d28458dcb8f6d9c884dc8778f84e4e73a945",
  "frozen/cl485_core.py": "67a947f1ea1b63dbfa9531065381027d3f587f0ff3749eae3334b277743cc685"
 },
 "freeze_record_sha256": "3fb122e495c6e212b006673f8f90e2275ccc200184d2c27892f4bac2fb454bbf",
 "implementation_spec_sha256": "fa00ddd23e986c6e461349913ec178fdb1cf6310e7ef30309997e6386647aa3c",
 "reader_spec_amendment_sha256": "322b14268f0fb9000ed6c40614139d93f0b038d11310d21ef038bd59b1b0983c",
 "stage": "projection_sign"
}
```

- `coordinate_system` 一项是登记 v0.10 第 1 节第 2 条要求的坐标系确认。签发放行的人是在确认它，不是照抄。它只在放行身份里，不进产物。
- 匹配最终代码清单时，另核四份文档、三个核心文件、两个适配文件（`release.py:324-325`）。

## 4 冻结前的证据（同一部署包，241 `dev_32`，只用替身数据）

| 项 | 比较 / 失败 | 原始输出（`s10/records/r32/t32/out/`） |
|---|---|---|
| 冻结核心测试（8 项） | 5 / 0 | `02_core.txt` |
| 比较脚本在已存结果上预跑 | 89 / 0 | `03_pretest.txt` |
| 测试 1，独立参照 | 83 / 0；120,901 个标量，差异 0 | `11_t1.txt` |
| 测试 2，边界 | 385 / 0 | `04_boundary.txt` |
| 测试 2，全入口故障注入 | 100 / 0 | `13_inject.txt` |
| 测试 3，全入口 | 51 / 0 | `10_t3.txt` |
| 测试 4a，dev29 跑两次 | 7 / 0；例外清单外差异 0 | `06_t4a.txt` |
| 测试 4b，加挂钩前后 | 7 / 0；例外清单外差异 0 | `08_t4b.txt` |
| 替身全流程 | 1119 项检查，失败 0；另 14 项外部核对，失败 0 | `14_harness_run.txt`、`15_harness.txt`；证据 `s10/records/r32/harness_32/STANDIN_EVIDENCE.json`，`71e3adefa4c17d6aae856e1c380253e330fe0a9df57032ed05ebfde012de93c4` |

**在这个包上没有做的（补充 10 约束 9 只许用替身数据）：**

- 真实提供者在训练侧的演练（dev29 上 24 项）。其中 `standin/rehearse_real.py` 有改动，改后未运行。
- 真实回执、人群文件与拟议第二波的核对（dev29 上 48 项）。
- 正式配置下到访问之前的全链（`real_preaccess`）。20261006 的重跑仍待最终候选确定后进行。

## 5 审阅时请特别看的地方

1. `womdr/projection_sign.py:161-251`：只取账本、内存中的真值与 item12 的抽取；异常如何被隔离。
2. `womdr/item12.py:78, 93, 98`：为记录抽取而加在 item12 内部的三行。它们不在失败隔离之内。
3. **S1 在访问之前发现的错误也不会停机。** 例如正式部署时核心模块导入失败，`prepare` 只记下失败，读取照常进行，S1 就此失败且不能重读。现有 `standin/real_preaccess.py:104` 只演练噪声挂钩的 `prepare`，发现不了这种错误。建议两项放行前条件：用最终包与正式环境跑替身全入口且 S1 均为 `complete`；访问前另跑一个审过的脚本，确认 S1 的 `prepare` 在正式配置与环境下没有失败。
4. `womdr/release.py:219-222, 259, 324-325`：新的放行绑定。
5. 规格修订第 2 版第 2.1 节（穷尽字段清单）与第 3 节（压制）。待裁的几点见 `REPORT_CL436_SUPPLEMENT_10.md` 第 6 节。

审阅后若改任何生产代码或修订原文（修订摘要已绑定），须重建部署包，并在同一个包上重跑全部替身测试，再记一次候选。
