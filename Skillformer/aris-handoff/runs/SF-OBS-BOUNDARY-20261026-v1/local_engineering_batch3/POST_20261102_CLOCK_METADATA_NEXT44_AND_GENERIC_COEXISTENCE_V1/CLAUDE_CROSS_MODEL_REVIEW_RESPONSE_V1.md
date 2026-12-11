VERDICT: BLOCK

| 链 | 结论 |
|---|---|
| 批次 gate v10 | PASS |
| 首个 D0 元数据 gate v3 和 runner v4 | PASS |
| 时钟 gate v5、runner v6、preparer v3 | **BLOCK** |

只有时钟这条链有 1 个 blocking：记录路径超过 Windows 的路径长度上限，真实运行时写不了文件。按三级规则，Codex 直接修一轮交回，修完仍 BLOCK 再问用户。

manifest 的 26 个文件 SHA 全部相符。真实 policy 仍是 `e6c2f256…a1f3`，没有初始化新条目。

## BLOCKING

### C1：时钟记录路径超过 260 字符，记录根目录也不存在

- **位置：** `update_scaleout_clock_gate_v5.py:20-23`、`scaleout_clock_runner_v6.py:20-24`、`prepare_reusable_clock_instance_v3.py:17-20`，记录根都是 `POST_20261102_CLOCK_METADATA_NEXT44_AND_GENERIC_COEXISTENCE_V1/REUSABLE_CLOCK_RECORDS_GENERIC_V1`。
- **复现：** 按真实路径算，9 字符 id 的实例目录 246 字符，文件 259–269 字符，`clock_measurement.json` 是 269 字符。本机 `LongPathsEnabled=0`，我实测写 255 字符成功，262 字符失败。所以 runner 在 SSH 之后写记录会失败，或者在建目录时就失败。即便写成功，这个 269 字符的路径还要固定进下一批的 plan，再被 driver 读取和复制。
- **另一个问题：** 这个记录根目录现在不存在，preparer v3 会因为 `RECORDS_BASE.is_dir()` 拒绝。
- **为什么测试没发现：** 测试用环境变量把根目录移到了 `test-evidence` 下的短路径。执行记录里也写了 ATTEMPT2 碰到了路径长度问题，但没有当作工具问题处理。
- **最小修复：** 新版本时钟 gate、runner、preparer 改用一个短的记录根，例如 `local_engineering_batch3/CLOCK_GENERIC_V1/`。按 9 字符 id 算，最长文件约 190 字符。同时建好这个目录，相应更新请求草案。测试必须在真实路径或等长路径上跑，不能挪到短路径。

## NON-BLOCKING（只记清单）

1. **回复 SHA 只校验格式。** 门禁不核对回复文件本身。T7 那次是把 SHA 写死在代码里，现在决定文件由 Codex 按用户原文生成，靠批准原文绑定。建议以后让批准原文必须包含决定文件 SHA，由门禁检查。
2. **测试必须带环境变量才能运行。** 不带时会撞上留下的旧 `LOCAL_TEST_EVIDENCE` 目录并报错（我第一次重跑就碰到了）。执行记录里应写明用法。
3. **T7 路径留在旧版本里。** 新版本已经不收 T7 字段，这是对的。

## 三条链的核对

**批次 gate v10：成立。** 只替换了批准的 schema 和共存校验，状态机、开关集合、静默窗口、结果登记都继承 v9。我在真实长度的 policy 副本上走了真实 gate v10：
- 带旧 T7 字段的批准被拒绝；
- 作业名不一致被拒绝；
- T8 形式的正确批准被接受，active approval 里存的作业名是 T8，审计 schema 是新版。

**首个 D0 元数据：成立。** gate v3 不再强制 `running=false`，改用通用校验；runner v4 在 SSH 前用同一份证据复核。远端脚本、门禁阈值、超时都不变。记录目录 200 字符，最长文件 234 字符，没有路径问题。init v4 草案绑定 gate v3、runner v4、请求 v5，SHA 相符。

**共用校验模块：成立。** 我额外跑了 13 个情况：
- 正确批准、`running=false` 全为 null：接受；
- 原文差 1 个字、作业名不一致、相对路径、`running=true` 却全为 null、`running=false` 却有一项非 null、`running` 是字符串、决定文件多一个键、回复 SHA 格式错、非 UTF-8、批准缺字段：全部拒绝；
- symlink 本机建不了，没有测到。

**测试：** 带上它要的环境变量后，Codex 的测试 12/12 通过。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，Claude 家族。作者是 Codex，属于 cross-family。

**会话不是 fresh。** 通用化的方案是本会话提出的。

**实际运行（Windows Python 3.9 `-I -B`）：**
- Codex 的测试，证据根设在 `test-evidence` 下的临时目录，跑完已删除；
- 我的校验模块负例和 gate v10 真实入口走查，临时目录跑完已删除；
- 本机路径长度实测，放在我的 scratchpad。

**写入：** 除这份回复外，没有写项目文件。

**读取：** manifest 列出的文件和真实 policy，只读。

**没有做：** 没有连接服务器，没有读数据或另一主线文件，没有用 GPU，没有改真实 policy，没有打印 SSH 选项或密钥路径。
