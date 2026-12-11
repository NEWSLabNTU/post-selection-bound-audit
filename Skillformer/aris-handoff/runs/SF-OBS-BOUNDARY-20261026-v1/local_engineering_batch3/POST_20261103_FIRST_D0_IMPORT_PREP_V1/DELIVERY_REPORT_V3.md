# 首个历史 D0 导入准备 V3 修复报告

fresh Codex same-family provisional 审查指出 V2 仍选择已经过时的 WK=true 分支。用户随后确认 WK 于 2026-11-04 05:00 结束。本轮只更新本地状态与请求封面：新增用户确认原文、`CURRENT_BRANCH_SELECTED_V3.json` 和请求 V3；选择 `running=false`，五项共存字段全部为 `null`。

旧 V1/V2、true/false 两份未授权模板、原 gate/runner/V5 请求及全部历史证据保留原字节。本轮不改代码。false 模板仍为 `NOT_REVIEWED`，执行批准、review SHA、hold/VPN/awake 和窗口均未填，因此真实 gate 继续 fail-closed。

旧 WK=true 分支缺少服务器起止时钟证据的问题不被删除，而是标为只对旧共存分支适用；当前 false 分支不引用 WK 决定或回复。首个 D0 回执仍未生成、验收或导入，读取二 catalog 缺口不变。

本轮未连接服务器、未读取真实数据/数组/DB/地图、未使用 GPU、未修改真实 policy、未 init/open 或导入回执。
