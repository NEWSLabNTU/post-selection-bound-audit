# CL864：S7 本地通过、远端守卫停止审查
Tier 1 - 错把准备完成计为 F4 通过会误判恢复证据；由保全现场、分离准备与角色运行并继续原合成判据恢复。
Action: none
Written: 2026-12-01 23:18
Release: cl635_skills_release_active；继承 S7 r2、S6 r3 和其 CL849 r2/S1/S2 科学范围。[C01][C02]

## 结论

接受 S7 的停止定位及已完成的本地、打包和远端准备证据；不计入 F4、主模块见证或放行通过。[C03][C04][C05]
本地驱动确已进入 F4a 控制器，但其首次 nvidia-smi 子进程在打开 DEVNULL 时被审计守卫的路径解析打断；未到角色 launch 请求。[C04][C06][C07] 这支持工具兼容性错误的分类，不是候选恢复逻辑失败。[C03][C04][N01]
后续 S8 限定修复本地工具、保全旧现场并复用已准备的远端输入；须保持原身份、原审批有效期及原代际判据，不能直接重跑上传/准备，也不能把首次角色运行伪装成 continuation。[C01][C02][C08][C09][N01]

## 逐项核对

| 项目 | 已核证据和边界 |
|---|---|
| 报告身份 | 用户给定摘要与文件一致，相邻回执绑定该摘要且 PASS；报告 SHA 绑定重新核对一致。文档 PASS 仅为文档门禁。[C03][C04] |
| 本地日志/路径 | 保存结果中的 48 个比较项逐项相等，14 个长度记录满足原边界；生成、控制脚本及控制器生产/消费函数已读。正确编号、坏格式、相同键改内容、重复追加均保留原判据，记录的 Python 退出码为 0。[C04][C05] |
| 实际发布器—消费者 | 实际发布的归档交给角色和主模块两个消费者；正例接收，缺成员、错 runtime 摘要、错 manifest 摘要三个反例均拒绝。34 条内部检查中包含预期拒绝行，不能误称全部 observed 等于 expected。[C05] |
| 载荷身份 | 77 个 manifest 成员独立重新哈希匹配，连同 manifest 共 78 文件且集合相等；全部固定的 72 个 Python 源在内存编译成功，其中 payload 内 64 个，其余为本地入口/工具。[C04][C05] |
| 首次连接与批准重试 | 首次 nvidia-smi SSH 返回 255 Permission denied；原始用户回复为“已重连，重试一次”，其问题明确限定原只读入口成功后继续 S7。重试脚本另存，原记录保留；同时采用正常工具权限审批，不能据此单独确定 VPN 或沙箱是首败原因。[C03][C04][C05] |
| 远端准备 | 重试的 nvidia-smi、只读前提、上传、准备四个 SSH 子进程均返回 0。七个 P14_PREPARED 归档独立解码，每个 archive/member 摘要匹配，并与对应候选版本一致；这些是准备证据，不是角色完成证据。[C04] |
| 服务器观察 | 保存的只读前提输出报告容量合格、训练结束标记存在且原训练进程不在；probe 中四个抽取函数与候选源 AST 一致。此结论仅限记录时点，后续现场仍须重新验证。[C03][C04] |
| 停止链 | F4a 本地子进程 rc=1；native_calls 只记尝试 nvidia-smi，没有 launch；栈在 Popen 创建子进程前的 _get_devnull→os.open→audit→Path.resolve 失败。角色未开始与准备子进程曾运行不矛盾。[C04][C06][C07] |
| 保全 | 41 个候选文件、88 个固定输入、48 个 S6 既有文件及 32 个 F4a 现场文件当前重新哈希匹配；本地合成日志仍为原 baseline。其余六个本地用例根当前不存在。[C04] |
| 会话范围 | 四份 final_02 快照共 271 条调用，输入及已存返回摘要逐条对原始会话匹配；含 S6/S7 两阶段，不能说是 S7 独有调用数。报告编写晚于快照，不在此覆盖内；此核对不是全机器 OS 审计。[C03][C04] |
| 工具偏差 | 已读 scope note、PRE_SEND_REVIEW 和原错误分类；缺路径、PowerShell/rg 参数、生成器 substring、审计展示索引等错误保留。错误不计为候选失败。审查方首版审计因默认 GBK 解码失败，保留首版和错误，r2 仅显式 UTF-8 后本地重算成功。[C03][C04][C05][C10][N01] |
| 运行前固定 | 本地计划摘要在 HQ 11063 返回、控制运行在 11071；合同计划经代理先固定后 HQ 11178 执行；总验收计划在 11268 返回摘要后 11278 启动首次连接。纯语法工具计划同调用写入后运行，未单独提前记录该计划摘要，作为流程偏差记录；不据此取消可独立重算的语法事实。[C05][N01] |

## 恢复边界与阅读记录

旧 c849F4a 已有 records 和 task/truth_run_01；driver 的 mkdir 与控制器 exist_ok=False 均会拒绝原地初始重跑。[C04][C08][C09] 新本地驱动又会改变原 APPROVAL.driver_sha256 的比对，因此必须显式区分不可变的远端审批身份与本轮本地工具授权，不能删除旧比对后失去替代绑定。[C08][C11][N01]
原远端审批 expires_at_utc 为 2026-12-01T20:42:11+00:00，即台北 2026-12-02 04:42:11；本次续作不延长该时窗。[C11][N01] 远端原审批、manifest、输入和配置保持原字节；下一步先现场只读确认仍是未启动的已准备状态。[C01][C02][N01]
已全文关闭：本交付报告、计划/回执/范围说明、两轮 runner、native driver、守卫、日志工具、打包/发布器、probe 生成器和产物、角色 checker/predicates、main 消费者、保全/固定工具及生成差异；同摘要的 S6 main driver/auth 等沿用既有全文读并核字节相等。归档/清单/输出与快照按结构完整解析；控制器本轮相关创建目录、连接和 journal 路径已直接读，同摘要其余正文沿用。[C04][C05][N01]
背景抽查候选集合为三个 local/contract plan，最低 SHA 选 PLAN_DESKTOP_CONTROLS.md；自身附带闭合候选为四个 closeout/pin/inspect 工具，最低 SHA 选 closeout.py，均全文读，排序记录在 AUDIT_S7_DETAILS.json。[C05]
未读：真实标签、正式访问日志、封存判断；未连接服务器；当前服务器状态未验证。S8 尚未编写的执行工具由执行方按属性派生、运行前固定，不能以本门禁声称其已通过。[N01]
TALLY：既有工具兼容性/生产消费依赖规则适用，不新增科学条款；将 DEVNULL 实际调用链、旧本地根占用及新旧授权身份列为续作必须由脚本检查的前置属性。[N01]
技能：research-core 已直接读，摘要前缀 4707a609；其余生效文件绑定如下。[C12][C13][C14][N01]

```claims
C01 | sha | T5\cl863_cl286_s6_stop_gate\SUPPLEMENT_CL849_S7_FIXTURE_AND_F4_RESUME_r2.md | 5bd475a3c35c20d20ad22df480ff0eb3e00b95c6740ae6a8bdeb0f3bd1add79e
C02 | sha | T5\cl862_cl286_s5_gate\SUPPLEMENT_CL849_S6_SYNTHETIC_F4_r3.md | a72395239ae99e005828791d0f9f717094c6ba92473735be183a70862d1e8111
C03 | sha | T5\cl286_noise_controls_execution\c849\s7_f4_01\REPORT_CL849_S7_LOCAL_PASS_REMOTE_GUARD_STOP.md | 26afe863a6b8d3dc2ddc27b20101e9106d64ef8daaeafdc106332bad2e55e6d3
C04 | sha | T5\cl864_cl286_s7_stop_gate\AUDIT_S7.json | b17a676db0920f0cd4c72e2fd7bee3119a04be297899b0ebacb677836f0a778b
C05 | sha | T5\cl864_cl286_s7_stop_gate\AUDIT_S7_DETAILS.json | 8b64a3a39862c105119114e5552d8f5a0f73f00d12ef81432e0dee2a8480daab
C06 | line | T5\cl286_noise_controls_execution\c849\s7_f4_01\f4_guard.py | 9 | contains "resolve()"
C07 | line | T5\cl286_noise_controls_execution\amendment04_revision12_candidate\amendment04\cl286_controller.py | 389 | contains "stdin=subprocess.DEVNULL"
C08 | line | T5\cl286_noise_controls_execution\c849\s7_f4_01\native_driver.py | 52 | contains "rec.mkdir()"
C09 | line | T5\cl286_noise_controls_execution\amendment04_revision12_candidate\amendment04\cl286_controller.py | 553 | contains "exist_ok=False"
C10 | sha | T5\cl864_cl286_s7_stop_gate\audit_s7_r2.py | a7ec37f8c09b731f7828fee9c04c9539cc638bccd6c87ac89de4fc7094302fb1
C11 | sha | T5\cl286_noise_controls_execution\c849\s7_f4_01\APPROVAL.json | 6d893bc25a20fc47552c58fcb43b9e1dffcdf430a491ccd7eab4266a4db32175
C12 | sha | T5\cl634_replay_case_e2\SKILLS\delivery-gate-procedure.md | 49ce8a793ab838ddcb0c7fe76cb69428753aab75f1d8e47a645618b2c681a054
C13 | sha | T5\cl634_replay_case_e2\SKILLS\executor-dispatch-writing.md | 73bba6ff356cbe8e65940b0ae4c1fa4f94983142ec71df142a9c546271c6f99a
C14 | sha | T5\cl634_replay_case_e2\SKILLS\research-gatekeeping-discipline.md | 44eb3fbeb75a63d5cdde0517bf59ae31dcee90016dc544b2fd641e57971fbb99
N01 | nocode | Reviewer disposition and explicit limits, not a claim of unexecuted remote acceptance
```
