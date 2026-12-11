# K 选择执行请求 V1 草案：未完成、不可执行

合同 SF-OBS-BOUNDARY-20261026-v1；第2级本地交付，不是执行批准。v0b04 收尾以前不得 init/open 任何真实条目，不得连接服务器；本轮没有这样做。

未来分为独立 upload / read（此处 read 表示 CPU K 选择）动作，各自全锁 init→用户批准→open→唯一 runner→先 close→读证据→record-result。仅对固定 runner 命令申请 require_escalated；不重试、清理、重连。read 必须同 root/spec 的 upload PASS。只在自己的 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/k_select_<唯一ID>` 写上传文件、report.json、reader.stderr、selection/selection.json、selection/completion.json；CPU、CUDA_VISIBLE_DEVICES 空，OMP/MKL 单线程。服务器和本地起止时间均保存。回传报告上限128MiB、wire180MiB、stderr1MiB、stdin脚本2MiB、上传解包32MiB；远端内存16GiB、单文件128MiB、CPU/墙钟均有具体上限后才能制 plan。编译墙钟上限21600秒不等于已批准预算。

只读全部冻结 D0 的 inputs 及全部冻结 A 的 input-only inputs、已存 A lidar 代理判定；不读 V0 特征、A 未来/targets、任何 B、DB、原始地图、完整时间线或排除 JSON。input store 的 agents/matrix 是已提取的历史场景特征，不是原始地图读取。input-only 数组保留已存历史/anchor身份信息；不把 A 提取阶段允许的未来时间戳读取延伸到本动作。

K 候选 K_E=[4,6,8,12,16]、K_M=[2,3,4]、K_N=[2,3]；字面 seeds 0–4、固定seed0；父cell内10对ARI，父cell等权平均≥0.8（ARI方案二）；最多1000轮、分组相邻两轮完全相同才收敛，未收敛不重试；记录数或不同特征行数≤K无效；n_min=30，包含空cell的90%/30规则；最大通过候选/最小候选退路、最小候选无效即停；D0拟合归一化和中心、A仅占用，全部逐父cell披露。由固定原字节 formal_k_select_v3 / formal_k_math_v2 执行，不能通过spec改参数。

保留正式 K boundary v6 的角色/工具/合同/决定绑定、缺pose与逐anchor比较门禁，以及 run v6 的报告和父验收收据。新增 worker 的 input stream 只调用生产 authenticated_manifest、load_group、_validated_rows，避免旧通用loader附带读取 exclusions；A 按固定SHA的已存代理判定完整逐输入行匹配parent/record_id/anchor，无缺、多、重复。代理判定必须出自已复审 adapter v2 + filter v4，manifest/生产者SHA固定，不能人工填写合格性。合成测试实际调用了这两个工具。真实代理产物的生成及验收需单独明确，当前没有冒充已存在。

前置缺项全部保留空白，不产生真实可运行 plan：

- 全部 D0（含首个历史回执）、A 输入manifest及服务器确切路径/SHA：未填。
- 完整 D0/V0 读取二比较报告、用户对差异的处理：未完成。比较无论结果如何先交用户；不能自行判差异可忽略。
- 已获批全量 D4 缺pose=0真实证据与旧 boundary 所需 report schema 的可审计衔接：待具体绑定，不能用合成报告替代。
- 已存 A 代理判定的真实 SHA/生产 provenance：未填。
- controls 的远端路径、冻结角色/合同/预注册/解释决定原字节、全闭依赖lock：待最终bundle。
- 具体时间/输出预算、clock、hold、用户批准原文、共存状态和决定/回复、Claude本交付PASS、v0b04互斥解除：未填/未满足。不能因WK旧决定存在而假设未来仍运行。

原负载门禁保持 load1≤24、MemAvailable≥8GiB、I/O some/full≤10/5；另要求some/full≤2/1，间隔30秒连续两次，最多等待1800秒；失败保留全部证据。时钟预算减完整RTT、30秒漂移与300秒安全余量。未知/失败/超时不释放hold、不重试；候选选择完成也只记录 K_SELECTION_REQUIRES_USER，actual_K_frozen=false。最终冻结仍须用户决定。冻结后A按完整规则复筛但K不重选，并披露总体差异和低于n_min cell；本请求不解除该义务。
