# 审查方把关记录：CL286 修订 02 第一阶段交付（2026-11-19）

写于 20:33 之后（UTC+08:00）。记录人：审查方。噪声对照真值与 WOMD 评估真值都没有读过。

## 输入

`cl286_noise_controls_execution\REPORT_CL286_AMENDMENT_02.md` `313c355398d80bf9c2827a590b557c50074b4d347c59304074723cdfb1a6a20a`，以及它列出的交付文件。

## 逐条核对

| 核对项 | 方法 / 原文 | 结果 |
|---|---|---|
| 报告所列 5 份交付与 3 份证据的 SHA | 本机计算 | 全部一致 |
| `amendment02\` 中 30 个包成员 | 本机逐个计算，与报告改动表对照 | 改动表所列 20 项一致 |
| 范围：`cl286_analysis.py`、`cl286_constructed.py`、`vendor\` 两个文件未改 | 与 `amendment01\` 比对 SHA | 已核，四个文件完全相同 |
| `config.json` 只新增字段 | 逐键比较 amendment01 与 amendment02 | 已核：只新增 `desktop`、`launch`、`training_watch`、`access_authorities`、`historical_scoring` 五项，原有键值全部不变 |
| M1：python 与 ssh 路径断言；ssh 选项 | `cl286_controller.py` 94–105 | 已核：在建目录、调用远程命令之前断言；加了 `-T`、`ConnectTimeout=30`、`ServerAliveInterval=30`、`ServerAliveCountMax=6` |
| M1：stderr 存档 | `cl286_controller.py` 108–153 | 已核：读线程并行排空，写入证据目录 |
| M1：取回结果 | `cl286_controller.py` 156–207 | 已核：两种报告名都查，远端 sha256sum 与本地哈希比对，成功报告须含 15 个已完成的回执，追加去重 |
| 生产运行前用独占方式打开正式日志（复审第 2 条） | `cl286_controller.py` 210–213、246 | 已核：生产与预检都在首次远程命令之前做；不写入 |
| M2：预检中真值工厂换成哨兵，开发集 H5 只做 `os.stat` | `cl286_preflight.py` 26–30、388–389、398 | 已核 |
| M2 a–j 各项均有实现 | `cl286_preflight.py` 400–414 | 已核：每项一个步骤，依次执行 |
| M2 h：彩排用另一种子 S0 的 Top-1 作合成真值；输出只进预检目录；训练 epoch 超过 1,800 秒即停 | `cl286_preflight.py` 197–212、434–455、555–600、286–321 | 已核 |
| M3：生产中前移晚检查 | `cl286_truth.py` diff（`roles.late_checks()` 在首次打开之前）；`cl286_roles.py` `late_checks` | 已核 |
| M4：已打开标记落盘并 fsync | `cl286_runtime.py` `mark_opened` → `save_new`（'x' 方式创建并 fsync） | 已核。未对目录做 fsync；报告已把这一点列为残余限制 |
| M5：日志条目按模板写全 | `cl286_controller.py` 68–91 | 已核：逐项对照 `ACCESS_ENTRIES_CL286.md` 的模板 |
| 绑定文件：各种子输入的 SHA 与冻结配置一致；`cross_permitted` 为 null | `BINDINGS_CL286_TRUTH.json` 与 `amendment02\config.json` 的 `input_sha256` | 已核（15 项逐一相符） |
| `ORIGINAL_SCALARS.sha256` 的来源 | `BINDINGS_SOURCES_CL286.md` 第 83 行 | 已核：抄自修订 01 冻结的 config，不是从实测值重算 |

## 发现

**MUST（审查方派发的错误所致）：正式预检的桌面端必然失败。**
- `desktop_checks` 对桌面路径用 `cfg['free_bytes']`，即 1 TB 的门槛（`cl286_preflight.py` 72–74、43–69）。
- 桌面 D 盘总容量约 652 GB，可用约 89 GB（审查方 20:30 之后在本机查得）。总容量本身就不足 1 TB，所以不论何时运行，这一项都必然失败。失败发生在远端启动之前，不涉及真值，但会挡住预检。
- 根源在审查方的派发 M2 g："冻结的 1 TB 门槛照旧适用于每个文件系统"。而原规定（补充 01 第 2 条）只针对 241 的 `/home`。执行方照字面实现，冻结记录也写了"1 TB 门槛在两种模式下都不降低"。
- 241 上的写入位置都在 `/home`（2026-11-18 清点时可用 5.4 TB），1 TB 的门槛对它们正当。

**修法：** 在 config 新增桌面专用的门槛字段（只新增，不改原有的 1 TB），`desktop_checks` 改用这个字段；补一条测试；重新冻结并部署。门槛取值须由用户裁定。

**NOTE：**
1. 已打开标记没有对目录做 fsync，断电时仍可能丢失。报告已如实列为限制。
2. 旧场景 cross unknown 的期望改为零打开，这是 M3 前移检查的必然结果，理由正当。
3. config 中 `wrap`、`cross` 两个路径仍指向 `amendment01/vendor/`，字节与 `amendment02/vendor/` 相同。`amendment02/vendor/` 的两份副本在生产中不会被用到。

## 处理

等用户裁定两件事：
1. 桌面门槛的取值；
2. 第 28 轮的区间。

裁定后，审查方写一份派发给执行方，内容包括：
- 修桌面门槛，重新冻结，部署；
- 把许可依据填入绑定文件；
- 运行正式预检。
