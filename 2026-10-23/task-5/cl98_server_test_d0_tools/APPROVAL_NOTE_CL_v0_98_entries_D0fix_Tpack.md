# APPROVAL NOTE — CL v0.98：5 条环境条目、D0 重启核验窄修、T2–T6 申请准备（均为本地）

- 记录：用户 2026-10-31 22:38（UTC+08:00）消息原文，逐字保存（附件文本）。本附言优先于申请与提示。
- 审查方核对：d0_rev2/remote_d0r2_execute.py 第 395–400 行，stat_of(proc.pid) 的结果只用于取信号掩码，未在写 started=True 与记录 new_daemon 之前判定进程仍在——用户所述错误放行属实。T1R2 报告 fcde10d3… 与设备一致。
- 未批准：D0 第 2 步、T2–T6 的任何服务器执行。

## 用户原文（逐字）

三项结论：批准这 5 条精确环境观察，不单独再跑一次 T1；D0 第 2 步暂不批准，只修一个会错误报成功的分支；现在开始集中准备 T2–T6 的 S 值和执行申请。

一、5 条观察可以批准，但历史 T1R2 仍是 rc9。

已核报告 SHA：fcde10d36b4d900c7edec54e901ff78c4654b5ace4cb07a353964f53838efbf9。
取回的 T1 stdout SHA：d25d693bcee342489b2b3aadcd0718066b72f43f338cb3d84a5a8a6f211371e0。

输出完整、配置和启动环境相符、sha_problems 为空，五条问题均有实际路径与 SHA。批准的是这些具体观察，不是“安装方式必然正确”或整个包已证明兼容。

精确批准以下条目：
- lightning_fabric：metadata_missing；实际文件为既定 unitraj_cu128 环境内的 site-packages/lightning_fabric/init.py；SHA 548300ef35a4c4cfde13441afe22592a90caf89bee6030595bc299d267916835；version_attribute 为字符串 2.6.6，metadata_version 为 null。
- metadrive：version_attribute_missing、outside_purelib 两条；实际文件为 /mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/init.py；SHA ca707531ce36f05447e5c89f4507398bfcb11c907b8f613f5849212ba3b50524；version_attribute 为 null，metadata_version 为字符串 0.4.3。
- scenarionet：version_attribute_missing、outside_purelib 两条；实际文件为 /mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/init.py；SHA 9592c51e3ec5da7c28e0739a8489aa5d3308e0259f226c892e7bbfd644319228；version_attribute 为 null，metadata_version 为字符串 0.0.1。
所有路径按上述绑定 stdout 中的完整 real_path 原值写入。按现有 schema，三个版本类条目含两个版本字段；两个 outside_purelib 条目只含种类、模块、路径和 SHA，不额外塞入版本字段。

批准本地生成这张表和新配置，做离线重分类。 用已取回的原始问题验证五条精确匹配、无 unmatched；不要修改原配置、原报告或服务器 rc9，也不要把离线结果称为“服务器 T1 已通过”。T2 开头用同一张表重新执行检查，匹配且没有新问题才继续，不另加一次独立 T1。

Windows 长路径问题也批准作一次本地小修：缩短未来证据文件名并保留远端路径映射，核对保存完整性，不改判定逻辑，不补写本次历史 attempt。随下一份测试工具一起交付即可。

二、D0 确实有一个必须修的错误放行。

我核到 remote_d0r2_execute.py 第 395–400 行：新守护进程成功响应一次 status 后，即使随后检查已经得到“进程消失”，仍可能写 started=true、start_ticks=null，并最终返回 completed=true。这不是要求证明它永远存活，而是不能在已经观察到它退出时仍报重启成功。

批准仅本地窄修： 保存新进程首次取得的启动身份；status 核验之后，须确认子进程未退出、PID 仍存在、start_ticks 一致、socket 仍存在。任一不成立就按失败停止，不写 completed=true。补“响应一次 status 后退出”和“身份变化”两个反例，重算受影响 SHA 与 stdin，旧交付保留。

除此之外，不重开迁移设计、不重跑预检、不增加服务器步骤。修后交回即可申请第 2 步。

WAL 后备这次不预批。 当前工具没有实现或测试“自动启动旧服务”的分支；启动旧服务可能处理 WAL、创建 socket 或写数据库，不能称为不会动数据。保持现有规则：停服后视图仍不明就停止、报告，另行处置。也不要把“没有其他写入方”当作已知事实，仍由执行前重读判据决定。

三、现在集中准备 T-pack，不再逐项开会。

先明确测试用值：strategy=auto、shuffle=false、drop_last=false、workers=0；precision 显式设为 32-true、profiler=none。32-true 已有这次取回的 Lightning 解析源码支持，实际 Trainer 值仍在既有测试中核验。这些是测试配置，不自动变成正式训练配置。

已有的 batch=1、accumulate=1、不缩放学习率、logger=none、fixed_overhead_bytes=0 直接引用。其余放在同一份 T2–T6 具体申请里提出：
- 已验收测试批次、样本键及实际文件绑定；
- 各次新运行身份与写域；
- 短段长度、恢复切点和里程碑；
- 每次预占及失败留存等分项，阶段累计不得超过已批准的 16 GiB；
- float32_matmul_precision、CPU／GPU 的实际设备参数与停止点。
不要因为 GPU 的 devices 要求是一元素列表，就未经核实把同一种写法套给 CPU Trainer。这个问题在申请准备时按现有 Lightning 源码解决，不靠服务器试错填参数。

本次批准的是上述本地准备和两个窄修，不是 T2–T6 或 D0 的服务器执行。这样下一轮只需审具体运行方案和修正结果，就能继续推进。