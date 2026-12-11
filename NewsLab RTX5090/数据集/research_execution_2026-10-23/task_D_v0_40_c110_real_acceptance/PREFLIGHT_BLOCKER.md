# C v1.10 真实 Linux 接合预检阻塞

## 已证实的当前阻塞

服务器只读取证时间 **2026-10-24 22:58:12.321392 +08:00**，先执行 nvidia-smi。新 C 生命周期尚未部署或运行，151+1 场景没有启动；无新 SQLite/endpoint/预占/H5/HELD。

实际进程 PID **1722555** `(sd-pam)` 仍在，start-ticks **529841779**；`/proc/1722555` owner UID=1000090，status 的 real/effective/saved/fs UID 全部=1000090，与本任务 UID/EUID 相同。cmdline 可读（仅记录长度 9，不披露无关内容）；读取 cwd 与列举 fd 均 **PermissionError/EACCES(13)**。

C 实际 `code/runtime_contract.py` SHA **866f6012404f98fbf394c1daf0971863cb19fa9ea7ad544cf10e03e99a2d7843**：

- 第 52 行 `no_writers`。
- 第 68 行按 `/proc/PID` 的 owner UID 等于当前 real UID 纳入，故 PID1722555 必须纳入。
- 第 76 行直接 `os.readlink(entry / "cwd")`；第 78 行列举 fd。
- 第 88–91 行仅处理消亡/不存在，PermissionError 传播；没有依据 worker 创建时刻筛选。

因此该现场条件与源码组合足以确定：即使转换成功，该 helper 仍在且权限不变时，当前路径会在 worker exit 后的 fence 拒绝。**这不是实际调用 C 函数的失败回执，也不是工具审核 DENIED**；是静态接口与最小现场读取联合识别的前置阻塞。D 没有先制造两笔预占再去撞该条件。

另一个历史候选 PID1722791 `fusermount3` 本次 `/proc` owner UID=0，虽然 real UID=1000090，effective/saved/fs=0；当前 C 谓词会排除它，不能把它计作本次必然阻塞项。

## 已完成的独立核验

- C HANDOFF 完整 SHA **784a923d6a0e489ecd41c88b1c9d94df25367aba4b4f14c239d76f5bfbbc1a22** 匹配；SHA256SUMS 的所有登记文件及 16 个代码绑定逐项核验。具体清单见 `C_DELIVERY_VERIFICATION.json`。
- 原服务 PID **893054 / start-ticks 629264735** 活着；生产 DB/WAL/SHM/socket 四对象唯一 opener 均为893054。
- 原配置 `/mnt/disk1/thsxw/unitraj_av2_v1/configs/task_C_cross_stage_ledger_v1_0/production.json` SHA **1fea061fd6537ea27f01a47fafac49291ede93b0faae82860f2a567474e7d7a3** 匹配。C交付中的ledger core仍为已登记v1.2完整SHA；本轮未重启或替换运行服务。
- 原 input lock 151完整锚点＋1原微测锚点保持，D v0.39 无改动。
- 新 runtime 预算独立算术已加入：436×67,174,400＝**29,288,038,400 B**；最大 publication+runtime 共存＝**5,082,222,592 B**。15笔index仍2,013,265,920 B。使用v0.34明确标注的历史快照重算四道硬闸，全部数值通过；这不是新鲜df或生产放行。runtime真实峰值、实际残留仍 NOT_RUN，不填假数。

## 当前准确状态和最小接口事项

需要 C/根会话明确并测试**真实 Linux 上无法读取的同 UID 辅助进程如何与强身份/会话/无后代证明组合**，或决定继续保守拒绝。D不自行删除检查、忽略PermissionError、添加PID白名单、改权限、改C文件、换环境绕过。

原服务、旧两笔生产HELD、production code/config/ledger均未改变。没有close、restore、resume。未执行任何新的真实转换，故本轮无阶段速率/新scene SHA/PASS可报告。历史2–6重新核验记录也尚未生成；不得以准备好的schema当作接受记录。

此时暂停的是新真实生命周期路径；C契约调整就绪后才接完整151+1及原index-only验收。本次只读SSH已结束，不保持连接或循环重试。全部预算和生产授权仍false。
