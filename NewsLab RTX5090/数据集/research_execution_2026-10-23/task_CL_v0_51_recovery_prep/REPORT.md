# CL v0.51：生产恢复前准备 — 报告

本轮只做提示授权的 A–E 五步：服务器只读检查、本地实现、在新隔离命名空间 `cl51_idx_a1` 中验收、只读证据整理。没有任何生产操作：

- 没有关闭或改动生产 HELD，没有写生产账本；
- 没有恢复第 6 批索引，没有续跑第 7–20 批；
- 没有运行 H5、Wayformer 或训练。

结论只写观测到的事实。

## 总状态

| 步骤 | 结果 |
|---|---|
| A 生产闸门路径 | 闸门进程不安装 C 的守卫，filelock 探测不在链接禁令下，**未判为生产闸门阻塞**（附带条件见 A 节） |
| B 历史重新绑定登记 | 完成。120 条 recording：类别 1 共 115 条，类别 2 共 5 条（各批第 1 条），类别 3 共 0 条；17,982 个场景的 SHA 0 处不一致 |
| C 第 6 批 index-only 隔离验收 | **部分完成后被测试脚本自身的断言停下**。项 1、3、7 通过；项 5 的旧路径实际已被拒绝，但我的断言要求的拒绝文字不同，判成了失败并停止；项 2、4、6 **未运行**。按“停下后不要修了再跑”，没有补跑 |
| D 预算门槛与余量表 | 四项硬闸在三种“下一任务”取值下全部通过；余量表 125 行 |
| 生产记录 | 20 次只读摘要全部相同：业务 SHA `53ea93ea…cb771`，355/357/46,718/3/2，两笔 HELD 未变，唯一打开者仍为 893054 |

---

## A. 生产闸门路径核查

证据：`A_gate/A_FINDINGS.json`、`evidence/A_server_readonly/`。

### 本地静态

**调用链**
1. v0.27 `production_cli.py run()` 中，批次转换和索引完成后调用 `e_writer_adapter.run_writer`（L479–481）。
2. `run_writer` 先用 RPC 预占 `autobot_h5`，再启动子进程：`[native_E.python, -B, E/code/run_dynamic_autobot_sample.py …]`。
3. E 把 `TMPDIR` 设为 `<autobot_sample>/.work/tmp`。`native_write()` 先给 `unitraj` 和 `unitraj.datasets` 放占位包，再 `import unitraj.datasets.base_dataset`。
4. 导入链：`base_dataset.py:9 from metadrive.scenario…` → `metadrive/__init__.py:3` → … → `engine/base_engine.py:15` → `pull_asset.py:9 import filelock` → `filelock/__init__.py:38` → `_strict.py:79` 在模块顶层调用 `_probe_link_follow_symlinks()` → `_strict.py:73 os.link`，探测在 `tempfile.TemporaryDirectory()` 内进行。

**解释器与环境**
- 解释器：`unitraj_cu128/bin/python`，Python 3.10.22。
- 环境变量：`CUDA_VISIBLE_DEVICES=''`，各线程数为 1，`PYTHONDONTWRITEBYTECODE=1`。

**守卫**
- E 入口不安装 `RuntimeGuard`、`install_no_detach_boundary`，也不注册任何 audit hook。
- 服务器上已部署的 E 源码中，这些标记全部不存在。
- 因此不存在“装在导入 SDK 之前还是之后”的问题。

**与 v0.27 第 2–5 批闸门的对比**

以下各项相同：
- E 入口 SHA `5139a1c8…`：v0.27 计划、v0.46 隔离计划和今天的部署文件一致；
- E 的 Python 一致，第 2–5 批的 `e_runtime_plan.json` 中也记录为 unitraj_cu128；
- `e_writer_adapter.py` 完全相同。

`production_cli.py` 的差异逐项如下，没有一项改动闸门调用点：
- `isolation_stop_after_index`；
- 锁定的测试 cohort；
- 每条 recording 的 runtime 额度绑定；
- 索引 128 MiB 最大值；
- font/maps sidecar 的 `read_bound`；
- 隔离 runtime 收尾批准字段；
- runtime 的 `CLOSED_RESIDUAL` 回执计入费用；
- 索引后提前返回。

目前没有获批的 v1.10.3 **生产**计划。v0.46 的计划是 ISOLATION_E2E，闸门从未执行。

### 服务器只读（未 import SDK，只用 `find_spec`、`importlib.metadata` 和读取源码）

| | 闸门环境 unitraj_cu128 | 场景 writer 环境 convert_nuplan |
|---|---|---|
| Python | 3.10.22 | 3.9.23（不是同一个 Python） |
| filelock | 3.32.3，`site-packages/filelock` | 3.19.1 |
| `_strict.py` | 存在，SHA `379d37ee…`，mtime 2026-10-16 17:08 | **不存在**；`__init__.py` 也没有 `_strict` 导入 |
| metadrive 到 `import filelock` 的链 | 成立（`/repos/MetaDrive`，13 处都在顶层） | 成立（`convert_nuplan/src/MetaDrive`） |

`_strict.py` 第 61–79 行的原文已保存在 A_FINDINGS 中：第 73 行是 `os.link(source, Path(directory, "probe-link"), follow_symlinks=False)`，第 79 行在模块顶层调用。

**为什么场景 writer 没有触发**：v1.10.3 的 writer 在守卫下确实会导入 metadrive → `pull_asset` → `import filelock`。但它的环境是 filelock 3.19.1，没有 `_strict.py`，所以进程里根本没有导入时的 `os.link` 探测。这是源码和环境层面的证据，不是推测。

**历史**：第 2–5 批闸门在 2026-10-24 16:55–19:22 通过；filelock 3.32.3 的 dist-info 和 `_strict.py` 的 mtime 早于这些时刻。

- 推断：当时闸门进程里也执行了这个探测，并且因为没有守卫而成功。
- 依据只有 mtime，native.log 中没有 filelock 或 link 的记录（探测成功时不输出），所以标为推断。

### 判定

不记为“生产闸门阻塞”：闸门进程没有链接禁令，代码和解释器路径与第 2–5 批相同。附带条件：

1. 探测会在 E 的 `.work/tmp` 里临时建目录、建链接、再删除；E 的 Quota 不把它当作文件单元。
2. 如果以后在闸门进程中安装 C 的 `RuntimeGuard`（像 v0.50 的对照 worker 那样），同一探测会被拒绝。
3. 本轮没有运行闸门。

---

## B. 第 2–6 批历史重新绑定登记

输出：`REBINDING_REGISTRY.json`（SHA `6c361059…`）和一页说明 `REBINDING_NOTE.md`。原始逐场景和逐文件结果分块存在 `B_rebinding/collect/stream-000…004.jsonl`，共 18,112 行，SHA 列在 HANDOFF。

- **方法**：一条只读 SSH 命令，远端审计钩子禁止写入。每个文件只读一遍，同时算出逐文件 SHA、与 C `sha256_manifest` 同算法的整树哈希，以及 `tree_allocated_bytes` 同口径的分配量。生产账本用 `?mode=ro`，并且不持有长读事务。
- **第 2–5 批**原来没有逐场景核验，本轮已补齐。**第 6 批**按提示直接用 D v0.33 的 3,532 个场景 SHA；今天重算 0 处不同。

| 类别 | 条数 | 说明 |
|---|---:|---|
| 1 可由原场景哈希证明 | 115 | 场景 SHA 等于原期望；整树哈希和分配量都等于原提交；键顺序闭合 |
| 2 场景一致、整树不一致 | 5 | 第 2–6 批各自第 1 条：分配量少 8,192 B，整树哈希不同。提交后 ctime 变化的只有 `.runtime/tmp`（现在为空）。非场景文件只有 3 个元数据文件和 `.runtime/mpl/fontlist-v390.json`，它们的 SHA 与 v0.36 的退出后观测相同 |
| 3 缺失基线 | 0 | 没有整条落入；缺口逐条写在类别 2 上 |

原场景 SHA 期望的来源：

- 第 2–5 批：已提交批索引的 `scene_manifest.json`。四个索引当前的整树哈希和分配量都等于其账本 artifact。
- 第 6 批：只有 v0.33 的退出后采集，加上 HELD 状态的部分索引（4 个文件的 SHA 与 v0.33 一致）。这一来源**没有账本哈希约束**。

明确写出的类别 3 缺口：

1. 提交时没有逐文件的辅助清单，被删除的 `.runtime` 文件的名称、字节和哈希无法还原；
2. 三个元数据文件提交时的单文件 SHA 没有记录，只有退出后观测；
3. 第 6 批没有已提交的索引。

原来的 PASS 记录保持原样；本登记不写“旧树从未变化”。

---

## C. 第 6 批 index-only 真实规模隔离验收

- 隔离根：`/mnt/disk1/thsxw/unitraj_av2_v1/isolation/cl51_idx_a1`；新测试账本和 endpoint 是 `idx/test.sqlite3` 和 `idx/s`。
- 入口：C v1.10.3 实际的 `index_only_entry.py`，18 个代码文件的 SHA 与 `CODE_SHA256.json` 和 d46 部署件一致。
- 解释器：与生产转换相同的 `convert_nuplan/bin/python -B`，CPU，单线程。
- 测试脚本：`C_index_only/package/run_cl51.py`（SHA `81add410…`）。
- 证据：`evidence/C_readback_2_final/`（报告、配置、revalidation、FINAL）和 `evidence/C_isolated_ledger_after_stop/`。

### 源绑定（按 B 步登记）

源账本快照用 sqlite backup 从 `?mode=ro` 的生产库复制：

- 业务 SHA 等于生产的 `53ea93ea…`；
- 用 `immutable` 方式核验：integrity ok，无 `-wal`/`-shm` 侧文件。

5 条第 1 recording 逐条调用 C 实际的 `published_revalidation.py`，全部返回 `CURRENT_PUBLISHED_CONTENT_REVALIDATED_NOT_AUTHORIZED`：

| 批次 | 场景数 | 分配量差 | 原整树 SHA | 当前整树 SHA |
|---|---:|---:|---|---|
| 2 | 96 | 8,192 | `33b17775…` | `9d968da4…` |
| 3 | 47 | 8,192 | `6b7b3621…` | `8bb38575…` |
| 4 | 59 | 8,192 | `1755c4a9…` | `be99dfdc…` |
| 5 | 91 | 8,192 | `9e1413c8…` | `42b935ed…` |
| 6 | 213 | 8,192 | `153e6d76…` | `afa2b0fe…` |

请求中的字段来源：

- 退出后元数据基线：取 v0.36 的观测值。
- 分配量差 `observed_allocated_decrease_bytes`：取 v0.36 的值 8,192。
- 机制证据：v0.37 RESULT.json。
- 历史观测：v0.36 SERVER_EVIDENCE.jsonl。

这些文件都以 hash 绑定后部署进隔离根。

随后我建立了 `ISOLATION_REGISTRY.json`（SHA `bbea129f…`），字段为 `approved:true`、`scope:"ISOLATION"`、`production_authorized:false`。

- 这是我依据本提示 C 步的授权创建的隔离范围批准，不是生产批准。是否接受此做法由审查方判断。

结果：index-only 只对第 6 批第 1 条使用当前绑定，其余 23 条照常检查原整树和原分配量。

### 逐项结果

| 项 | 结果 | 证据 |
|---|---|---|
| 0 预检（只预检） | 通过：所需预占 39,153,664 B；5 个文件逻辑负载合计 38,814,983 B；引用的原提交 13,609,668,608 B（不重复计费） | `case0_preflight.json` |
| 1 精确额度 | **通过**：最大值用候选规则 128 MiB，实际预占 = 所需 = 39,153,664 B，COMMITTED 38,825,984 B；没有新的 recording 预占，retry 0；`source_revalidation_tokens` = [`560a406f…`] | `case1_exact.json`、新验收记录 `VALIDATED_INDEX.json`（SHA `197eea61…`） |
| 2 少 1 个分配粒度 | **未运行**（测试脚本已停止） | — |
| 3 超过最大值 | **通过**：最大值设为所需减 4,096（39,149,568 B），实际入口报 `INDEX_MAX_BEFORE_RESERVE`，退出码 1；账本前后完全相同，没有输出目录，没有 HELD | `case3_over_maximum.json` |
| 4 额外 HELD | **未运行** | — |
| 5 旧路径 | **旧路径实际已被拒绝**：`resolve_validated_index(requested_root=<旧部分索引>)` 抛出 `IndexRejected: requested index is not the newly validated path`，同时新路径解析成功。但测试脚本要求的是更后面一道检查的文字（`old partial index is forbidden`），因此把它记为 `pass:false`，并按“负例未被拒”停下 | `case5_old_path.json` |
| 6 五个文件的语义与键顺序 | **未运行**（断言没有执行）。只读观测（不是断言）：`scene_manifest.json` 和 `conversion_binding.json` 与旧部分索引逐字节相同；`dataset_summary.pkl` 和 `dataset_mapping.pkl` 字节不同（mapping 存的是相对于新索引位置的路径，大小 536,958 B 对 250,821 B）。语义等价**没有核验** | `C_isolated_ledger_after_stop/RESULT.json` |
| 7 峰值、预占、提交 | 只读取自隔离账本：预占 39,153,664；写前授权峰值 38,891,520（13 次 `write_authorized` 中 actual+next 的最大值，不是物理瞬时峰值）；提交 38,825,984，artifact SHA `cf5a3c08…` | `evidence/C_isolated_ledger_after_stop/` |

第 6 批旧索引失败时，`production_manifest.json` 写前所需为 38,604,800 B。本次新规则按真实序列化长度预占 39,153,664 B，并通过了。

### 部署过程中的一次我方失误（已披露）

1. 第一次部署时，本机 `py_compile` 产生的 `package/__pycache__/*.pyc` 被打进了包。服务器在写这个路径时失败。
2. 失败前只建了 3 个空目录（`package`、`package/C`、`package/evidence_inputs`），没有写任何文件，测试脚本没有启动。只读核查结果在 `evidence/C_partial_after_failed_deploy/`。
3. 我用 `deploy_cl51_resume.py` 补写了包文件：它先断言服务器上只有这 3 个空目录，再写入，并排除 `__pycache__`。没有删除任何文件，也没有重跑任何测试。
4. 另外，B 步采集脚本结尾的生产摘要被它自己的只读钩子拦下（`fuser` 以 O_RDWR 打开 `/dev/null`）。数据采集当时已经完成，之后另做了一次只读的收尾摘要。

### 本步测试预占的终态与残留

- 自建的测试预占只有 1 笔：`9dcae335…`（项 1）为 **COMMITTED**。项 3 没有产生预占；项 2 和 4 没有运行，所以没有其他预占。
- 隔离调度器 `idx`（PID 3378269）在测试脚本结束时按精确身份停止，exit -15。测试脚本进程（PID 3378140）已不存在。
- 残留：
  - 隔离根中的文件：新索引 38.8 MB、源快照、配置、报告、`idx/test.sqlite3` 及其 `-wal`/`-shm`、socket 文件 `idx/s`；
  - 根目录总分配约 59.7 MB；
  - 都没有删除。

---

## D. 预算门槛与四列余量表

输出：`BUDGET_GATES.json`（SHA `b5b9d8fc…`）。计算调用的是实际的 v0.46 `budget_forecast.Forecast.check`，并把四项硬闸逐项列出数字，四项都保留拒绝效力。

服务器只读输入（2026-10-25 13:04，`evidence/D_server_readonly/`）：

- current free = 8,306,794,704,896 B；
- 在途未写 = 生产 1,075,056,640 B（1 GiB 旧 HELD 加新索引 HELD 的未写部分 1,314,816 B），加上隔离账本中非镜像的未结承诺 8,105,566,208 B，合计 9,180,622,848 B；
- 隔离部分采用最保守口径：`isolation/` 下所有 sqlite 中，token 不是生产两笔 HELD 的未结行全部计入，包括 cl50 的两笔（101,482,496 B），d41/d43 各约 1.45 GB，以及历史备份和测试夹具副本。逐个账本的分类见 JSON。

候选额度：

- 第 7–20 批共 436 条 recording，逻辑配额为原值 ×1.25，并取整到 4 KiB，初始值等于最大值；预占合计 438,498,009,088 B；
- 每条 recording 的 runtime 67,174,400 B，合计 29,288,038,400 B；
- 第 6–20 批 15 个索引，每个最大 128 MiB；
- 第 6–20 批 15 次 AutoBot 合计 15,820,783,616 B。

| 下一任务 | 实时磁盘（≥4 TB） | 完成磁盘（≥4 TB） | scenes 完成 ≤ cap | scenes 下一笔 ≤ cap | `Forecast.check` |
|---|---|---|---|---|---|
| 第 6 批索引 134,217,728 | 8,297,479,864,320 通过 | 7,811,993,985,024 通过 | 726,642,823,168 / 900,000,000,000 通过（余 173,357,176,832） | 256,977,727,488 通过 | PASS |
| 最大单笔发布 + runtime 5,082,222,592 | 8,292,531,859,456 通过 | 同上，通过 | 同上，通过 | 261,925,732,352 通过 | PASS |
| 最大 AutoBot 1,302,462,464 | 8,296,311,619,584 通过 | 同上，通过 | 同上，通过 | autobot 10,003,070,976 通过 | PASS |

另外两个 stage 也都通过：autobot_h5 完成后为 24,521,392,128 / 1.1 TB；wayformer_h5 的未来量记为 0（未授权）。

### 四列余量表

`BUDGET_GATES.json.headroom_table` 共 125 行：120 条 recording 加 5 个批索引。列为实际提交、预占（初始/最终）、最大值、写前峰值需求。125 行全部有事件记录，没有“无记录”行。

按 峰值/最大值 排序的前 10 行：

| 批 | 对象 | 实际 | 最大 | 写前峰值 | 峰值/最大 |
|---|---|---:|---:|---:|---:|
| 6 | 批索引（HELD） | 36,777,984 | 38,092,800 | 36,843,520 | 0.9672 |
| 2 | 批索引 | 37,081,088 | 39,059,456 | 37,146,624 | 0.9510 |
| 5 | 批索引 | 34,299,904 | 37,761,024 | 34,365,440 | 0.9101 |
| 3 | 批索引 | 36,945,920 | 41,254,912 | 37,011,456 | 0.8971 |
| 4 | 批索引 | 33,423,360 | 37,761,024 | 33,488,896 | 0.8869 |
| 5 | rec 2021.09.08.03.13.47_veh-51 | 755,372,032 | 943,493,120 | 755,437,568 | 0.8007 |
| 5 | rec 2021.09.06.03.27.22_veh-53 | 420,278,272 | 536,080,384 | 420,343,808 | 0.7841 |
| 3 | rec 2021.08.30.07.18.25_veh-51 | 713,297,920 | 924,270,592 | 713,363,456 | 0.7718 |
| 4 | rec 2021.09.02.07.47.07_veh-51 | 400,494,592 | 521,601,024 | 400,560,128 | 0.7679 |
| 2 | rec 2021.08.18.08.10.40_veh-51 | 772,841,472 | 1,019,351,040 | 772,907,008 | 0.7582 |

第 6 批索引那次被拒的写前需求是 38,604,800 B，已知但不在事件中（授权被拒，没有生成事件），对最大值的比例为 1.0134。本轮没有设置新的自动阈值。

---

## 改动清单

C 文件：**没有改动**。部署的 18 个文件与 C v1.10.3 的 `CODE_SHA256.json` 一致。

新建的本地文件均在本目录中：

| 文件 | 用途 |
|---|---|
| `common.py` | SSH 封装和生产只读摘要 |
| `A_gate/a_server_readonly.py`、`A_gate/a_findings.py` | A 步 |
| `B_rebinding/b_collect_readonly.py`、`b_prod_after.py`、`b_analyze.py` | B 步 |
| `C_index_only/precheck_readonly.py`、`deploy_cl51.py`、`deploy_cl51_resume.py`、`readback_cl51.py`、`inspect_partial_readonly.py`、`c_evidence_readonly.py`、`package/run_cl51.py` | C 步 |
| `D_budget/d_server_readonly.py`、`d_compute.py` | D 步 |
| `e_production_proof.py` | 生产未变证明 |

服务器端：只新建了 `cl51_idx_a1` 这一个目录，没有删除任何文件。

## 生产记录未变的证明

`evidence/PRODUCTION_UNCHANGED_PROOF.json`：

- 每段服务器脚本开头和结尾的摘要，加上 cl51 测试脚本自己的前后摘要，共 20 次；
- 全部为 `53ea93ea…cb771`，计数 355/357/46,718/3/2；
- 两笔 HELD 不变：`973eb53b…` 为 1 GiB / actual 0，`0c328153…` 为 38,092,800 / 36,777,984；
- ledger、`-wal`、`-shm` 和 socket 的唯一打开者都是 893054，start_ticks 629264735。

缺口有两处：B 采集脚本自身的收尾摘要（另做了一次补上），以及第一次部署失败时没有产生结果行。

## 数据规则

- 原始场景文件及其身份绑定都没有改动。
- 场景字典的键顺序对模型输入的影响仍是 H5 与训练之前**尚未解决**的关口；本报告没有任何地方把它写成已排除或无影响。

## 阻塞项与待审查

1. **C 步没有完成**：项 2（少 1 个粒度）、项 4（额外 HELD）、项 6（五文件语义和键顺序）没有运行；项 5 的判定需要审查方确认能否接受“被前一道检查以不同文字拒绝”。是否用新命名空间补跑剩余项，由审查方或用户决定。
2. 我自建的 ISOLATION 范围 revalidation 批准（`approved:true`）是否可以接受。
3. 第 6 批原场景 SHA 期望没有账本哈希约束，依赖退出后采集和 HELD 部分索引。
4. 闸门对 filelock 探测的依赖：目前没有链接禁令；以后若给闸门加守卫，会被拒绝。
5. 生产 HELD、第 6 批恢复、第 7–20 批续跑、H5、闸门、Wayformer、训练：全部未授权，也都没有执行。
