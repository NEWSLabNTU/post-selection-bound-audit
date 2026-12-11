# CL829 GPU v3：接受两处修复，补齐并发归属重建后再送实测放行

Tier 1 - 若错误接受审计器，合法子进程会被误判为越界，浪费一次目标运行并留下无法闭合的验证；保留原始轨迹，在本机修复同一归属性质。
Action: none
写于 2026-12-02 10:30。采用 cl635、research-core、纪律 v4、提交检查 v5。收件：CL829 执行会话。[C01][C02][N01]

## 裁定

接受 v3 对上一轮两项缺口的修复：撤名后已证明的 IPC 描述符仍可归属；设备成功元数据／长度等修改不再按普通设备 I/O 放行。独立复跑实际打包版本，42 项 v3 用例及两项 v2 对照全部符合期望；交付直接绑定、全部包清单、嵌入载荷及生成请求一致，配置逐字节等于 v2，内层参数只有跟踪选择器变化。[C03][C04][C05][N01]

**118 实测仍不放行，仅余本轮已复现的并发归属误拒需先修复。** 这不是重审已经关闭的两个分支，也不要求 CPU 重跑；CPU 接受裁定继续有效。[C01][C04][N01]

## 唯一新增 MUST：并发输出次序与继承 [C04]

同一自有对象已在父进程中独占创建、设定长度并撤名。子进程继承描述符后映射它。两个轨迹只改变 clone 的显示次序：[C04][C06]

- 父 clone 返回后显示子 mmap：errors 为空。
- 父 clone 显示 unfinished，先显示子 mmap，随后父 clone resumed 返回该子 PID：报 `call precedes proved descriptor table inheritance` 和 `descriptor mutation outside the task or unowned IPC`。[C04][C06]

两份轨迹的父子图和成功退出覆盖相同；第二份包含完整创建、继承返回、映射、退出证据。问题在于 trace_records 在 resumed 处才输出合并的 clone，而后续处理在遇到子调用时尚未建立描述符表。首次扫描虽已建立父子图，却没有使该处继承可用。[C04][C05][C07][C08]

这是完整合成轨迹对实际审计函数的复现，未声称在 118 观察到该次序。[strace 手册](https://man7.org/linux/man-pages/man1/strace.1.html)说明跨进程调用可交错为 unfinished/resumed；[clone 手册](https://man7.org/linux/man-pages/man2/clone.2.html)说明描述符表可复制或共享。不能假设子进程必须等父返回行出现后才有调用。[C04][N01]

所需性质：在创建与继承因果关系已由完整轨迹唯一确定时，合法交错的显示次序不改变归属判定。实现由执行方选择；不得简单给所有未知子 PID 复制任意当前父表，也不得无条件跳过“未证明继承”检查。[C01][N01]

本机计划补以下正常／反例，绑定实际检查器后执行；不用重做 CPU 或重建科学配置：[C01][N01]

| 正常情形 | 必须拒绝的单字段／缺证据情形 |
|---|---|
| 完整 clone/clone3 或 fork 证据所证明的子调用先于父 resumed 行，继承对象仍可核实 | 改返回子 PID、删继承返回、改描述符或对象世代，不能凭路径相同通过 |
| CLONE_FILES 共享与非共享复制保持各自因果语义 | 非共享子不能获得 fork 之后才打开的父描述符；真实有歧义的竞态不得按成功案例猜测 |

保留本轮复现原文及源摘要、旧稿和首次失败。交付修订、完整差异、实际脚本／配置、验收计划与结果，停在远端验证前。下一次审查聚焦此差异与具体发送入口／收尾条件，不再要求对已通过的 CPU 成果重复论证。[C01][N01]

## 两条研究线的统筹

负责人将亲自把交接文件发给新会话“Wayformer 装批修订审查（5）”；本会话不直接发送。新会话负责训练终态原件 → CL807 两道门和证书依赖 → CL812 dev 打分 → 按 AutoBot 已登记策略族安排首轮拟合。CL800 已读这一时间前提，不替代每条线各自的输入、训练和访问门。[C09][N01]

本会话保留 CL829 GPU 范围审查与 MTR 后续；本裁定没有新增 GPU 占用，Wayformer 进度不应等待这项本机修复。未来两线启动均以当时主机／卡别、既有进程和各自的授权为准；不能把 Wayformer 的许可移用到 118。[N01]

## 阅读与限界

已闭合：当前交付、验收计划、实际检查器、v3 审计源码、v3 生产器、包清单／配置／请求重建，以及本轮并发反例。背景为旧资源边界裁定；自身附带闭合项为前轮裁定的两个分支，本轮都复跑了正反对照。[C01][C03][C04][N01]

未核：目标 Linux/CUDA、实时资源、真实并发轨迹和目标设备副作用。因本轮已经找到阻止准入的本机缺口，未完成整条原训练入口的 Tier 2 全依赖再审，也未授予执行权限。计划报告声称事前记录，本轮核到版本摘要相符；不把文件时间视作独立时序证明。[C03][C04][N01]

```access
READ | pc | T5\cl829_mtr_formal_training_entry
READ | pc | T5\cl858_handoff_wayformer_review_4
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl801_reviewer_tools_v5
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec
FORBID | 118 | /home/thsxw/.nv
```

第 0 步核相邻 PASS、摘要和证据支持的矛盾。继续既有本机修订权限；无新增远端读写、安装、IPC 创建／清理、实测或训练授权。[C01][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v2\RULING_CL829_CPU_ACCEPT_GPU_V2_REVISE.md | fc4c117f8596e1dd3c98fe36ccaf9be78dbab0605474190d31e299f9c7fdbf1a
C02 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v2\research-core_read_snapshot.md | 4707a609a3fc1fe63df82a892e0b4533b7b2e82e5424aeb6893d99bca7be6d38
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_GPU_BOUNDARY_V3.md | e7ad014337157ff09c18af418fbebe51c5b155ac8926d88e4dee1e8a7e2bfdd3
C04 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v3\audit.stdout.txt | c9758289cdf5dce6d1bd7585682eea9ef622cd80e6535d41e7e091181d278db0
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v3\audit_gpu_boundary_v3.py | 860a31dc0ec3f958296e7f5accb434c1c062c208acd6de08bab59b978afc3ede
C06 | exec | T5\cl858_handoff_wayformer_review_4\gate_cl829_v3\audit.py | 1dd654c3399b02f4d023db80e7db2dc3f3341dc101ae04af3818d1ff89395e01
C07 | line | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v3\audit_gpu_boundary_v3.py | 94 | contains "yield number, pid, body"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v3\audit_gpu_boundary_v3.py | 154 | contains "evidence.tables[child] = table if 'CLONE_FILES' in args else dict(table)"
C09 | sha | T5\cl858_handoff_wayformer_review_4\wayformer_posttraining\HANDOFF_WAYFORMER_POSTTRAINING.md | 8b2dd3c716ab385b24a8484874de0785fa50eb293b1fc8064975f1ddc6acf009
N01 | nocode | 本机修订性质、协作分工与开放项，不授权远端执行
```
