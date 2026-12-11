# Claude cross-model review request — v0b06 acceptance validator v5

请以 Claude cross-model reviewer 身份做一轮只读复审，返回 `PASS` 或 `BLOCK`（blocking 项逐条编号），并写明审查者身份、模型家族和会话是否 fresh。

## 固定材料

- review manifest：`V0B06_ACCEPTANCE_V5_REVIEW_MANIFEST_V1.json`
- manifest SHA-256：`f426ca11185b187dd5b0209626d6474dc81108bb91931d6f7fde0f7853dddc30`
- validator v5 SHA-256：`78076c4ec391a27338eb5e53821c723f2bc5031a02f8161d93946438328eda07`
- real v0b06 local result SHA-256：`948f79eb1d67d2b7f3af209f338450a17032509b5992622be14ef8a1352aaefd`

## 审查范围

1. v5 是否精确固定 validator v4 SHA `7e077fd39738b254d1d5f929537e62d5fdd57d1b560c32c2566ce2a2d7e8d067`，并只版本化角色感知 rchar 公式检查：D0/A 不变，V0 为 `ceil(old_complete_formula * 11 / 10)`；其余 v4 检查是否仍实际执行。
2. acceptance spec 使用 receipt v4 只读解析 receipt v6 的兼容 payload 是否诚实、fail-closed；receipt v6 保留 legacy v4 provenance 字段、而固定公式 v5 校验角色感知 supervisor 结果的披露是否充分。不要把兼容性推断当作科学结论。
3. 真实 v0b06 正例是否确实覆盖 52/52、账本前后链、运行顺序、records+exclusions=extractor grid、资源比例、control-upload 与回执；是否没有打开数值数组、运行 loader 或连接服务器。
4. 负例是否覆盖篡改 rchar 限额和非法 role，并确认失败返回非零/拒绝；短临时目录修复是否只解决 Windows 测试路径长度，不改变验收语义。
5. 两次 validator v4 拒绝是否如实保留：receipt 工具 API 不一致、旧 v4 rchar 公式不兼容；是否没有覆写旧工具或真实证据。
6. 报告是否足以支持“本地工程验收通过、待 cross-model 复审”，但不支持科学结论、loader、下一批、正式 record-result 或 hold 释放。

## 复审后的门禁

- 只有 `PASS` 且 0 blocking，才可由 Codex 使用 gate v10 对 `scaleout_batch_v0b06` 的 batch-extract 执行一次 `record-result PASS`，确认所有开关仍关闭，再释放 `v0b06v-hold`。
- `BLOCK` 时不得登记或释放；按第2级规则最多直接修一轮并交回 Claude，仍 BLOCK 则停下问用户。
- 本请求不授权任何服务器连接、真实数据读取、数组读取、loader、GPU、下一批或训练。
