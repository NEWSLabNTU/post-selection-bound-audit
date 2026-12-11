# 241 profile addendum (2026-11-12): upload payload wire; bundle entry a4_dr_bundle2

中文摘要：
- **真实上传失败：** 第 1 项上传在 241 上返回 FAILED_NO_RETRY，远端报错"remote work root or symlink differs"。经核对，241 上 /home/thsxw/skillformer_obs_boundary_v1 没有符号链接，a4_dr_bundle 也不存在；服务器上什么都没写。
- **原因：** 上传走旧版 runner v7 的 make_payload，它读的是自己目录（243）里的 wire 文件，所以发出的代码里工作目录是 243 的 /mnt/disk1/…。241 配置只替换了分离式任务（启动和 readback）的 wire，漏了上传这条路径。之前在 241 上的走查都由测试工具直接放置代码包，没有真正跑过上传。
- **修复：** 241 runner 新增 upload_payload，与 v7 逐字节相同，只是嵌入 241 的 wire（已验证：把 wire 文本换回后两者完全一致）。a4_dr_bundle 在账本里已是 FAILED_NO_RETRY，241 配置改用条目 a4_dr_bundle2，它的槽位是新的。
- **新规格：** BATCH_LIVE3（f58b2f74…f3b7），实时 amended_state 仍为 NEXT_ATTEMPT(qraw1002,1)；本地套件 13/13、7/7。

## Change
- `POST_20261110_SITE241_V1/derive_site241_v1.py`, two new swaps:
  - common v24 `BUNDLE = "a4_dr_bundle2"`;
  - runner v24 uses `upload_payload(config)` (runner v7's `make_payload` text built from this profile's 241 wire) in place of `sync.make_payload(config)`.
- The generated `RERUN_V1_241/a4_action_runner_v24.py` is included.
- Evidence of the failure: `RERUN_V1_241/A4_ACTIONS/a4_dr_bundle/ATTEMPT1/stdout.bin`.
