VERDICT: BLOCK

## 复审者

Codex（OpenAI / GPT-6 家族），相对实现者 Claude Opus 5.5（Anthropic）为已知跨家族复审。本次使用现有会话，非 fresh。请求及清单的 SHA-256 匹配，清单中的 34 个文件逐项核对通过。按用户采用的分级原则判定。

## BLOCKING

### B1 — VPN 新鲜度和连接结果未绑定到同一次检查的原始记录

**位置。** `vpn_check_v1.py` 用同一次 rasdial 的原始 stdout 和结束时间生成方法记录与 gate 证据。执行驱动检查原始 stdout 的 SHA 与方法记录相同，也检查证据中的显示文本与方法记录的显示文本相同，但缺少两次关键比较。它未把按同样规则解码的原始 stdout 与显示文本比较，也未把证据的 `observed_at_utc` 与该次检查的 `finished_at_utc`（截到秒）比较。新鲜度与 v20 gate 都使用证据的时间及显示文本。 [vpn_check_v1.py:65](../vpn_check_v1.py#L65)、[execute_delegated_action_v6.py:302](../execute_delegated_action_v6.py#L302)、[execute_delegated_action_v6.py:328](../execute_delegated_action_v6.py#L328)、[a4_action_common_v20.py:455](../a4_action_common_v20.py#L455)

**复现。** 使用本轮测试实际生成的成功 VPN 检查记录，在内存中分别构造两组相互矛盾的输入。

- 保持方法记录和原始 stdout 不变，只把 canonical 证据的观测时间改到 20 分钟后，并以改后的时点为当前时间。真实 `check_vpn()`、`fresh()` 和 v20 `validate_approval()` 均接受。实际方法记录已过 300 s 开门时限。
- 保留方法记录与证据的连接显示文本，把原始 stdout 换成 `No connections`，同步方法记录中的原始 stdout SHA。三道校验仍全部接受。

**分级与修复。** 两者都影响开门的授权前提，超出只影响标签的范围。用现有字段核对同一次调用的时间和按生产者同样规则解码后的 stdout，并加两个开门前的拒绝用例。操作者的提权声明仍可原样保留。

### B2 — VPN 标签可将单独提权调用的写入导向约定目录之外

**位置。** VPN 工具将 CLI 的任意 `label` 直接拼到 `VPN_CHECKS`，随后创建目录并写四份文件。Windows 绝对路径会替换前面的根，含 `..` 的路径也能离开该根。执行驱动在 live 模式只检查传入的基准根与标签的 TEST 前缀，之后同样直接拼接；它没有检查拼接后的目录。驱动的 probe 标签也有同样的入口问题。 [vpn_check_v1.py:50](../vpn_check_v1.py#L50)、[vpn_check_v1.py:88](../vpn_check_v1.py#L88)、[execute_delegated_action_v6.py:440](../execute_delegated_action_v6.py#L440)、[execute_delegated_action_v6.py:457](../execute_delegated_action_v6.py#L457)

**复现。** 将一个位于 `test-evidence` 下的新绝对目录名作为 VPN 标签。用内存替身拦截 mkdir 和四项写入，并注入无参数 rasdial 的连接输出。真实 `vpn_check_v1.main()` 返回 0，四个目标均在 `VPN_CHECKS` 之外。再以默认基准根与同一绝对标签喂给真实 `check_vpn()`，它接受原工具生成的标签和记录。live 的基准根及 TEST 前缀检查对此输入不会报错。探针未落盘、未启动 gate、未运行 rasdial。

**分级与修复。** 这改变了提权工具的本地写入范围及 live 授权证据的来源，超出只影响标签的范围。生产者在创建目录前拒绝路径式标签，执行器也对两个标签做同样检查，并核对实际目录位于约定根下。用绝对路径及父目录片段各覆盖一次拒绝。现有单次、独占目录与不重试规则可原样沿用。

## 四个特别判断

1. **上一轮 B1 的实际复现已关闭。** `finally` 保护了 open 后进入收尾的路径，包括记录异常时再次中断。close 前不再写步骤记录。审计 SHA、policy SHA 和记录目录检查的中断可延期，读取最多三次，真实 gate 干跑 H 验证首次 close 只调用一次，仍能登记 LAUNCHED，最后抛出中断。三次读取都失败时，保留真实开门观测并停止。对参数构造至启动子进程之间的几条字节码，我没有发现本仓库实际触发证据，按 Phase 2.5 范围不要求增加机制。已调用的 close 中断时，继续同意不自动重试。 [execute_delegated_action_v6.py:384](../execute_delegated_action_v6.py#L384)、[execute_delegated_action_v6.py:538](../execute_delegated_action_v6.py#L538)、[execute_delegated_action_v6.py:570](../execute_delegated_action_v6.py#L570)、[H 方法记录](../test-evidence/Re29/oH/a4_raw_task_20261108_v1/METHOD_RECORD_V1.json)
2. **上一轮 B2 已关闭。** 当前校验复审清单中的执行驱动、动作请求、计划、批准模板四项。计划按其实际 SHA 加载，模板同一份字节先比较后解析。120→240 s 的有效计划变体、批准文本改动和缺少对应清单项的拒绝用例均通过，拒绝发生在 gate 前。 [execute_delegated_action_v6.py:217](../execute_delegated_action_v6.py#L217)、[execute_delegated_action_v6.py:364](../execute_delegated_action_v6.py#L364)、[execute_delegated_action_v6.py:447](../execute_delegated_action_v6.py#L447)
3. **同意将提权上下文记为操作者声明。** 在合作操作者的威胁模型下，脚本无法自行观测沙箱，这一限制已经如实披露。驱动也已停止自行调用 rasdial。声明可作为门禁的人工依据，但证据还须确立实际调用的新鲜度、原始输出和目录边界，见本轮 B1、B2。另有一项由用户裁定的调用范围差异。既有方法的原话是单独对命令 `rasdial` 申请提权，v6 的提权对象是带本地写入的 Python 脚本。按原文字面执行，应单独提权无参数 `rasdial`，再从该次调用留存方法证据。若用户接受受限的单用途脚本作为等价调用，应明确记录这一选择。无需为此增加沙箱探测。 [既有 VPN 方法](../../POST_20261103_D0B08_LOCAL_PREP_V1/D0B08_VPN_CHECK_METHOD_USER_VERBATIM_V2.md)、[VPN 工具](../vpn_check_v1.py)
4. **修复说明所列测试均有对应项。** 逐项核对了 32 个 gate 故障、close 前中断及三次耗尽、读不到 policy、计划和模板漂移、VPN 生产者七例与消费者七种拒绝、VPN 和 probe 新鲜度、原有 verdict 形式与回归，以及干跑 A–H。消费者的 disconnected 和未声明提权用例因生产者未生成 evidence 而在开门前拒绝。已有测试未覆盖上述原始记录与证据的矛盾，也未覆盖标签作为路径的情形。 [修复说明](../BINDINGS_V5/BINDING_REVIEW5_FIXES.md)、[122 项结果](../BINDINGS_V5/EXECUTOR_V6_TEST_RESULT.json.txt)、[A–H 结果](../BINDINGS_V5/DRY_WALK_EXECUTOR_V6_RESULT.json.txt)

## NON-BLOCKING

- 本轮干跑 H 的方法记录为 `interrupted=false`，同时 `deferred_during_close_preparation` 含 `KeyboardInterrupt`，而调用实际重新抛出了该中断。顶层标志可统一反映这一情况。现有记录已经保留中断细节，`wrapper_success=false`、已关闭门禁和已登记的 launch 均一致，原件可以离线解释。 [execute_delegated_action_v6.py:428](../execute_delegated_action_v6.py#L428)、[execute_delegated_action_v6.py:619](../execute_delegated_action_v6.py#L619)、[H 方法记录](../test-evidence/Re29/oH/a4_raw_task_20261108_v1/METHOD_RECORD_V1.json)
- 两个计划与 V3/V4 逐字节相同。Phase 2.5 核对保留 D0/V0 角色、对 V0 真值计算 ADE、raw 的 19,200 步、seed 1001、lr 0.0003、q full、fp32，以及 7,168 MiB cap 和 9,216 MiB 启动门槛。上传仍为 120 s / 2 MiB，raw 仍为 36,000 s / 44 MiB 输出 / 60 MiB 回传。此前可选失败证据标签 N1、N2 仍可按已登记规则离线重判。 [上传计划](../BINDINGS_V5/UPLOAD_FINAL.json)、[raw 计划](../BINDINGS_V5/RAW_LAUNCH_FINAL.json)、[trainer](../DEPLOY_DRAFTS_V5/bundle/formal_s6_train_v5.py#L131)、[评估器](../DEPLOY_DRAFTS_V5/bundle/formal_s6_train_v2.py#L37)

## 实际重跑

- 指定 Windows Python 3.9 `-B test_execute_delegated_action_v6.py`，122/122，exit 0，目录 `test-evidence/Sa55`。
- 指定 Windows Python 3.9 `-B dry_walk_executor_v6.py`，A–H 全部通过，exit 0，目录 `test-evidence/Re29`。真实 gate 只写 policy 副本。rasdial 和 SSH Popen 均注入。
- Windows Python `-I -B` 从 stdin 运行只读内存探针，复现本轮 B1、B2。未运行网络命令或真实 rasdial，未连接服务器。live policy、预注册、合同和清单文件的 SHA 在复审后仍匹配。持久写入仅为本回执和测试自动生成的证据目录。
