VERDICT: PASS

二级工具 `validate_scaleout_batch_static_v1.py`（SHA `07d24146…0ce8`）没有 blocking，可以用作批次检查。a0b02 和 d0b05 的抽查也通过，这份回复同时作为这两批的复审回复。它不授权任何服务器动作，也不是科学结论。

## 请求的 7 个问题

**1. 固定 batch_sources SHA：成立。** 其他字节的 sources 被拒绝；写对 SHA 但指向别的文件，也被拒绝。

**2. 拒绝历史首个 D0：成立。** 把它加进 batch spec 和 plan，被拒绝。

**3. 真实 cutoff 公式和到期时间：成立。** cutoff 来自 SHA 固定的 driver v13。2,999 秒被拒绝。不带时区的时间被拒绝。

**4. 逐父日志核对 control policy：成立。** 改第 4 个父日志的到期时间，不改 plan 时因 SHA 不符被拒绝，改 plan 重绑后因到期时间不符被拒绝。batch spec 单独写一个更远的到期时间，也被拒绝。

**5. 失败返回非零且不写结果：成立。** 我用真实 CLI 和 `-I -B` 跑了 18 个负例，全部非零，都没有输出文件。输出已存在时不覆盖，相对路径被拒绝。

**6. 测试走真实入口：成立。** 我重跑了真实 a0b02 和 d0b05，都 exit 0。

**7. 错误放行路径：** 没有发现能让错误批次通过的路径。这个工具和 `validate_scaleout_bundle_v2` 配套才完整，两者要一起跑。

## 两批抽查

| 项 | a0b02 | d0b05 |
|---|---|---|
| 核对器 v2 | STRICT PASS，22 个，revision 46 | STRICT PASS，28 个，revision 48 |
| 选择 | 全部 22 个剩余 A | 排除历史首个 D0 后字典序最前 28 个 |
| role 和 targets | A，`targets=false` | D0，`targets=true` |
| 脚本 | 441,726 B | 660,389 B |
| 最长证据路径 | 232 字符 | 232 字符 |
| cutoff | 17:55 | 17:55 |
| 到期时间 | 18:50，全部 control policy 一致 | 同左 |
| CUDA | 每个恰好一次且为空 | 同左 |
| init 草案绑定 | 全部相符 | 全部相符 |
| 边界测试结果 | PASS | PASS |

工具都是 receipt v4、supervisor v10、extractor v5。时钟记录相同，19:56 到期，晚于最晚结束时间 18:45。真实 policy 是 `2d335dc6…eaf4`，没有打开的条目，也还没有这两批的条目。a0b01 已是 PASS。

这两批我没有另外走到 SSH 边界。同一套工具、同样路径长度，我已经走过 A 22 个和 D0 44 个的规模，这次是复核 Codex 的结果文件。

## Non-blocking（只记清单）

1. **非对象 JSON 时是未捕获异常。** batch spec 或 plan 是列表时，exit 1 并打印 traceback，不是 `REFUSED`。仍然是非零且不写结果。
2. **余量没有计入时钟偏移。** extractor 用服务器时钟判断到期。现在服务器慢 241 秒，方向是安全的。如果以后偏移变成正值，3,000 秒的余量要加上它。
3. **d0b05 请求第 3 节对部分完成的说法不准。** validator v4 继承了 `PARTIAL_CUTOFF` 模式，可以验收干净的 cutoff 前缀，只是 gate 不能登记 PASS。如果发生，就用这个模式验收并报告。
4. **规划值偏保守。** 请求写 d0b05 约 2 小时 05 分，按 a0b01 的实际比例，大概 75–100 分钟。
5. **本包目录有 `__pycache__`。** 不影响结果。

## 未验证

所有真实服务器行为。

## 审查者、运行内容和读取范围

**身份：** Claude Opus 5.5（`claude-opus-5-5`），Anthropic，Claude 家族。作者是 Codex，属于 cross-family。

**会话不是 fresh。** 这个工具的三项检查和两批的构成都是本会话提出的。

**实际运行（Windows Python 3.9 `-I -B`）：** 工具的真实 CLI，用在真实 spec 和我改坏的副本上；真实核对器 v2。副本和输出都在我的 scratchpad 里。

**写入：** 除这份回复外，没有写项目文件。

**读取：** 三个 manifest 列出的文件、两批的 bundle 控制文件、A 和 D0 账本、真实 policy。

**没有做：** 没有连接服务器，没有读 DB、地图、mini、数值数组、排除文件或另一主线文件，没有用 GPU，没有改 policy，没有打印 SSH 选项或密钥路径。
