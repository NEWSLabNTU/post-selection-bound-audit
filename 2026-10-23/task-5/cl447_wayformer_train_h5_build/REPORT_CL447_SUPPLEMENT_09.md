# REPORT_CL447_SUPPLEMENT_09：驱动版本留痕、外部终止的处理、续跑回执的产物指向

- 补充：`T5\cl480_cl447_supplement_09\PROMPT_CL447_SUPPLEMENT_09.md`，SHA `dc00af9c…6e11`（开工时核对一致）。
- 写于 2026-11-22 11:20 前后（UTC+08:00）。第 4 项要等前两批串行结果，写好后追加在本文末尾。
- 未使用 workflow skill、子代理或多代理编排。

## 1. 每批的代码版本

### 1.1 取回本机的版本

243 上 `code/` 与 `inputs/` 下的全部代码和配置，连同全部 `BATCH_RECEIPT.json`、`progress.jsonl`、`space_ledger.jsonl`，已原样取回到 `code\versions\`（ssh_log #1424）。清单与 SHA 见 `code\versions\SHA256SUMS.txt`（50 个文件）。其中只有代码、配置、回执与日志，没有数据。

版本命名与 SHA：

| 名称 | 文件（243 `code/`） | SHA-256 | 用途 |
|---|---|---|---|
| 驱动 v1 | `wf_driver.v1_deadlock.py` | `d6953588…` | 门第一次（自锁，无回执，弃用） |
| 驱动 v2 | `wf_driver.py` | `f7db21c3…` | 门 attempt 2；0001–0006 attempt 1 |
| 驱动 v3 | `wf_driver_v3.py` | `31145655…` | 0007–0009；0006 续跑工具借用其模块 |
| 驱动 v3c | `wf_driver_v3c.py` | `42e09dd7…` | 0010、0011 attempt 1（配置 v5c）；0012（配置 v5d） |
| 驱动 v3e | `wf_driver_v3e.py` | `d90833a7…` | 0011 attempt 2、3 |
| 驱动 v3f | `wf_driver_v3f.py`（待部署） | `be204dbb…` | 本补充第 2 项，0011 通过后启用 |
| 续跑工具 | `wf_resume_xcheck.py` | `54a5132b…` | 0006 attempt 2（只重做跨模型核对） |
| 跨模型核对 v1 | `wf_xcheck.py` | `583cee96…` | 0001–0006 attempt 1（字母序逐条读） |
| 跨模型核对 v2 | `wf_xcheck_v2.py` | `626f7780…` | 0006 attempt 2、0007–0010（写入顺序逐条读） |
| 跨模型核对 v3 | `wf_xcheck_v3.py` | `c87a8a5c…` | 0011 起（每个文件按磁盘地址顺序一遍读，比对摘要） |
| writer | `run_full_wayformer_h5.py` | `10f28c94…` | 全程未变 |
| 校验器 | `verify_full_h5_wf.py` | `4ee24535…` | 全程未变 |
| 原生路径 | `wf_native.py` | `cb660212…` | 全程未变 |

需要说明：之前口头说的"v5d"不是驱动，而是配置（`wf_config_v5d.json`），它用的驱动是 v3c 的同一个文件。配置共 9 份（v1–v5f，v5a 未存在），列在 `SHA256SUMS.txt` 中。writer、校验器与原生路径三份决定数据内容的代码，从门到现在一直是同一版。各驱动之间只改了调度、锁、空间账与重试，核对 v1/v2/v3 只改了读取顺序与比对方式，判据相同。

### 1.2 每批由谁写出、由谁核对（截至 11:15）

由回执中的 `config_sha256` 对应到配置，再由配置中的 `wf_code` 得到驱动与核对的路径和 SHA（`code\version_table.py`，输出 `code\versions\VERSION_TABLE.md`）：

| 批 | attempt | 状态 | 驱动 | 配置 | 跨模型核对 | 失败原因 | 回执 SHA-256（前 16 位） |
|---|---|---|---|---|---|---|---|
| 门 0001 | 2 | PASS | v2 `f7db21c3` | v2 `5ddc5214` | 不适用 | | `83e560b9234b3f13` |
| 0001 | 1 | FAILED | v2 | v3 `949b283d` | 未执行 | VERIFY 中止（配置路径错误） | `5c0c75b3476ac05f` |
| 0001 | 2 | PASS | v2 | v4 `b3b631b7` | v1 `583cee96` | | `0785c635eb0d1427` |
| 0002 | 1 | PASS | v2 | v4 | v1 | | `3d2ca88036713b83` |
| 0003 | 1 | PASS | v2 | v4 | v1 | | `a5de99d187fd1ae8` |
| 0004 | 1 | PASS | v2 | v4 | v1 | | `ef9ad3c3ddb01ac6` |
| 0005 | 1 | PASS | v2 | v4 | v1 | | `9db06b44f5935bb6` |
| 0006 | 1 | FAILED | v2 | v4 | v1（6 h 墙钟超时，无结果） | 跨模型核对未完成 | `eba929dfdcb9c7c5` |
| 0006 | 2 | PASS | 续跑工具 `54a5132b`（v3 模块） | v5b `04b7a77e` | v2 `626f7780` | | `f73291c69d872081` |
| 0007 | 1 | PASS | v3 `31145655` | v5b | v2 | | `cf82a6284ca35f7d` |
| 0008 | 1 | PASS | v3 | v5b | v2 | | `d291df0164d1234e` |
| 0009 | 1 | PASS | v3 | v5b | v2 | | `98babe99a143a3df` |
| 0010 | 1 | PASS | v3c `42e09dd7` | v5c `6192a02c` | v2 | | `e02a3aed00a8a782` |
| 0011 | 1 | FAILED | v3c | v5c | 未执行 | WRITE 外壳被外部 SIGKILL | `969e2a062c1d101d` |
| 0011 | 2 | FAILED | v3e `d90833a7` | v5e `fe16a2bc` | 未执行 | WRITE 外壳被外部 SIGKILL | `8206cfcca1d9c2a5` |
| 0011 | 3 | 进行中 | v3e | v5e | （v3） | | |
| 0012 | 1 | 进行中 | v3c | v5d `d1ae7413` | （v3） | | |

最终报告会用同一脚本重出这张表，覆盖全部 20 批。

## 2. 243 上的外部终止（systemd-oomd）

**判断依据。** 0011 attempt 1（09:48:41）和 attempt 2（10:59:39）的 WRITE 外壳都以 −9 结束，不是我们的驱动发的（`killed_by_parent` 为空），supervisor 没来得及写回执，scope 整个消失。243 上 `systemd-oomd` 在运行，`oomctl` 显示它监视我们账号的 `user@1000090.service`，阈值为内存压力 50%、持续 20 s；swap 已满（`SwapFree` 8 kB）。oomd 自己的日志要 `adm` 组才能读，所以"是 oomd"是推断，证据是：只有它会在不留痕迹的情况下整个结束一个用户 scope，且我们的 scope 处在它的监视范围内。两次都发生在 writer 已写完 `0.h5`、正在跑检查器的阶段（两批的 `0.h5` 都已完整写出）。

**现行处理（已部署 / 待部署）：**

| 项 | 做法 |
|---|---|
| 同一批第 1 次被外部终止 | 新 attempt 重试（v3e 已在做，0011 attempt 2、3 即如此） |
| 同一批第 2 次 | 本驱动的路数文件改为 1，等到我们没有任何其他 CL447 外壳在跑，再重试（v3f） |
| 同一批第 3 次 | 停下报告（v3e、v3f 都如此） |
| 其他任何失败 | 照旧停下 |
| 每次被终止时 | v3f 在检测到时写 `kill_snapshot_<batch>_attempt<N>.json`：我们账号全部进程的 VmRSS（前 25 个与总和）、MemAvailable、swap 总量与剩余、每个 CL447 scope 的 `memory.current`、我们 user service 的 memory.pressure |
| 持续记录 | `memwatch.sh` v2（`5b6ab789…`，11:14 起，48 h 后自停）每 30 s 记一次：我们 uid 的前 15 个进程（RSS）、swap、user service 的 memory.pressure、每个 scope 的 memory.current/anon/file；写在 243 `runtime/memwatch/` |

**0011 的情况。** 0011 已被外部终止两次。v3e 在第 2 次后自动开了 attempt 3（10:59），当时 v5d 的 0012 仍在跑，所以 attempt 3 不是严格的单路。我已停下所有驱动领新批（`STOP_V3D`、`STOP_V3E` 都已设），0012 完成后 0011 attempt 3 就是唯一在跑的批。若 attempt 3 再被外部终止，v3e 的重试次数已用完，会停下，我按第三次停下报告。0011 的前两次终止发生在采样器部署之前，当时的各进程常驻内存没有记录，这一点我补不回来；11:13 读到的状态是：MemAvailable 40.3 GB，swap 剩 8 kB，两个 scope 的 memory.current 分别为 1.68 GB 与 2.07 GB，各 writer 的 VmRSS 0.3–1.0 GB。

**v3f 的启用条件。** 本机循环每 20 分钟检查一次：没有任何旧驱动在跑、且 0011 有 PASS 回执，才在 243 上启动 v3f（配置 v5f `125ba3d3…`，两路，EXPECT/跨模型核对仍串行）；若 0011 没有通过就不启动，停下报告。没有碰别人的进程，没有改任何系统设置。

## 3. 续跑回执与 CL471 中转的产物指向

按 CL471 `remote\s_receipts.sh` 的规则（取 `status == PASS` 的回执；产物目录名取 `steps` 中第一个含 `/h5/` 的 `path`，没有就取 `writer.h5.path` 的上一级目录）逐份解析了全部回执（`code\cl471_rule_check.py`，规则逐行照抄）：

| 项 | 结果 |
|---|---|
| 0006 attempt 2 解析出的目录 | `train-s02-batch-0006-wayformer-full`，即 attempt 1 的产物目录（规则走的是 `writer.h5.path` 分支，`writer` 原样沿用 attempt 1） |
| `h5_bytes` | 62,919,169,279，等于 attempt 1 `product_checks` 记录的 `0.h5` 大小 |
| `0.h5` SHA | 续跑前重算为 `681e4f08…`，与 attempt 1 writer 记录的一致；16 个文件大小与 attempt 1 记录的完全相同 |
| `manifest_sha256` | `e193cdad…`。attempt 1 失败在快照之前，没有清单值；CL471 中转 0006 时自己算出的清单是 `MANIFEST_MATCH e193cdad…`（`pipeline_local.log` 第 526 行，10:50 核对完），与回执一致 |
| 其他回执 | 每份回执按规则解析出的目录都等于它自己的 `output_root`；0001 attempt 2 指向 `…-a2`；所有 FAILED 回执（0001 a1、0006 a1、0011 a1/a2）不会被中转读取 |

结论：一致，不需要停下，CL471 的脚本没有改。

## 4. 前两批串行的实测用时与 0020 的预计

（待 0012 完成后追加。）
