# 补充 01：两条审查方补充已由负责人确认（2026-11-29 23:17）

级别 1 - 写错的代价是执行方或后续放行按一条未确认的规则行事；恢复途径是本补充逐字照录负责人原话。
Action: none
写于 2026-11-29 23:18，CL417 审查会话，skills 发布 `T5\cl635_skills_release_active`。补充（不取代）裁定记录 [C01] 与走查补充 01b [C02]。

## 负责人原话（23:17，逐字）

> 两条补充都确认：每臂 F3 的访问日志条目加那行披露；合成的 cache 元数据副本保留真实的 `npz_sha256`，只改场景摘要。11-13 那条是我引错了，以你核对的 CL149 派发为准。A 部分报告等执行方下一次交付时一并把关。

## 自此移入“已裁定”

1. 每臂 F3 的访问日志条目（A2）加一行披露：A1 在 matched 40 条录制上读了 dev 场景，只取 sdc_id、ego type 与 state.valid[0:51]；其信息与 CL149 A1 相同，不另计访问（走查补充 01b 第 2 节第 2 条 [C02]）。
2. 合成的 cache 元数据副本保留真实的 `npz_sha256`，只改场景摘要。已核：执行方现行的 `b7_prepare.py` 只改元数据里的 `scene_sha256` 并重算元数据摘要，数组文件以硬链接指向真实 cache，索引行其余栏原样保留 [C03]，与此条一致，无需另行通知。
3. 场景读取口径的出处是 CL149 派发，不是 11-13 的时间戳裁定。

```claims
C01 | sha | T5\cl770_cl417_eval_implementation\RULING_CL770_B7_SYNTHETIC_SCENES_20261129.md | 988d2ed576ad70705ecb448ceeee7db0a7bd01fd0faf754b38bf03044228bc1e
C02 | sha | T5\cl768_cl417_eval_prelaunch\WALK_CL417_EVAL_20261129_ADDENDUM_01b.md | d28be6f38274607369a81e5cf83368f1daf6511b389abb61c0ea99f2ef31c352
C03 | line | T5\cl770_cl417_eval_implementation\cl770_resume_01\b_eval\b7_prepare.py | 115 | contains "write_once(staged / meta_path, dict(meta, scene_sha256=scene_sha))"
```
