# REPORT_CL175：v1.1 读表入口的两处修改（冻结前）

- 派发：`PROMPT_CL175_v1_1_two_fixes.md`（本机 SHA 4a98ef649f0622af410237c9792210cd9208ae6d66da453e42e47c56db93731c）。2026-11-14，UTC+08:00。
- 起点：CL173 的 v1.1 `labels.py` 20be73b6…c75b，开工时本机与 241 都核对一致；v1.0 部署 tar 55c17427…5751 一致。
- 远程调用都经 `phase_b/ssh_log.py`，只连 241：#159（部署、单元测试、启动重跑）、#160（等待与比较）、#164（取回）。其间的编号由并行会话使用。
- 只用 CPU（`CUDA_VISIBLE_DEVICES` 置空，`nice -n 19`）。
- 没有读任何真实切片或真实表，没有对真实数据运行任何流程。没有启动多代理工作流，复核在本会话里直接做。
- 只改、只测，**未冻结**。

## 1. 改动（只在 `cl162/labels.py`）

新 `labels.py`：**8aaa2dfda3d182893436c723b9e345fd3f47d3e5b37fcc00920267e2732cae22**（v1.0 为 3580845f…；CL173 版 v1.1 为 20be73b6…）。

1. **头文件只读一次。**
   - `open_label_table()` 以二进制把 `HEADER.json` 读成字节 `header_bytes`，解析 `json.loads(header_bytes.decode('utf-8'))`，再对同一份字节算 SHA，把摘要传给 `_check_real_unlock(header_sha256, real_unlock)`。
   - `_check_real_unlock` 不再按路径重新打开头文件，只用传入的摘要与解锁文件的 `label_header_sha256` 比对。
   - 合成表一支解析的是同一份内容，解析结果与 v1.0 相同。原来是 UTF-8 文本模式加 `json.load`，现在是字节解码为 UTF-8 后 `json.loads`；两者的差别只在换行的规范化，这不改变 JSON 的解析结果。
2. **真实表必须恰好三个系统。**
   - 在真实表一支里，有限值检查之后、切片绑定检查之前，要求 `ARRAYS` 里每个数组的第一维都等于 `len(SYSTEMS)` = 3，否则 `LabelRefused`（"real label table <名> has first dimension …, need 3 systems"）。
   - 合成表一支不加此检查。

没有其他改动：接受条件的其余部分、`run_pipeline.py`、`--delta` 的默认值都没动。

- **差异文件**：
  - `DIFF_v1_0_to_v1_1.patch`：v1.0 → 新 v1.1 的完整差异，112 行；
  - `DIFF_v1_1_CL173_to_CL175.patch`：CL173 版 → 本次，48 行，只有上述两处。
- **逐文件 SHA 对照**：`FILE_SHA_v1_0_vs_v1_1.txt`，26 个文件中 25 个相同，只有 `cl162/labels.py` 不同。241 上对 `code_s2` 逐文件 `cmp`，文件清单相同（26 个），只报出 `./cl162/labels.py`（`results/logs/v11_sha256.txt`）。

## 2. 验证

| 项 | 结果（241，CPU） |
|---|---|
| CL162 的 14 项单元测试，在新 v1.1 目录下运行 | 14 / 14 通过（`results/logs/test_cl162.log`） |
| CL173 的 18 项单元测试，`CL162_V11_CODE` 指向新 v1.1；`test_cl173.py` 未改（8dbd4d99…） | 18 / 18 通过（`test_cl173.log`），其中包括原有的"真实标记 + 合成内容"三条：不给开关拒收；给开关接受且数组与合成标记表相同；切片 SHA 不符拒收 |
| 新增测试 `tests/test_cl175.py`（3bc7f561…），7 项 | 7 / 7 通过（`test_cl175.log`），见下 |
| CL162 第 2 阶段合成运行重跑一个：**`planted_r`**（planted 标签，CPU 6 线程，预算 10,20,40，命令与 v1.0 第 2 阶段相同） | rc = 0，用时 12:57；75 个输出文件与 v1.0 当时的 `runs/planted_r/` `diff -rq` **0 处不同**；两边逐文件 SHA 清单相同（清单 SHA 都是 b16ef132…）；`MANIFEST.json` 都是 5f8f0852… |

其余五个运行没有重跑。

新增的 7 项测试：

| 测试 | 结果 |
|---|---|
| 解锁文件点名表 B 的头 SHA，磁盘上的头文件是另一份自洽的 A（数组与 B 相同，头多一个键） | 拒收："names a different label table" |
| 测试桩：在"解析之后、比对之前"把磁盘上的头文件从 A 换成 B（替换模块里的 `json`，第一次解析后写入 B 的字节） | 新文件：拒收，同上信息（摘要来自读到的 A 的字节）。测试桩确实执行了替换 |
| 同一测试桩，对 CL173 版 v1.1 | **接受**，返回的头是 A（带 A 的键）。这复现了外部审查指出的情形 |
| 带真实标记、四个数组第一维都是 4（前三个系统的切片绑定正确，解锁文件点名这张表） | 拒收："first dimension" |
| 任一单个数组第一维为 4，四个数组分别各试一次 | 4 次都拒收，信息点名该数组 |
| 同样的四系统表，对 CL173 版 v1.1 | 全部 4 维和单个数组 4 维的情形都**接受**。这复现了外部审查指出的情形 |
| 未改动的真实标记表加正确开关 | 接受，第一维为 3 |

本机也跑过同样三组测试（14、18、7），全部通过。

## 3. 文件

- 本机 `T5\cl175_v1_1_two_fixes\`：
  - `REPORT_CL175.md`；
  - `v1_1/code/`：新 v1.1 全树，其中 `cl162/labels.py` 8aaa2dfd…；
  - `DIFF_v1_0_to_v1_1.patch`、`DIFF_v1_1_CL173_to_CL175.patch`、`FILE_SHA_v1_0_vs_v1_1.txt`；
  - `tests/test_cl175.py`；
  - `remote/`：部署 tar（v1.1 74975313…、测试 173e98ad…）、启动、等待、取回脚本；
  - `results/`：241 的测试输出、重跑日志、比较清单，取回时按远端 SHA 逐个核对一致。
- 241 `/home/thsxw/cl131/policy_pipeline_v1_1_cl175/`：
  - `code/`（新 v1.1）、`tests_cl175/`、`runs/planted_r/`、`logs/`、`run.sh`（2ae4e7a3…）；
  - CL173 的 `policy_pipeline_v1_1/` 原样保留，没有改动。
- 全部本机文件的 SHA：`SHA256SUMS_CL175.txt`。
- 冻结时需要的绑定：新 `labels.py` 8aaa2dfd…，部署 tar 74975313f94ebdccc0180105383a19b1dd42adf2e836d6c3003dca616f8f3936。`CONVERTER_BINDING.md`（CL173）里的 v1.1 一栏仍是 20be73b6…，冻结记录应改用本次的 SHA。
