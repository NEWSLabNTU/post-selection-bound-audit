# 读取一全量执行请求草案（不可执行）

合同 SF-OBS-BOUNDARY-20261026-v1。状态：DRAFT / NOT_AUTHORIZED。

**reader时间上限：等试跑实测后填写。** 当前spec/plan以JSON null保存；真实gate load_plan会拒绝非具体预算，不能init或open本草案。未来按试跑实测另存新版本、重新固定spec/plan/请求SHA，经用户单独批准；不直接修改本草案的固定字节。

| 角色 | 父日志 | 分片 | 已存帧数元数据 |
|---|---:|---:|---:|
| D0 | 174 | 1427 | 6,205,165 |
| V0 | 133 | 1446 | 7,968,305 |
| A | 45 | 422 | 1,769,141 |
| 合计 | 352 | 3295 | 15,942,611 |

完整path/size/mtime名单为 `BUNDLES_V3/full_draft_spec.json`，SHA `e5efdbd9d269f4b56b6dcb0b5dc51ed80eb1ce5d9936f9332a125982b1530982`。父日志与stat来源均为本地已存证据，不含B。

upload plan：`BUNDLES_V3/full_draft_upload_plan.json`，SHA `143d72966dadcff80f84410aea405841b3a8e9b6ba9503b1a071070ddc6acb65`，拟用entry `k_read1_fup`。

read plan：`BUNDLES_V3/full_draft_read_plan.json`，SHA `c3519e8d2cf289c71b8cf6354049f945f0cf0063a84e94f3ac643961f0bcd1e0`，拟用entry `k_read1_fur`。

拟用自己的新子目录：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_read1_20261102_full_draft_v1`。根目录已存在时upload失败，不清理或重用；未来如改scope/预算/目录，以新的固定版本为准。

执行链、10文件上传白名单及逐个SHA回读、数据库只读根、D0/V0 D2及全角色D4边界、A不读pose timestamp、CUDA空值、原负载阈值与1800秒/30秒/连续两次等待规则、evidence v1五项固定T8 JSON、逐动作init/open/close/record-result、只对runner require_escalated和方法记录，均与 `READ1_SANITY_EXECUTION_REQUEST_V1.md` 相同。

报告128 MiB、SSH stdout180 MiB、SSH stderr1 MiB、payload2 MiB的双端上限同样适用；本地回传后核SHA/大小。每服务器动作分别记录本地和服务器起止；不可得时明确不可得。exit3独立登记MISSING_POSE_REQUIRES_USER并询问用户，不重试；失败无重试、清理或自动重连。

试跑后必须补齐：测得的每片/每帧速率、冷暖缓存/T8争用说明、全量推算与保守余量、明确秒数（≤21600）、实际clock record SHA与offset、local/server expiry、覆盖整个动作的共存hold/下一动作窗口、Claude执行链交付复审SHA、用户逐动作批准。该草案本身不授权服务器写入或真实读取。
