# A4 codec-1 静态包上传批准草案

**DRAFT，待 Claude 复审与用户独立批准。** 合同 `SF-OBS-BOUNDARY-20261026-v1`。条目 `a4_codec1_bundle_20261106_v1`，`upload`，ATTEMPT1。范围为在本线唯一新根 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/a4_codec1_bundle_20261106_v1` 写入 32 个固定 SHA 的静态文件并逐一回读校验。包包括原审查模块、native 源、角色控制、预注册、G1 plan 和 codec-1 training request。清单通过 request 固定，实际数组与角色根只在未来获批的任务动作中使用。上传无需 GPU 查询，远端 `CUDA_VISIBLE_DEVICES=`。

- [绑定的 upload plan 草案](LAUNCH_BOUND_V1/G3_CODEC1_UPLOAD_PLAN_V2_BOUND_DRAFT_V1.json)，SHA-256 `b9e1ffee4698aff8e508e91b97ea583c780e9242f30ae345968f818419bfe147`。
- [独立批准模板](LAUNCH_BOUND_V1/CODEC1_UPLOAD_APPROVAL_TEMPLATE_V1.json)，SHA-256 `7cd7b32fa781f9cd70252de40d60b3c0814f2ad1cf0d4a2784e1876a92f912ea`。

**建议用户批准** `action_seconds=120`、`return_bytes=2,097,152`、`output_bytes=null`。副本测试中静态包经真实 runner 编码为 237,909 B。回传只包含逐文件 SHA 和证据封套，2 MiB 有余量。该提议远端硬上限 188 s、本地硬上限 231 s，真实吞吐仍待该动作实测。草案中的时限和回传上限保持 null，待用户批准后另存最终 plan 并重算 SHA。

实际批准须填最终 plan、批准文本、Claude PASS 回复 SHA、用户原文、新鲜 clock 与 VPN 证据、本地和服务器截止、静默分钟、占用窗口 ID、hold 尚有效、本机唤醒与 K 互斥。按现有 gate 至少 60 分钟静默。另一主线 running=false 时五字段全 null，running=true 时绑定通用共存决定和回复。VPN 核验使用单独获批的无参数 `rasdial` 和 NEWSLAB442 证据。当前不填写未知事实。

获批后先全锁 init，检查 VPN 后 open。仅对精确的 `python.exe -I -B <runner_v2> --policy <真实policy> --plan <最终upload plan> --plan-sha256 <SHA>` 申请 `require_escalated`。一次运行，先 close 再验收证据并 record-result。记录双侧起止时间、上行 payload 和下行封套字节数。只有 32 项 SHA 一一匹配才登记同包 PASS。失败或不确定保留证据和 hold，无重试、清理或自动重连。此批准与 codec-1 task 批准分开。
