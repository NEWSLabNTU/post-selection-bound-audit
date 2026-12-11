# v0.5 本机分类规则收尾

本轮按主对话对 37 项的裁定，撤销 v0.4 新增的历史主文件 SHA 阻断。没有 SSH、部署、服务器服务/测试、生产账本写入或 HELD 操作。原 v0.4 完整保留。C/E、共享额度计算、C 来源校验和生命周期代码不变。

## 代码行为

完整 inventory 文件 SHA 固定为 `3a5a5fcc01e0af76b5c89a8dfb84ecac7ba3554081a0a8d607d0771d73a0b01a`。部署前共享预检和控制器预占前预检均传入其原始字节，由同一 `registration_from_bytes()` 验证。每项分类的全部字段还以 canonical entry SHA 对照登记，防止新增路径、角色改写、身份变化或证据删改。

已登记 SNAPSHOT / MUTATION_FIXTURE / NON_CAPACITY_CONTROL 按既有角色、来源执行证据及重复义务归属排除，不打开 SQLite。若已经有 `frozen_binding.main_sha256`，仍执行该字节匹配。没有该字段的 37 项不再被要求追补历史文件 SHA。报告明确 `current_business_content_verified=false`，以及主文件 SHA 不覆盖 WAL；不声称本轮核验了这些库当前业务内容或整个文件集合不变。

所有登记路径仍核文件身份与别名冲突。AUTHORITY / WORKING_COPY 继续 `mode=ro`、`query_only`、`BEGIN` 读取当前含 WAL 的事务；服务退出不会免除 ACTIVE/HELD 未写承诺，重复义务及继承行排除规则保持。

原有两项本次运行动态对象仅限既有外壳中精确绑定的本次测试账本和 `root/source_snapshot.sqlite3`。测试账本需实际 metadata 配置完全匹配；快照需精确来源 SHA。它们在共享预检中逐项登记，不能与静态 inventory 身份冲突。没有新增可泛用的 SNAPSHOT 零计费入口。

C 的 CL51b 原始提交验证没有放宽。原 source_snapshot 的完整 SHA、backup/integrity/no-sidecar 证据、新副本及外层/五条 request 的闭合仍保留。实际 C `original_commit()` 在合成 SQLite 上验证缺 SHA、错 SHA 均拒绝。registry 是当前 ISOLATION 夹具，生产授权 false。

四预算硬闸仍由 `shared_budget.evaluate()` 统一计算，部署写入回调之前运行完整预检，并在后续预占前复核。4 TB、阶段 cap、固定开销、index/E/metadata 额度均未变化。

## 本机实际验证

首轮实际执行 40 项，38 项符合预期，进程 exit 1。两项原始异常均保留：

- `live_exclusion_hardlink_alias_reject`：Windows 沙箱在创建合成硬链接时返回 WinError 5，未进入收集器。
- `duplicate_authority_reject`：重复 fixture 先被注册器拒绝，而原断言期待收集器错误字符串；是测试夹具检查层不一致。

限定补测中，重复用例改为先登记单一基准后向实际收集器提交重复项，得到 `duplicate inventory path`。经批准的同一纯本机硬链接检查成功创建合成别名，实际文件身份相同，收集器返回 `registered filesystem identity/alias conflict`。补测进程 exit 0。没有修改运行算法以通过这两项。

合并后的 40 项最终结果全部符合预期，原始 38/40 记录没有覆盖。覆盖包括：已登记无文件 SHA 排除项接受；未登记路径、角色改写、证据缺失拒绝；整个 inventory SHA 错误拒绝；已有主文件 SHA 变化拒绝；活账本 WAL 可见；退出服务承诺仍计；继承排除和重复拒绝；C 原函数连续读取及缺/错 SHA 拒绝；六处 snapshot 引用闭合；四预算负例在部署桩调用前拒绝、正例调用一次；C/E 冻结输入字节回归。

最终实际文件与合成复制测试进程 exit 0：61 个包文件完整 SHA 一致，原始 C 连读两次成功；合成源 sidecar 未变，目标不产生 sidecar。实际登记的 69 项 inventory 静态政策检查缺项为 0；这项只检查本机登记字节和规则，没有打开服务器路径。

部署回调使用桩；C 函数调用使用本机构造的真实 SQLite 文件。没有运行 RPC、SDK、H5 或任何服务器原生链。

## 候选与尚需现场确认

候选 root 仅改为全新 `task_D_batch6_index_gate_native_v0_5_attempt1`，外层及五条 registry 的 request/record/registry/plan 哈希已依次重绑。新目录仍未部署。`execution_authorized=false`、`production_authorized=false`。

现场仍需取得：实际目录清单与登记集一致、文件身份/别名无冲突、已有字节绑定匹配、权威及工作账本当前 WAL 事务和真实未写承诺、新鲜 df 与四闸结果、生产服务与生产摘要状态、真实源主文件复制与 C 来源重验证、C index 到 E 原生 H5/checker 以及进程收尾结果。这些不是新增历史调查要求，本轮没有取得或宣称通过。

新登记的排除项说明见 `delivery/CLASSIFICATION_BINDING.json`；最终结果合并见 `delivery/TEST_COVERAGE.json`；原始 stdout/stderr、三个 OS 退出码、diff、完整 SHA 和原交付未变记录均随包保存。无生产放行裁定。
