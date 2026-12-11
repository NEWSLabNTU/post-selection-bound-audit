# CL v0.98 5 条条目与 T2–T6 申请：交付报告

状态：**可审查的本地候选，只在本机做。** 这部分工作没有连接服务器。D0 第 2 步和 T2–T6 的任何服务器执行都未批准。交付后停。

依据：`APPROVAL_NOTE_CL_v0_98_entries_D0fix_Tpack.md`（5d0f2669…）第一、三部分。D0 窄修已单独交付（`d0_rev3\REPORT_D0R3.md`）。

**旧交付保留：** 原配置、原报告、`attempt_01`、`rev4` 都没动。**服务器 T1 仍是 rc 9。** 所有新文件在 `tpack\`。

## 1. 5 条环境条目

`APPROVED_ENVIRONMENT_EXCEPTIONS.json`（`6660749d…`）。`make_entries.py` 从绑定的 T1 stdout（`d25d693b…`）取完整 `real_path` 原值，并与附言列的模块、种类、SHA、版本逐项核对，任何一项不符都停。

| 种类 | 模块 | 版本字段 |
|---|---|---|
| `metadata_missing` | `lightning_fabric` | `2.6.6`，null |
| `version_attribute_missing` | `metadrive` | null，`0.4.3` |
| `outside_purelib` | `metadrive` | 不带 |
| `version_attribute_missing` | `scenarionet` | null，`0.0.1` |
| `outside_purelib` | `scenarionet` | 不带 |

附言文字里的 `init.py` 是 `__init__.py` 的显示结果；按附言「完整 real_path 原值」写入，stdout 里是 `__init__.py`。

**离线重分类（`OFFLINE_RECLASSIFICATION.json`）：** 5 条问题，5 条精确匹配，unmatched 为空，没有未用条目。**这是离线结果，不是服务器 T1 通过。**

**新配置（`t1_config_with_entries.json`，`4630b019…`）：** 只改了例外表、status 和 notice，标记 `OFFLINE_ONLY`，从未运行。

**反例：** 改 SHA、改路径、改版本都不匹配；少一条、多一条新问题都留在 unmatched。

## 2. T2–T6 申请和工具

申请：`T2_T6_EXECUTION_REQUEST_DRAFT.md`。**请先看它的第 1 节**，有三点需要你判断：CPU `devices` 的源码只能确定到一半、样本键要在服务器上生成、T5 会留下一条 HELD。

| 文件 | 内容 |
|---|---|
| `rev5\` | rev4 加 CPU `devices` 规则，新增 `tpack_compare.py` |
| `run_tpack.py`、`remote_tpack.py` | runner 和远端脚本，一次 SSH，第一个不符合预期的步骤就停 |
| `READ_WRITE_LIST_TPACK.md` | 读写范围和上限 |
| `ENTRYPOINT_DEVIATION_REGISTER_v4_DRAFT.md` | 新增 D-43、D-44 |

**入口改动（rev5）：** `entry_config.py`：CPU 只接受整数 1，GPU 仍只接受一元素列表。`train_entry.py`：每设备 batch 的计算兼容整数。其余入口文件与 rev4 字节相同。

**Windows 长路径小修：** 取回文件改用短名（路径 SHA 前 16 位加文件名末尾），`FILE_NAME_MAP.json` 保留远端路径映射。每个文件写后回读核 SHA；写失败只记录，不再让判定崩溃。判定逻辑不变，历史 attempt 没有补写。

**顺手修了：** 空文件没有分段内容，以前会被当成没取回；现在按空文件保存。

## 3. 我作的决定（请审）

1. **批次选 0007，样本选数据集索引 0–7。** 理由见申请。
2. **预检增加读取：** 两份 `cpu.py`、`file_list.pkl`、账本 `status`。这是工具能在 T2 之前停下的依据。
3. **`pickle` 破例：** 远端按令牌扫描默认禁止 `pickle`，这里为读键放行了两处。读取器不解析任何类，所有值都变成空对象，不执行其中内容；有测试核对指向 `os.system` 的内容不会执行。
4. **T2 从运行记录核 5 条全部匹配。** 入口停在 T2 时不打印表结果，所以多读一个文件；读不到结果也算停。
5. **预占数字是估算。** 只有模型参数量是本地算出的。

## 4. 测试结果

| 范围 | 结果 | 文件 |
|---|---|---|
| rev5 单元测试（Windows，替身第三方包） | 541 项通过，跳过 6 项 | `test_results\rev5_unittest.txt` |
| 远端夹具（WSL；真实远端脚本和判定，替身入口和账本 socket） | 77 项，0 失败 | `test_results\remote_fixture_tests.json` |
| 本地（runner、配置规则、短名、条目、比对） | 74 项，0 失败 | `test_results\runner_tests.json` |
| 变异：远端 | 30 条，全部拦住，对照组干净 | `test_results\mutation_tpack_remote.json` |
| 变异：本地 | 14 条，全部拦住，对照组干净 | `test_results\mutation_tpack_local.json` |

**第一轮没拦住 4 条，都是测试缺口，已补：** 比对列出差异却返回 0；拒绝反例以别的退出码结束；GPU 写整数；CPU 写列表。

**配置规则的验证：** 11 次运行的配置都过了真实的 `entry_config.resolve`、`check_flow` 和申请行核对。

**长路径：** 测试用接近真实深度的目录，确认旧命名会超 260 字符，新命名能写入。

## 5. 没有覆盖的

- **最大的缺口：** 远端夹具的入口是替身，只验证组内顺序、停止规则、配置规则和写入。真实入口只在替身第三方包上走过。真实 Lightning、H5、GPU 都要到服务器才第一次见。
- **`tpack_compare.py`** 在单元测试里只用替身的谱系和加载函数验证，没有比对过真实 checkpoint。
- **两份 `cpu.py` 未读。** 判断依据是记忆，预检会核对。
- **`CUBLAS_WORKSPACE_CONFIG`** 凭记忆提出，没有本地来源。
- **没有重跑：** `rev5` 的整套 `mutation_check.py`、路由变异 `mutation_route.py` 和 3 个 `wsl_*` 脚本。路由代码与 rev4 字节相同；`devices` 变异已覆盖。
- **SSH 真实断开、14,400 s 是否够用、GPU 显存是否够用，都未知。**
- **Windows 上 2 项符号链接用例跳过；** 其余 4 项跳过的是 POSIX 专用用例。

SHA：`FINAL_SHA_TPACK.txt`。清单：`DELIVERY_MANIFEST_TPACK.sha256`。
