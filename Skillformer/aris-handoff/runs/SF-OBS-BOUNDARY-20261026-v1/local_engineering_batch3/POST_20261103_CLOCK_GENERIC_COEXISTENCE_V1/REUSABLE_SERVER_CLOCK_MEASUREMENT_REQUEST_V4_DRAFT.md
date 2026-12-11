# 通用共存时钟测量请求 V4 草案（未授权）

合同SF-OBS-BOUNDARY-20261026-v1。仅第2级本地工具准备，待Claude交付复审及用户未来逐动作批准。WK等待GPU、最长24小时这一用户通知本身不授权测时、服务器连接或policy条目初始化。

新gate v7 / runner v8 / preparer v5；生产记录根继续 `local_engineering_batch3/CLOCK_GENERIC_V1`，每个新条目是 `scaleout_clock_remeasure_` 加1–9个小写字母/数字/下划线，实例唯一，不覆盖旧实例。旧gate v6 / runner v7 / preparer v4保留为T8历史版本。

## 共存证据

审批只使用evidence v1的五字段：coexistence_decision_path、coexistence_decision_sha256、coexistence_other_mainline_job_name、coexistence_user_decision_verbatim、coexistence_other_mainline_reply_sha256。

- running=false：五项全JSON null，由固定SHA `c51cd450bf5b1386b23bb060ef62d7f42a248addcd10a1c43615d5a25fee1d75` 的generic_coexistence_evidence_v1.validate_approval_fields核验，不读取共存文件。
- running=true：同一固定函数核验通用决定JSON及重复三值，任务名完全取自JSON，不写死T8/WK。preparer接受SHA固定的决定JSON和原回复文件，原字节复制到实例的 `COEXISTENCE_DECISION_V1.json` 与 `OTHER_MAINLINE_REPLY_V1.md`；五字段绑定复制后的决定路径及原SHA/值。决定JSON的reply SHA同时用于核验实际回复文件。
- evidence v1本身只核验JSON与重复reply SHA，并不打开回复文件。新gate/runner因此在其成功校验后，额外只读决定文件同目录的固定文件名 `OTHER_MAINLINE_REPLY_V1.md`，核对plain/non-symlink、1MiB上限和实际SHA。没有第六个共存审批字段，也不修改evidence v1原字节。决定文件也先限1MiB。两次核验分别发生在open和runner的原pre-SSH校验处。
- 共存复制不等于用户授权；生成的审批模板保持NOT_REVIEWED、review SHA为空、批准原文和hold/VPN/awake事实未填写，不能执行。

## 执行动作保持原规则

以后单独批准后才能全锁init/open；open前核对用户当前占用、下一主线至少20分钟、hold未释放、VPN及本机唤醒事实。只有固定runner一条命令单独申请require_escalated；不设宽泛prefix。新的runner显式支持 `--policy`，默认仍真实policy；本轮测试仅传副本。

远端唯一命令仍 `/usr/bin/date -u +%s.%N`；原时钟工具、driver公式、SSH参数、超时、kill等待、一次Popen、无重试/重连/清理、输出证据及验收规则全部沿用读取过的旧实现。runner返回先close，再读证据、按原规则record-result。结果不完整/失败/未知按原约定保留证据并交用户，不能自动再测。时钟记录只有原七字段，派生公式仍仅在SUMMARY。

gate和runner的新审批/审计schema用于通用v1证据；init schema和授权开关集合不变。preparer只生成本地控制文件，不修改policy，不启动进程，不连接服务器。实际测量的条目/时间/共存决定/回复/用户批准/新Claude回复SHA及占用安排均需届时另行明确。

## 本地测试接口

为避免测试污染生产记录根，三入口支持 `--test-records-base`，只能指向工作区test-evidence下、basename仍为CLOCK_GENERIC_V1的目录；gate/runner在该模式必须使用非真实policy路径。生产默认根不变。测试选用与生产相当或更长的真实绝对路径，旧入口无修改，不移动或自动清理测试记录。所有测试只替换SSH Popen，policy副本通过公开CLI参数传入。

本请求没有实际动作批准，不解除其他既有互斥，也不授权数据读取、GPU、K、A4或训练。
