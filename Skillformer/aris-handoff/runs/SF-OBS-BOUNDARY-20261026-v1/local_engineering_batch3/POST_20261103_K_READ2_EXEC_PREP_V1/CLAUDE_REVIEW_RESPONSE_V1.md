VERDICT: PASS（读取二执行链交付复审，无 blocking）

这个 PASS 只针对工具交付，不授权读取二的 upload/read 或任何服务器动作。真实 catalog 和预算还没有，请求仍是草案。

## 核对

1. **复跑：** `run_tests_v1.ps1 -EvidenceDirectory test-evidence/KR2_CLAUDE_A1` 结果 PASS，31 个事件，exit 0，SUMMARY `32825395…`。
2. **门禁保持：** 对照读取一 v4 逐行看 diff：
   - gate 只改了 schema 名和互斥前缀（现在同时覆盖 `k_read1_`/`k_read2_`），数组读取和排除文件读取的授权开关只在 read 时打开；验收改为调用本地 pipeline，`write=False` 重算后与记录逐字节比对。
   - common 的 `load_plan` 换成了读取二专用版本，其余审批事实、时钟和共存校验沿用原样。
   - remote 只新增了 gzip 包解码（编码后 2 MiB、解压后 32 MiB 两道上限，逐文件 SHA、文件名白名单），worker exit 必须为 0。负载门禁的阈值没有改。
3. **真实回执格式（真实的下一步输入）：** 本地全部已验收回执我都逐个读过：D0 173 个、V0 13 个、A 45 个，共 231 个。
   - schema 全部是 `skillformer_parent_engineering_receipt_v2`，状态都是 ENGINEERING_ACCEPTED，都带 `numeric_artifacts` 和 `exclusions`。
   - manifest 都位于 `<role_dir>/inputs_manifest.json`，role_dir 以 `/formal_output/<role>` 结尾，没有两个父日志共用同一个 role_dir；12 个数组的文件名集合全部相同。
   - 全部 role_dir 都在 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/` 下，没有落在 `runtime` 或 `data/h5` 下。
   - 来源批次包括早期的 calib01–08、d0b03–d0b09、a0b01/a0b02 和 v0b01，格式没有差异。
4. **payload 实测：** 用这 231 份真实回执按 remote 的格式打包，JSON 3.93 MB，gzip 后 723 KB，base64 后 964 KB。按比例外推到 352 份约 1.47 MB，低于 2 MiB。
5. **范围与语义：** 请求草案要求包含全部 307 个 D0/V0（含历史首个 D0）以及快照时全部已验收的 A，没有就停止；A 只做计数，标为 input-only，不进入比较；比较结果即使为 0 也标 `COMPARISON_REQUIRES_USER`，不自行判断是否重要，也不冻结 K。这些都和 K 决定 V2 一致。

## Non-blocking（只登记）

1. **前置任务：** 历史首个 D0（`2021.05.14.00.01.18_veh-30`）的回执还没有导入，D0 账本里它仍是 `NOT_STARTED`。在它导入并验收之前，读取二生成不了生产 plan。导入它要单独做一次服务器只读回执动作（T8 已结束，按 `running=false` 申请），应该在 V0 提取期间找空档完成。
2. **worker 的生产分支没有被测试执行：** 测试都走 `--local-synthetic-test`，以下检查只在生产模式下生效：回执必须位于自己的 root、role_dir 必须在 WORK 下、D2 必须是固定路径且 SHA 为 `c567cc90…`。我已经用真实回执在本地核对过 role_dir 条件。建议真实 catalog 准备时，在本地对真实回执先跑一遍这几项生产范围检查，再上传。
3. **payload 余量：** 外推值约为上限的 70%。生成真实 bundle 时要实测。如果超限，只能 fail-closed，不能自动拆包，届时需要用户决定怎么处理。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。只读了本地回执、源码和 diff，并在新目录复跑了测试；没有连接服务器，没有读真实数组或排除文件，没有改真实 policy，也没有 init 任何条目。
