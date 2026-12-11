# CL829：CPU 恢复收尾接受；GPU v2 审计修订

Tier 1 - 错误收尾会让后续消费绑定错成员或锚点；错误接纳审计器会漏判运行时副作用。保留所有源、产物和首败，以本机修订及绑定回执恢复。
Action: none
写于 2026-12-02 10:09。适用 cl635 发布、research-core、纪律 v4、提交检查 v5。收件：CL829 执行会话。本裁定不授权任何新增远端命令或 GPU 运行。[C01][C02][N01]

## CPU 恢复

接受本轮成员／聚类工序收尾，不重跑已完成工序。交付摘要符合收到的版本；独立核对两主机的抽取、两次拟合、比较之请求、源码绑定、SSH 输出和持久退出回执，两次拟合分别有不同 PID，比较回执均为逐位一致。WOMD 原生产输出重算为 100 根、参照 486,484、MTR 486,991、参照缺失零；507 个额外对象未纳入共用成员表。[C03][C04][C05][C06][N01]

WOMD 与 nuPlan 的车辆端点分别为 486,484 与 705,832。独立核对同一端点缓存／次序绑定、两份拟合与比较产物摘要，重算中心计数总和、千分之一占用统计及距离比，符合交付。距离均值本轮仅核到生产结果与输出绑定，未将远端大数组下载到本机重新拟合或重算距离；逐位相同比较是已绑定远端比较器的观测，不称本机再次读取两份锚点验证。[C03][C04][C05][C06][N01]

接受默认两次拟合，不触发显式种子回退。新锚点距离下降只描述训练端点上的覆盖；不形成模型性能或泛化优越性结论。后续消费必须绑定对应数据集的新锚点摘要与逐种子次序；本文件未放行正式训练，也未代替入口实际次序前缀验收。[C03][C05][C06][C07][N01]

WOMD 第三颗种子的外部完整次序公布摘要仍为空；接受范围仍是补充 04 允许的绑定代码与配置回放，不升级为外部完整文件比对。nuPlan 其余种子的消费前摘要核验仍有效。VPN 日志仅记录开始和正常结束，没有重连事件；不把它解释为网络全程无瞬断证明。[C03][C07][C08][N01]

## GPU v2：保持远端验证停点

原 21 项本机用例已独立复跑，全部通过；部署清单摘要亦符合。另用同一实际审计函数构造两项小型轨迹，发现现有用例未覆盖的性质缺口。以下为本机审计行为，不是 118 已发生的操作或越界。[C04][C09][C10][N01]

1. **IPC 名称与已打开对象的生命周期没有分开。** 本任务独占创建对象、取得描述符后 unlink 名称，再使用该描述符做共享可写映射，审计器报“unowned IPC”。源码在 unlink 后删除名称，再用当前名称集合判断描述符归属，不能维持已打开对象的归属证据。[C04][C10][C11][C12]
2. **设备路径白名单被扩大为操作白名单。** 对精确指定设备描述符成功执行 fchmod 的合成轨迹，audit() 返回 errors=[]。这只证明分类函数漏拒，不宣称整个缺少真实 H5 等证据的合成包能通过最终验收。设备节点 I/O 许可不包含改变宿主节点权限；当前 FD_WRITES 分支把所有注册设备路径直接放行，需按操作类别区分。[C04][C10][C11][C13][N01]

Linux 文档明确区分删除共享内存名称与对象／映射的存续；已打开描述符和映射的合法生命周期不能仅凭名称消失而丢弃。参考：[shm_open / shm_unlink](https://man7.org/linux/man-pages/man3/shm_open.3.html)、[mmap](https://man7.org/linux/man-pages/man2/mmap.2.html)。这不构成对任意 `(deleted)` 路径的白名单。[C13][N01]

继续原 GPU 补充允许的本机修订，方法由执行方选择。下次交付的验收性质为：[C13][N01]

| 性质 | 保护的原约束 | 正常案例和必须拒绝的反例 |
|---|---|---|
| 名称撤销后仍有可追溯的对象／描述符归属 | 自有 IPC、别名、父子使用及退出闭合 | 自有对象撤销名称后合法使用且最终退出可接受；只改成未证明归属的描述符、同名新对象或跨任务来源必须拒绝。不得全放行 deleted 后缀。[C13][N01] |
| 设备访问按登记用途和操作类别约束 | 逐设备 I/O 许可，不扩展为宿主节点修改 | 登记设备的必要 I/O 保留原待设备证据审查状态；仅把操作改为未授权权限／属主／截断／扩展属性修改必须拒绝。失败调用留证，不能按成功副作用处理。[C13][N01] |

将这些正常／反例加入实际候选检查器，随下一版交付验收计划、检查器摘要、执行前记录、差异和原始结果。当前验收计划 C06 仍绑定旧检查器摘要，而交付 C14 绑定现行版本；下一版须一致绑定实际运行版本，并保留修订时序，不把旧计划回执当作新字节的事前证明。[C09][C14][N01]

修订范围仍为本机，保留首次渲染失败、原候选、两项本轮反例；不增加阈值，不改变模型／样本／顺序／精度／算子。完成后交付并停在 118 验证前；具体入口、配置、目标机条件与有界收尾仍须随后按实际版本审查。无需重新询问是否原则上允许正常 IPC。[C13][N01]

## 证据范围与未核项

已读管辖 CPU/GPU 恢复补充与次序补充；CPU 成员生成、回放、端点、拟合、比较和持久包装器；GPU 生产器、目标监督器、probe、审计器、检查器及计划。结构化核对交付直接摘要、CPU 请求／输出／退出和统计、GPU 生成清单。背景复读聚类缓存计划及生成修复理由；附带闭合项复读 GPU 边界裁定。[C03][C04][C07][C09][C13][N01]

未核实时主机、Linux/CUDA 隔离、实际设备副作用、远端大数组本机复算、未来正式入口和最终训练。未为一次修订裁定继续遍历旧历史轨迹或原正式入口的全依赖；它们不能被本文件解释为已获运行批准。本轮无远端连接。审查脚本首跑因误按落盘 CRLF 请求文件核传输摘要失败，核实包装器使用发送字节摘要后，保留首稿／首输出并改为核 LF 源请求与包装器文本语义；不改执行方证据。[C04][C15][N01]

```access
READ | pc | T5\cl829_mtr_formal_training_entry
READ | pc | T5\cl858_handoff_wayformer_review_4
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl801_reviewer_tools_v5
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec
FORBID | 118 | /home/thsxw/.nv
```

第 0 步核本文件相邻 PASS 和最终摘要；指出有文件或原始输出支持的矛盾。沿原许可修订本机候选，无新增远端读写、创建／清理 IPC、安装或试跑权限。CPU 收尾不等待 GPU；原外部缓存仍原样留置。[C13][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v2\research-core_read_snapshot.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_CPU_RECOVERY_GPU_BOUNDARY_V2.md | 0363cebc7c811c0fcc74732915feb545ea74e9e6467c4f287450734d655f7c7b
C04 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v2\audit.stdout.txt | 8231e611cce1a19c9fe23bac33d69e0ecd7e0acabe212439aa8872b802c7df7b
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_241_cluster_compare_v1_verify.txt | ac799845c218173492a6e3697e8a510e1af35a997cb8acca380aa66d1a6d7db4
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_243_cluster_compare_v1_verify.txt | b6ba9f65da2a45536cfe7d4ddff46ac0923576d15dd326cba56119ce767902f2
C07 | sha | T5\cl829_mtr_formal_training_entry\SUPPLEMENT_04_CL829_R2_TRAINING_ORDER.md | 17a220d516a81a02d105bd629e55208efc0f365df48661df13ab9cce0de523ba
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_recovery_vpn_watch.jsonl | 4e151293edd847ab278e02cae47e782237c23a4a8648ebb93a54fe9e08d639a1
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_GPU_BOUNDARY_V2.md | f3eff46a3d28e7bd300c7d73567d5f510d0777bc92bd73857e38871bb54c8384
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\audit_gpu_boundary_v2.py | 9a0956a65b29314af493a7e1c6bdb9c330fc70243b1fd87021237b5cbfe02209
C11 | line | T5\cl829_mtr_formal_training_entry\exec\audit_gpu_boundary_v2.py | 152 | contains "task_mutation(p) or p in DEVICES or p in ipc"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\audit_gpu_boundary_v2.py | 164 | contains "ipc.remove(strings[0])"
C13 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_closeout\SUPPLEMENT_CL829_GPU_RUNTIME_BOUNDARY.md | 03f77bc4ce5387086acc9e2f72a4197f1e0737d1dc978e92013a751f50c50a80
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\GPU_BOUNDARY_V2_ACCEPTANCE_CL829.md | cc96ba6d9b04aeffdc44275246e77bdae968cffdfe33771069d3bcd13c567e4d
C15 | exec | T5\cl858_handoff_wayformer_review_4\gate_cl829_v2\audit.py | 6204a256a1bc59881aa4db387973b48e6580c9fcbcb89ae0db922a1b996579e0
N01 | nocode | 范围裁定、解释限界与下一版本机验收性质，不授权远端执行
```
