# CL829 R2 并行迁移放行与接续
Tier 2 - 错误会损失复制与训练时间；以保留的源数据、已核对HDD副本和阶段记录恢复。
Action: launch T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\stage_and_start_parallel_r2.sh

接受本次传输编排差异，准许按绑定的R2入口启动有限并行迁移。适用research-core及原放行所用CL635现行纪律/v5；原科学验收、三颗配置与a0002指定继续有效。本文件只替换原放行第3步串行复制，不重开科学配方审查、不新增执行方测试或代码。[C01][C02][C03][C04][N01]

负责人最新直接指示为“到时候你审完自行发送给执行方就行”。据此本文件通过提交检查后由审查（4）直接发送；原放行及执行方请求中的“负责人转发”在本次交付上被这项指示取代。[N01]

## 执行决定

1. 从现有暂停状态继续，仅使用R2新启动入口。不要重跑旧stage、旧stop或旧串行begin入口。5482读回证明旧复制进程退出、两项SSD源仍在原处、迁出及迁入目标尚未建立；旧exit-code为0但没有成功回执，不能算复制完成。[C02][C05][N01]
2. 准许在实际MTR目标part文件预分配首批18,525,229,964字节并复制，同时迁出旧树；每棵旧树沿用原三次核对、路径承接及源分配释放方法，再立即分配下一批真实输入区间。目标共200文件、207,710,120,718字节。准许的源释放与写入范围沿用原放行，不触碰cl417_exposure及env。[C03][C04][C06][N01]
3. 完成以两项reloc_ledger、200文件冻结摘要回执、io_parallel_r2_exit.json的finished及io_parallel_r2_wrapper_exit.json的exit_code=0共同确认。成功后直接回到原放行第4—6步：安装、三颗现场解析、首颗a0002启动及正式训练吞吐读回，无需再次等待批准。原配置、安装和启动入口摘要继承原放行。[C01][C03][C04][N01]
4. 失败按实际已完成阶段处理并保留记录；不要把已有迁移状态当作全新任务重跑。被绑定程序若必须改变，只交实际差异。不要重跑S1或添加训练基准。[N01]

## WALK：本次完整新增调用链

| 环节 | 读入与处理 | 完成依据及阅读结论 |
|---|---|---|
| 新launcher | 既有控制目录及暂停记录；嵌入controller字节 | 解码载荷与本地controller逐字节一致；启动独立有限runner，保留stdout/stderr及wrapper回执 [C03][C04][C06] |
| controller准备 | 核绑定迁出器、旧复制器及输入清单；旧复制进程不在 | 新目标及本次记录首次创建；已有53份原绑定文件独立复核未变 [C03][C06] |
| 分配与incoming线程 | 分配真实part；完整文件才入队；rb读源、r+b写已分配文件 | 不截断重建；复制后fsync、冻结摘要、rename及只读权限；线程不消费尚未完整预分配的文件 [C03] |
| outgoing子进程 | 原迁出器逐树执行，新session承载本次子进程 | 每树成功ledger和旧路径承接后立即下一批分配；不改变原迁出器核对与释放方法 [C03][C07] |
| 失败/中断 | cancel通知线程，TERM仅本次新session子进程组，等待线程/子进程 | 保留已写数据和失败记录；不会以少于200份核对回执报告finished [C03] |
| 成功消费 | 既有安装器消费MTR_INPUT_COPY_RECEIPT，后接原安装解析及启动 | 回执格式承接原链；后续科学身份、配方及运行时依赖沿用已闭合审查 [C01][C03] |

空间算术已独立重算：净新增18,450,791,182字节，初始向上取17个完整文件为18,525,229,964字节。分配成功的区间用于实际输入，而不是另外创建占位数据。该安排缩短释放空间到重新分配的窗口；它不声称共享卷上的释放与分配是原子操作。现场实际分配与流量证据由本次执行产生。[C03][C06][N01]

## EVIDENCE：沿用及本次新增

保留原WALK/EVIDENCE关于数据身份、旧attempt、新配置及逐轮归档的范围。本次新增保留：R2启动记录、分配记录、迁出两份ledger、200文件摘要回执、controller状态与wrapper退出记录。5482原暂停证据和旧runner退出值保留，不能用旧退出值代替新链完成。[C01][C03][C04][C05][N01]

本次关闭：交付请求、完整新增controller/launcher及嵌入载荷、原迁出器、53份原绑定文件与200文件清单；消费者沿用同摘要原安装/启动审查。独立核验记录见C06。未执行远端R2，未把预计速率写成实测速率；正式训练的两周可达性仍按原放行，用真实训练前缀及完整首轮计时判断，包含迁移和归档耗时。[C01][C02][C06][N01]

## 访问范围

下列范围沿用原放行，只更新有限复制入口；原训练环境、GPU及PC归档依赖继续原授权。[C01][N01]

```access
READ | pc | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\
READ | 241 | /mnt/evo/thsxw
READ | 241 | /mnt/evo
NOWRITE | 241 | /mnt/evo # disk_usage reads volume capacity; writes are in the explicitly listed task subdirectories
NOWRITE | 241 | /mnt/evo/thsxw # literal used for prefix/capacity, not a broad write grant; named child WRITE entries govern actual changes
READ | 241 | /home/thsxw/cl722_supp06_20261129/products
NOWRITE | 241 | /home/thsxw/cl722_supp06_20261129/products # copy source opened rb; separate EVO destination written [C04]
READ | 241 | /home/thsxw/cl417_evo_relocated/womd_train/cache_v2
WRITE | 241 | /home/thsxw/mtr_formal_241
WRITE | 241 | /home/thsxw/cl829_evo_relocated_20261202
WRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data
WRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/data.cl829_moving_20261202
WRITE | 241 | /mnt/evo/thsxw/womd_train
WRITE | 241 | /mnt/evo/thsxw/womd_train.cl829_moving_20261202
WRITE | 241 | /mnt/evo/thsxw/mtr_formal_241_evo_20261202
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\stage_and_start_parallel_r2.sh
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\parallel_copy_r2.py
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\relocate_old_candidate.py
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\install_evo_candidates.sh
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\install_evo_candidates.py
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\start_20261006_evo_candidate.sh
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\read_evo_throughput.py
```

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_formal_launch\RELEASE_CL829_EVO_SWITCH_AND_A0002.md | 1ce3bb6cb5097e220ef7e393e3804465f872492df97e36e692073115eba09b71
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\REVIEW_REQUEST_CL829_CONCURRENT_TRANSFER_R2.md | 5595ee37418d92e0401b6d2d1dc2f0119871ee8e546bba1473d70a99e8d7b6f0
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\parallel_copy_r2.py | 7ef64c8205077e3dad81630f5919693ae1a7a01b891579004dc77991add53ba6
C04 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\stage_and_start_parallel_r2.sh | 62dc45ec890a8b1301c991afa89c42e7af5f3729dc6bef115fbac4ba008bcd67
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5482_10.4.42.241\stdout.txt | 1bdcc41fbd10529e455b65e6ea2670af703ba249277f47794c18748c08138b80
C06 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_formal_launch\EVO_R2_REVIEW_VERIFICATION.json | 656f5500917aa786edba9fc0ee65d6f498d3cf26cd9173dd4dd2ccc669113356
C07 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\relocate_old_candidate.py | 0b9c2f1765c6e3d3654960edc526acae9d517cd61f0c2e25ae6b6814adec9f19
N01 | nocode | Review decision, direct user authorization, inherited scope and future execution instructions; not a claim of unobserved target execution.
```
