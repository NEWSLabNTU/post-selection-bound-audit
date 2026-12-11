# 补充 02：披露行的措辞更正（审查方的错），以及访问日志补记已写

级别 1 - 写错的代价是两臂 F3 的日志披露少写一次场景读取；恢复途径是本更正在任何放行之前写成，只让披露更完整，不放宽任何规则。
Action: none
写于 2026-11-29 23:20，CL417 审查会话，skills 发布 `T5\cl635_skills_release_active`。补充（不取代）补充 01 [C01]。

## 审查方的错

补充 01 第 1 条（负责人 23:17 确认的那行披露）写的是“A1 在 matched 40 条录制上读了 dev 场景”。`cl149_gate.py` 的主函数在分模式之前就调用组装步骤（第 252–253 行 [C02]），所以 A2 门运行本身也会再读一次同样的场景。原措辞漏了 A2。

## 更正后的披露行（只更完整，不改含义与访问次数）

“本条门运行与其 A1 预演各在组装步骤读了 matched 40 条录制的 dev 场景，只取 sdc_id、ego type 与 state.valid[0:51]；其信息与 CL149 A1 相同，不另计访问。”

## 已执行

负责人 23:19 同意后，访问日志末尾已追加对第 1、7、19 条的补记，未改任何旧条目：追加前全文摘要 017709bb…，追加后前 97,707 字节的摘要仍为 017709bb…（逐字节未变），追加后全文 adbfde19… [C03]。

```claims
C01 | sha | T5\cl770_cl417_eval_implementation\RULING_CL770_B7_SYNTHETIC_SCENES_20261129_ADDENDUM_01.md | c3be3ac4c8d8af28533a688fdfc4fb566d2278690291c3929eed2c8ee685dcf2
C02 | line | T5\cl149_seed2_usability_gate\cl149_gate.py | 252 | contains "asm = assemble(read_window_list(a.window_list, a.window_list_sha256)"
C03 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 14 | contains "Development truth access log"
```
