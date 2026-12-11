# K 读取工具：B1/B2 唯一修复轮交付

日期：2026-11-02。合同：`SF-OBS-BOUNDARY-20261026-v1`。

Claude 原回复 SHA-256 已核对为 `9c9d57ff0989a2c3375ea7738fe0be85fadf8ca2c15c57db7548d52c275863d8`，与用户提供值一致。原审查者 Claude Opus 5.5（`claude-opus-5-5`）、Anthropic / Claude，cross-family，会话非 fresh；原结论 BLOCK，2 blocking。本轮只实现 B1、B2；Claude 修复后重审尚未完成，不能把本地测试通过登记成 Claude PASS。

## B1：编译上限覆盖范围

新增 `formal_k_db_metadata_read_v2.py`，其余算法继承旧版：

| 参数 | 旧编译上限 | 新编译上限 |
|---|---:|---:|
| max_db_files | 2048 | 4096 |
| max_timeline_rows | 5,000,000 | 20,000,000 |
| max_seconds | 600 | 21,600（6 小时） |

动作 spec 使用新 schema `skillformer_k_db_metadata_read_action_v2`；报告 schema 保持 v1 以便现有 D1 适配器继续消费。每次动作的实际时间和其它上限仍必须写在单独批准请求内；编译上限本身不授权运行。

新增真实 CLI 入口容量测试：按 45 A / 174 D0 / 133 V0，共 352 父日志，以及 422 / 1427 / 1446，共 3295 分片的实际范围尺寸生成完整 canonical spec。采用合成父日志名、路径、size/mtime，不读真实 parents CSV 或 stat report。设置 4096 分片、2000 万行、21600 秒，入口成功通过 limit、parent 和 file-count 检查，之后在首个合成不存在 DB 路径的 `lstat` 按预期 exit 2。测试同时核对 stderr 含首个分片路径，并排除 limit/scope 报错。这只证明容量门禁装得下，不声称真实元数据身份已验证。

**真实运行必须遵循 SANITY_FIRST：先另行批准少量父日志试跑测速，按实测每分片/每帧耗时和资源占用估算全量时限，再申请全量的实际时间上限。当前没有测速数据，21600 秒只是编译上限，不能声称足够完成全量。**

## B2：LIDAR_PROXY 的真实 anchor 来源

新增 `formal_lidar_proxy_build_v1.py`，输入均为绝对路径与 SHA 绑定：

- timeline certificate；
- D2 元数据报告；
- 生成 certificate 的原始 action spec；
- 原始 action 绑定的固定 timeline 与 filter v4；
- 固定 SHA 的 certificate v1 工具和 assembler v1。

certificate v1 仅保存逐父网格与判定的 SHA，不保存逐行 eligibility/reason，无法只靠哈希反推出判定。因此构建器复用固定 SHA 的 certificate 工具，重新鉴别原 action 和固定 timeline，再调用固定 filter v4 重算；重算 certificate 必须与输入 certificate 逐字节一致。随后再次从同一固定 timeline 生成每网格的 eligibility/reason，并核对其 `lidar_decision_sha256`。这是连接已有判定的工程步骤，不改过滤规则。

D2 复用固定 SHA 的既有 D1 适配器鉴别函数：核对报告文件 SHA、canonical 格式、schema、status、合同、角色/父日志 scope、来源标志及网格唯一性。构建器逐父要求 D2 网格集合精确等于 certificate 网格；实际 anchor 从 D2 原样复制，允许合法 null，不假定 anchor 等于理想 grid。

输出仍用 normalized source v1 行 schema，新增来源模式 `D2_AUTHENTICATED_METADATA_LIDAR_PROXY_V1`，诚实标记：`server_file_read=true`（上游 D2 来源）、`array_read=false`、`exclusion_file_read=false`。构建器本身只读本地已存证元数据和工具源码，不打开 DB/数组/排除文件。

新增 `formal_anchor_inventory_assemble_v3.py`：只允许 LIDAR_PROXY 使用这一来源模式，要求相应 true/false 标志；D1 adapter 的来源模式仍只限 FULL_TIME_RULE。逐行字段、网格覆盖和 lidar 判定 SHA 仍委托固定 SHA 的 assembler v1 原校验执行。旧 bridge v2 保留。

## 合成真实入口验证

执行新增 `run_synthetic_tests_v2.ps1`，exit 0，9/9 PASS。完整捕获见 `SYNTHETIC_TEST_OUTPUT_V2.txt`。

正例现在完整运行：合成 SQLite → 读取一 v2（D2/D4）→ proxy 构建器和既有 D1 适配器 → bridge v3 两次组装 → 既有 comparator v2。certificate 也由真实 certificate CLI 从合成 timeline 生成。两侧 normalized source 不再手写。NPY、manifest 和排除 JSON 继续采用真实 store v5 与 boundary canonical 写法。

比较结果为两个父日志各一项 reason 差异（固定 lidar 原因与完整规则排除原因不同），anchor 无差异，逐父两侧各有两行；差异全部保留，不作自动容忍。

新增故障注入：

- 修改 D2 一条 grid 时间并重新计算报告 pin，真实 proxy CLI 因 `D2 and certificate grids differ` exit 2；
- 把真实 proxy 工具产出的 source 改为 FULL_TIME_RULE，真实 bridge CLI 因来源/规则不符 exit 2。

原有 DB mtime、receipt SHA、D1 未覆盖网格、D1 provenance 冒用 proxy、A 仅 D4 和 D4 非零 exit 3 测试均保留并通过。

开发中容量测试最初因合成父日志未按字符串排序而触发 parent scope 校验；仅修正新增测试的排序，最终脚本通过。此处记录测试开发故障，不涉及真实动作重试。

## 历史保留和范围

已复核旧读取器 v1、D1 adapter v1、bridge v2、测试 v1 的 SHA 仍与旧交付 manifest 一致。合同、预注册、K/过滤/统计方法、tracker、AMENDMENT、policy 和另一主线文件均未修改。没有连接服务器、读取真实 DB/数组/排除文件/地图/mini，未用 GPU，未运行 K、A4 或训练。

Claude non-blocking 1–5（尚无 runner/gate、anchor 候选歧义、硬链接约束、PATH python、一次性输出）只按原回复保留，未进入本轮修复。真实动作 runner/gate/批准请求仍待未来单独处理。

本轮为唯一修复轮。交回 Claude 重审 B1/B2；若重审仍 BLOCK，停止并询问用户，不自动进入下一轮。
