# CL829 evo 切换调用链补充
Tier 2 - 若错误会损失训练时间或迁移副本；保留原运行记录与核对后的机械盘完整副本恢复。
Action: none

本表补充既有正式启动审查，范围是本次存储迁移、路径绑定和首颗attempt处置。科学配方沿用原放行，不新增数值验收。[C01][C02][C07][N01]

| 顺序 | 实际流程及输入 | 状态、故障与处置 | 证据范围 |
|---|---|---|---|
| 1 | 执行方核精确提案、包及源目标空间，stage脚本写入新控制目录 | 目录已存在时保留现场并处理，不覆盖旧运行；空间是执行时事实 | 53份清单、22份安装包文件、6份stage载荷独立比对一致；不是远端迁移实测 [C01][C02] |
| 2 | stop脚本核a0001的PID、用户、配置参数与零完整检查点，向本进程TERM并等退出，最多60秒 | PID/状态改变或已有checkpoint时不按零轮分支执行；旧运行日志与暴露保留 | 已逐句读候选。未执行TERM；这是负责人要求的存储处置，不将其写为完整轮恢复 [C05][N01] |
| 3 | finite copy runner：依次迁出两个旧目录 | 每个目录三次文件/链接清单比较；成功后rename、旧路径链接、释放aside。失败保留原件/副本和日志；不盲目从头重跑有残留的脚本 | 继承CL417已使用流程，新增精确源名单和目录链接清单；本次静态走查，不增故障注入矩阵 [C01][C03][N01] |
| 4 | 复制200文件到evo新根，按冻结摘要验证 | 先写part、fsync、摘要检查、rename；HDD正式输入不删；失败保留部分副本，执行方按具体已写状态恢复 | 全清单200文件207710120718字节已复算；磁盘实际容量不冒称已预留 [C01][C02][C04][N01] |
| 5 | install脚本按包原字节安装；三颗实际入口轻量解析 | 安装后解析失败不启动训练；保留具体错误，普通工程问题在相同科学约束下处理 | 已审安装代码和生成器；实际目标解析在切换流程内执行，不把静态解析写成已通过目标解析 [C01][C02][N01] |
| 6 | 新鲜进程经既有launcher启动a0002 | 首颗重跑完整40轮；输入绑定按新根实际读全量摘要；仍用旧冻结成员/次序；不把旧prefix计入40轮 | 入口文件独立比对除读取器一行根目录外不变；旧正式启动证据可继承，本次新路径读回待执行 [C02][C06][C07][N01] |
| 7 | 每轮旧发布/PC副本/ack，再下轮；正常收尾后07、08串行 | 归档仍HDD/PC；请求起12600秒额度沿用；失联保留待发布原件；后两颗用本次新路径配置 | 原放行、原WALK/EVIDENCE及实际短段证据继续适用，不重跑S1 [C07][N01] |
| 8 | 读取实际训练前缀及第一完整轮计时 | 工期含迁移、初始化、120轮发布回执；估计超期报告瓶颈，不改科学配方 | 前缀27根不是全量结论；全首轮是本来就要完成的训练 [C01][N01] |

源数据实体完整保存在机械盘，释放的是经比较确认的SSD副本，不是丢弃数据。开发数据只做文件字节搬迁，不解析标签或评分。未接触他人进程、CL417正在读取的数据或环境目录。[C03][N01]

阅读闭合：候选生成、stage解码载荷、安装、stop、copy、start全文；读取器新旧字节、输入binding和checkpoint路径binding消费段；三颗逐字段差异重放到原配置后与新配置整文比较。未重读不变的第三方库内部；沿用原正式审查绑定与验收。新的远端结果如实留待执行。[C01][C02][C07][N01]

审查方自有离线核对首次把stage编码表达式当作字面量，解析失败；读表达式后改为解码其常量参数，未改变候选，第二次完整比对通过。没有由此追加执行方测试。[C02][N01]

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\PROPOSAL_CL829_EVO_MIGRATION_AND_CONTINUATION.md | e73aa8d9ea544a0f0fa17f32e8f5a2b10805fb3cadd2eb14dced19b8bc6371eb
C02 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_formal_launch\EVO_REVIEW_VERIFICATION.json | 20e800e8f72309fdb962b7c031124009666a1030e602b82fd71db5b5a1ddcdda
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\relocate_old_candidate.py | 0b9c2f1765c6e3d3654960edc526acae9d517cd61f0c2e25ae6b6814adec9f19
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\copy_mtr_inputs_candidate.py | 743946084e5d0897194f03003d57d79b97344316596b70648ed42d9627e35fe4
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\stop_a0001_candidate.sh | 9e2c089d5a68b483739d31dff8b58e426a2313c27375d2c3281252f42b25f997
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\start_20261006_evo_candidate.sh | 368d45ded20c6ee06b8fbdbf88748cfa550c24db7c58cc57242712320e6e2cbb
C07 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_formal_launch\RELEASE_CL829_WOMD_241_THREE_SEEDS.md | 568c2d55bc8c815b6d46ef301beeaef7e414dec451da2a85acbeb31dcdea562b
N01 | nocode | Review disposition, inherited evidence scope and future operating instruction; not a claim of an unobserved run.
```

