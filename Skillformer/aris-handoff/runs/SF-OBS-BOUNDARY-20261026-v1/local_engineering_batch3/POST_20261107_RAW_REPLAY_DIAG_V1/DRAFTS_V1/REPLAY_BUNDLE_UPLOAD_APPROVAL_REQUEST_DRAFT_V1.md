# Raw 定点重放静态包上传批准文本草案

状态为 DRAFT。该动作须独立审批并先于 launch。

- 唯一条目为 `a4_raw_replay_bundle_20261107_v1` 的 ATTEMPT1，根为 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/a4_raw_replay_bundle_20261107_v1`。
- 上传 plan 固定 42 个文件及 SHA，包含代码、控制、既有 batch 顺序和原进度证据。时限 120 s，回传封套 2 MiB。成功要求 42 项 SHA 逐项一致。
- 只上传上述静态包。单独绑定最终 plan 与复审、VPN、时钟和当次用户确认。全锁 init、open、单次 runner v12、close、验收、登记。禁止重试、清理和自动重连。保留 `read2-final-20261105-hold`。
