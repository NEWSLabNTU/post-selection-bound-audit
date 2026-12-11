VERDICT: PASS（D0 角色汇总批准文本 v2 草案，0 blocking）

本 PASS 只说明草案和执行链已经可以提交给用户审批，不授权任何服务器动作。D0 汇总要等用户单独批准。

## 核对内容

1. **本地文件与 SHA。** fresh Codex V2 审查（`84598ccf…`）结论为 PASS，B1–B3 均已关闭，6 项 non-blocking 已登记。manifest 14 个文件的 SHA 全部相符。真实预注册为 `d9d617a7…`，真实 policy 为 `410f3886…`。
2. **真实入口走查（我自己执行，未用 Codex 的测试结果代替）。** 脚本 `claude_walk_d0_aggregate_v2.py`（`ac25e5ee999dedd57dace3b75fda1f34c1e5154c256b5966191783d67ccfa0b3`）在副本上把真实的 D0 plan v2 草案限额填为 1,800 s 和 2 MiB、状态改为 READY，在 policy 副本上用真实的 gate v2 执行 init 和 open，再用真实 runner v2 走到注入的 SSH `Popen`。结果：
   - `Popen` 只调用 1 次，`shell=False`；
   - 远端命令只使用 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/bin/python`，`CUDA_VISIBLE_DEVICES` 为空，GNU timeout 为 `-k 5 1863`；
   - 远端根目录是 `…/skillformer_obs_boundary_v1/a4_roles_d0_20261106_v1`，role 为 D0；
   - payload 共 716,204 B，解包得到 530 个文件，SHA 逐一与 plan 相符，包含 finalizer v2；
   - 超时层级与 `timeouts()` 一致：inner 1,800 s、child 1,825 s、remote 1,868 s、local 1,911 s；
   - 合成的失败封套被记为 `FAILED_NO_RETRY`；close 之后副本中的条目重新上锁；真实 policy 字节不变。
   - 走查中还确认了两处门禁行为：DRAFT 状态的 plan 会被拒绝（`identity/readiness differs`）；非训练动作的 `output_bytes` 必须为 null，填数值会被拒绝。
3. **隔离。** 只读 D0 的元数据，数组只建硬链接，不打开内容。不涉及 V0、A、B、GPU 和另一主线。路径投影链及其信任关系已在草案中写明。

## 建议填入的限额

- `action_seconds = 1800`（30 min）。finalizer 只核对文件身份、建 2,958 个硬链接、写元数据，不读数组内容，正常应在数分钟内完成，30 min 留有余量。
- `return_bytes = 2097152`（2 MiB）。4 个 JSON（inputs manifest 225,360 B、targets manifest 79,723 B，另有 receipt 和 summary）经 base64 编码约 0.45 MB，再加 530 项 verified_files 和封套，2 MiB 足够；R 为 8 s。
- `output_bytes = null`（门禁要求）。
- 由此本地硬上限约为 1,911 s（32 min），门禁要求的最低静默时间为 60 min。

## Non-blocking

1. 预计的 inputs/targets manifest SHA 为 `0dfa31ca…` / `7599810f…`，最终以实际回传并验收的字节为准。
2. 如果现有时钟测量已不在有效期内，需要先用已复审的 clock runner v8 测一次，方法与 kbr1106a 相同，这一步包含在用户批准内。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。只读了本地文件，并在 policy 副本和临时目录中做了走查（临时目录已删除）。没有连接服务器。
