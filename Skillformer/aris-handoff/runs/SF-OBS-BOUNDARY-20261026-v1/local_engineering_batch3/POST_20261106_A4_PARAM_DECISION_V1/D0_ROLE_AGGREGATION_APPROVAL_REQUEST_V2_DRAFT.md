# D0 角色汇总批准文本 v2（交 Claude 复审）

合同 `SF-OBS-BOUNDARY-20261026-v1`。**DRAFT，等待复审和用户单独批准。** 这是 A4 准备路径的首个拟议服务器动作，仅限 D0 角色汇总。动作 `aggregate`，条目 `a4_roles_d0_20261106_v1`，ATTEMPT1。

## 精确绑定与范围

| 项目 | SHA-256 |
|---|---|
| [G3 v2 D0 plan 草案](../POST_20261106_A4_GAPS_V1/G3_B1_DRAFTS_V2/AGGREGATE_D0_PLAN_V2_DRAFT.json) | `e753d4344fa8b12de4981bb4ef7fee580f140773f395f6fd769fbdbf142b3458` |
| [D0 finalizer request](../POST_20261106_A4_GAPS_V1/AGGREGATE_DRAFT_V1/D0/FINALIZER_REQUEST_V2_DRAFT.json) | `ea59c19d7631c36c0f169084670e3134eac317c4c586c7e4d6dbe2e8898886eb` |
| [530 个固定元数据文件的 XZ 包](../POST_20261106_A4_GAPS_V1/AGGREGATE_DRAFT_V1/D0/PROJECTED_ROLE_METADATA_V1.json.xz) | `a21ed5d02f6b3e9f5d99489e40b67e78a6df42fb8b770935ae3c5d58a15cd656` |
| [未填写的独立审批模板](PARAM_BOUND_DRAFTS_V2/D0_AGGREGATION_APPROVAL_TEMPLATE_V2.json) | `d5ef679aa849d847e09bb04c39a7447c22920332968f2fc0e4babcfc8e7a20df` |
| [gate v2](../POST_20261106_A4_GAPS_V1/a4_action_gate_v2.py) | `06a585a6535d046b0bcba7bd6f6302e5eb50c45b8a0d79a0d720b90e47849673` |
| [runner v2](../POST_20261106_A4_GAPS_V1/a4_action_runner_v2.py) | `1de1390bd1e63b60dc168234465bbaaa15d605db9e4079f642cef6b4d3e61a37` |

仅在本线唯一新根 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/a4_roles_d0_20261106_v1` 写入打包的元数据、结果及诊断，汇总到该根下 `D0/`。用本线 `sf_server_cu128` 和原 finalizer v2。仅核固定 D0 源文件身份，按原 gate 读取 D0 父 manifest 和排除元数据，在同一文件系统建立硬链接。174 个父日志，60,830 条。数组内容不打开或复制。V0、A、B、GPU、A4、其他主线路径均在该动作范围外。

原 D0 rev348 SHA 为 `0ee4375a2c558d342661c51d4eed5304ae8c4798f16e90a374cfd184eecddfe2`。服务器 finalizer 验证的是 Linux 路径投影链。投影改写元数据路径并逐版本重算 SHA，终态回执证据字节照原件携带。用户审批须覆盖该投影信任链。[投影索引和空间估算](../POST_20261106_A4_GAPS_V1/AGGREGATE_DRAFT_V1/D0/PROJECTION_INDEX_AND_STORAGE_V1.json)列出原 SHA 和投影 SHA 对照。预计 2,958 个新硬链接目录项，约 892 个新 inode 和 33,509,376 B 新增块空间。实际余量须在获批范围内确认，预计值不代表已核实服务器容量。

## 仍待填写的批准字段

- D0 汇总 `action_seconds` 和 `return_bytes` 由用户单独确认，填入另存并重算 SHA 的最终 plan。本轮 codec-1 的 8 h、产物及回传限额只用于 codec-1 任务。
- 固定最终 plan、精确请求文档、Claude PASS 回复、用户批准原文。另填新鲜时钟测量和本地/服务器到期时间、静默分钟、占用窗口 ID、唤醒及 K 互斥确认。时钟和静默须覆盖 runner 的实际外层预算。Gate 的静默确认最少 60 分钟。现有 `read2-final-20261105-hold` 保持有效，任何需用户确认的互斥或占用事实照实填写。
- 填如实的另一主线运行状态。false 对应五项 coexistence 字段全 null，true 则绑定固定 SHA 的通用证据。每个动作 open 前依既定方法单独只执行无参数 `rasdial`，证据须含 `NEWSLAB442`。当前模板保留未授权状态。

## 获独立批准后的顺序

精确固定最终 plan 和文件哈希。全锁 init，验真实 VPN 证据后 open。仅对下列 runner 命令另行申请 `require_escalated`，实际命令的绝对路径和哈希必须由最终批准固定。

```powershell
python.exe -I -B <runner_v2绝对路径> --policy <真实policy绝对路径> --plan <最终D0计划绝对路径> --plan-sha256 <最终D0计划SHA>
```

只执行一次，记录双侧起止时间和字节量。返回后先 close，再核对证据、record-result。仅 PASS 时采用实际回传的 D0 inputs/targets 清单和 SHA。与预计字节、finalization receipt、summary 和父日志覆盖逐项核对。失败、超时、异常字节或状态未知，保留现场和 hold 交用户，无自动重试、清理或重连。V0 汇总需另行批准，codec-1 绑定 D0 与 V0 四份实际验收清单后再准备真实批准。

请 Claude 复审本草案的动作隔离、投影可追溯性、固定 SHA、空间估算、待填批准字段和 close-first 验收。请记录模型家族、身份、是否 fresh 及 PASS/BLOCK。此次交付仅供本地复审。
