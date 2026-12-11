# Claude cross-model 重审请求：首个 D0 元数据入口 M1/M2 修复 v3

合同：`SF-OBS-BOUNDARY-20261026-v1`  
实现者：Codex  
期望审查者：Claude；请记录具体模型、Anthropic/Claude 家族、相对 Codex 为 cross-family，以及会话是否 fresh。

## 1. 止损与范围

上一轮总回复 SHA-256 `555ffccf1c2d9d058a6d56ada02f1fd383e093fdad7d37f937c37948ca9d1048` 判 BLOCK，blocking 仅 M1、M2。用户批准元数据入口只修这一轮；若本轮仍有 blocking，必须停止并回问用户，不得开启下一轮。

批量工具已经由单独的范围回复 `56a0838d63b53130b64f4901d35c6956c2373b16441757368dad1968fe136827` 判 PASS。本请求不得重新阻断或扩大到批量工具；A0B01 另行有限复审。

## 2. 固定输入

- 本地修复报告：`FIRST_D0_METADATA_FIX_V3_LOCAL_REPORT.md`，SHA-256 `8ae23b35bfddd2f030803df322cfb393f88e2e1bdd46d48bf4e13a70fd4ed08e`；
- 输入 manifest：`REVIEW_INPUT_MANIFEST_V3.json`，SHA-256 `1a9cd8055d5beea67fbc8f772574ebfac255f92e45a968ce25610bc116d5fa59`；
- manifest 内四份完整 diff、实现、请求/init 草案和测试证据均须先核对 SHA。

旧 runner v2、请求 v3、init v2 必须保留且不得使用；本轮没有修改批量工具。

## 3. M1 必审

请确认：

1. runner v3 与 gate v2 的 package、request、record root、record 和 entry 完全一致；init v3 固定的是新 gate/runner/request SHA；
2. 测试没有替换或补丁修改 gate/runner 的 `RECORD`；
3. 真实 gate init/open → 真实 runner（只替换最终 SSH `Popen`）→ 真实 gate close `execution-started=yes` → record-result PASS 的链路使用同一实际记录目录；
4. close 后所有授权开关关闭，record-result 后仍全部上锁；
5. 生产固定记录目录在测试结束后不存在，测试证据被保存在测试包中。

## 4. M2 必审

请确认 runner v3 只把 v2 生成脚本中的唯一 `read_pressure || fail pressure_gate_timeout` 改为独立 `read_pressure`，并且：

- `set -e` 对 `read_pressure_sample` 内字段存在性和格式检查生效；
- 独立调用位于首次 `mkdir`/服务器写入之前；
- 四项阈值、采样间隔、1,800 秒上限、receipt 命令和读取白名单均未变化；
- 字段缺失和 `/proc` 文件缺失两个负例运行的是 runner v3 的真实生成脚本，而非自写门禁替身；二者均非零退出且没有创建工作目录或写出 `STREAM_COMPLETE`。

## 5. 残留和边界

报告已列出 15 个 `sf_bv2_*` 目录；不得删除。请核对本轮没有服务器连接、真实数据读取、数组访问、GPU 或真实 policy 写入。真实 policy 观察值为 `3344ab2e…7adb`，没有初始化元数据条目。

只做本地只读复审和必要的本地合成复现。不得连接服务器、读取 DB/地图/mini/数组/另一主线文件，不得执行请求或修改真实 policy。

## 6. 回复格式

请给出唯一结论 `VERDICT: PASS` 或 `VERDICT: BLOCK`，逐项回答 M1、M2，列出 blocking 与 non-blocking，并记录审查者身份、家族、freshness、实际运行/读取/写入范围。

PASS 只表示这个独立元数据入口可以进入后续初始化/逐项批准准备；不是服务器授权、真实数据验收或科学结论。
