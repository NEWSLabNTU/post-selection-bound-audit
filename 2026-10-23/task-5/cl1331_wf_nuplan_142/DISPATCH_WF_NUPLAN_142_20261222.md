# Wayformer nuPlan 留出：三颗正式无标签账

Tier 2 - 错了会白占 142 约半天，三份账要换根重来。标签没有动过，换新号可以重跑 [N01]。
Action: run ssh142.py ssh_log.py

写于 2026-12-22 18:53，统筹（Claude 会话）。收件：新开的 Claude Code 会话「Wayformer nuPlan（142）」。先调用 research-core。

## 一　做什么

三颗 Wayformer（20261006、20261007、20261008）在 nuPlan 留出集上各做一份正式无标签账，收回 241。到三份账收齐核完为止。套用、封存、接标签都不在内 [C03]。

论文要说“同一批留出录制上，换一个模型，结论还在不在”。这一格现在只有 AutoBot 一个模型读过。三份账是第二个模型能被读取的前提 [N01]。

## 二　已经有的，直接用

|东西|在哪|
|---|---|
|241 上建好、核过、投影好的历史张量，4,817 窗、4,975,485 个动作、约 7.6 GB|回执 [C07]，根目录 `/home/thsxw/wf_nuplan_7b_241_a01` [C07][N02]|
|两端共用的清单和第 13 项签署记录|[C05][C06]|
|142 上装好的程序，29 个文件，联合导入试过|根目录 `/tmp3/thsxw_wf/wf1206` [C08][C09]|
|两端的加密交换代码|241 端 [C10][C11][C12]，142 端 [C13][C14][C15]，两端共用的入口 [C16]|

T5 里 `phase.py` 有好几版。绑定的是 [C10] 这份，读代码以它为准。

## 三　还差三件，由你写

绑定清单里的源码一个字节都不改。新写的放在清单之外。

1. **Lab Drive 管道。** 现成通道只要四个动作：读 n 字节、写、冲刷、关闭（`relay30.py` 第 86–116 行 [C17]）。落盘写法照 12 月 18 日搬 DenseTNT 账本的那支：密文写成带序号的文件，落稳后再放一个空标记，对端见到标记才读（`vault.py` 第 52–62、77–93 行 [C18]）。那支写死了主机名、三段固定的收发次序和 1 MiB 帧长，只能照写法，不能原样搬。通道每 4 MiB 等一次回执，所以等待间隔要比原来的 0.8 秒短得多 [C18][C19]。
2. **两端的 service 对象。** 两端入口已经写好，缺的是传进去的这个对象，要提供什么都在 `ends13.py` 第 15–61 行 [C16]。公钥照原设计走两台各自的 SSH 口互换。
3. **142 的阶段运行器。** 142 上现在没有。检查项与 241 的 `phase.py` 第 60–78、95–173、211–223 行同等：同一清单、许可、前序回执、单次锁，以及 access、done、stop 三种回执 [C10]。另要提供 `forward142.py` 第 11–27 行要的显卡实测值 [C20]。放在 142 的 tmux 里自己往下接，不靠本机：收历史，然后 06、07、08 三颗前向。前一颗退出码不是 0，或者没有 done，后一颗就不起。

pc03、pc04 那套传输服务方案不做了，不用读。

## 四　先走通，再交我看一次

用上面三件程序本身，只换根目录、清单和数据，在 241 和 142 上从头走到尾，先后次序与正式相同：去程一份，三颗前向，回程三份。

- 数据用开发集的无标签历史，取登记的 100 个测速窗。142 上 `/tmp3/thsxw_wf/cl788` 下有开发缓存和三颗开发正式账，07 那份的位置和摘要见 [C21]，06、08 在同一层的 `seed_20261006/formal`、`seed_20261008/formal` [N02]。241 上若已没有开发缓存，就从 142 取这 100 窗过去。
- 三件程序一写完就把路径给我，我边读，你边走查。走完再正式交付一次：走查记录、第五节五条的结果、实测每颗前向和每份回程要多久。
- 审完我一次放行去程、三颗前向和三份回程，中间不再逐段等我。回程可以和下一颗前向同时进行。

目标是今晚 23:00 前走完交付。收到后先回三行：摘要核对结果、两台能不能连上、你估计几点交。

## 五　验收

|条|要成立的|保护什么|改一处就该拒的例子|
|---|---|---|---|
|W1|收到的文件逐个等于发出的|前向吃的就是核过的那一批|密文改一个字节；少一个文件|
|W2|100 个开发窗在同一张 MIG 上重算，三颗的六路轨迹、概率、首选与存档正式账逐位相同|留出账与开发账出自同一数值环境|一个坐标改最后一位|
|W3|每段跑一次，前一段没成功，后一段不起|一次性登记|前序回执的摘要换一位；已有 stop|
|W4|每颗 4,817 窗、4,975,485 个动作，六路轨迹和概率齐，两端回执一致|三颗同窗、同动作|少一窗|
|W5|没有打开标签、H5 里的未来段和留出场景原件|盲态|读取记录里出现这些路径|

W2 不符就停下报我。这是科学问题，不要自己换库、换精度、换卡去凑。

## 六　数值环境，一项都不由你定

- 主机、MIG 实例、驱动、模型、精度、每批 128、批内次序，都按 `forward142.py` 里写死的来 [C20]。
- 允许共卡，显存够就跑，不等空卡 [C04]。
- 不往 `/home/thsxw/cl464/venv310` 装任何包。传输要用的加密库按 `dependencies142.py` 第 40–86 行从系统目录逐个载入 [C15]。

## 七　读代码时看到的坑

- 传输进程和前向进程必须分开。前者要求看不到显卡，后者要求看到指定的 MIG，还要一个 CUBLAS 变量（`dependencies142.py` 第 65 行 [C15]，`forward142.py` 第 17 行 [C20]）。
- 三颗前向不能并行，后一颗的许可件里要有前一颗的 done 摘要（`prior30.py` 第 47–52 行 [C22]）。三份回程也要按次序，后一份要前一份的收讫回执（`attach142.py` 第 60–61 行 [C14]）。
- 241 端的程序要在 tmux 里用隔离模式启动（`phase.py` 第 95 行 [C10]）。
- done 和 access 多一个键或少一个键，241 都会拒收（`prior30.py` 第 54–58 行 [C22]）。
- Lab Drive 上的目录权限显示为所有人可读写，所以除了密文，什么都不要落上去 [N03]。
- 142 与 241 不在同一个 VPN，不能直连 [N02]。

## 八　停下，还是自己处理

自己处理，事后记一笔：脚本报错、路径、tmux、盘位、等待间隔、SSH 断线、Lab Drive 断线。Lab Drive 断了，前向不受影响，继续跑。传输停住，恢复后重传。绑定程序见到这一段旧的 access 或 stop 就不肯再起（`phase.py` 第 160–161 行 [C10]），所以重传前把没成的回执和半截文件整体挪进同根的 `failed_01` 目录，只挪不删，写明原因。

只有五种情形停下问我：W2 不符；要改绑定的源码或数值环境；要碰标签；要删东西；前向自己报错退出。

提交闸只因缺标注拒了你自己的草稿，属于工程问题，补上标注再过一次，保留被拒的回执。其余照核对纪律 v4 [C23]。可以用子代理，它的结论进交付之前要由你存档的脚本重算。

## 九　授权

负责人要在你的会话里亲自发一段授权，写明改走 Lab Drive、断线可以重传、两端都由你操作。没有这段话，就做本机编写，不登服务器写东西。

收到后把原话逐字存成 `exec\OWNER_WF142_01.txt` [N01]。

许可件沿用 241 已用过的格式 [C24]。固定字段由我在放行件里写死，前序摘要由你的程序从上一段回执里读出，不手抄。密文留在盘上，全部收完以后再统一请负责人批删除。

## 十　交付

都放 `T5\cl1331_wf_nuplan_142\exec\`，一份 Markdown，末尾带 claims 块。路径和 SHA 放在同一个代码块里。

SUPERSEDED-OK ssh_log.py 日常入口就是这支；ssh_log_cl447_s15.py 是 CL447 的专用变体，多放开两个可删目录，本任务不用

```access
READ | pc | T5\cl1331_wf_nuplan_142
READ | pc | T5\cl635_skills_release_active
READ | pc | T5\cl958_reviewer_tools_v6
READ | pc | T5\cl1330_keyan10\wf
READ | pc | T5\cl_mainline_operations_20261222
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1323_dense\b3\AB
READ | pc | T5\wayformer_posttraining_ports\policy31\cl1206_7b
READ | pc | T5\cl788_wayformer_ledger_stage_b
READ | pc | T5\cl471_wayformer_training\remote
READ | pc | T5\cl131_post_seed2_tools\phase_b
WRITE | pc | T5\cl1331_wf_nuplan_142\exec
WRITE | pc | T5\cl471_wayformer_training\remote\ssh142_log
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
RUN | pc | T5\cl471_wayformer_training\remote\ssh142.py
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | pc | /home/thsxw/cl464/    # 包装脚本允许删除清单里的字面量，不是本机路径
NOWRITE | pc | /home/thsxw/cl464/    # 两支包装脚本写的是各自的日志目录
READ | pc | /tmp3/thsxw_wf/    # 同上
NOWRITE | pc | /tmp3/thsxw_wf/
READ | pc | /home/thsxw/cl131/    # 同上
NOWRITE | pc | /home/thsxw/cl131/
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/    # 同上
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
READ | 241 | /home/thsxw/wf_nuplan_7b_241_a01
WRITE | 241 | /home/thsxw/wf_nuplan_7b_241_a01
WRITE | 241 | /home/thsxw/wf_nuplan_7b_walk_*
WRITE | 241 | /home/thsxw/labdrive_home/CL1331_WF_*
FORBID | 241 | /home/thsxw/wf_nuplan_7b_241_a01/native
FORBID | 241 | /home/thsxw/cl999_heldout_build
READ | 142 | /tmp3/thsxw_wf/cl788
READ | 142 | /tmp3/thsxw_wf/train
READ | 142 | /home/thsxw/cl464/venv310
WRITE | 142 | /tmp3/thsxw_wf/wf1206
WRITE | 142 | /tmp3/thsxw_wf/wf1206_walk_*
WRITE | 142 | /home/thsxw/labdrive_home/CL1331_WF_*
```

```claims
C01 | exec | T5\cl471_wayformer_training\remote\ssh142.py | 03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d
C02 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C03 | line | T5\cl_mainline_operations_20261222\WF7B_USER_20261222.txt | 5 | contains "本次批准止于无标签封存"
C04 | line | T5\cl1330_keyan10\wf\approval22\issue13_r3\SCOPE13.md | 66 | contains "允许共享，按当次需要核实可用显存，无空卡条件"
C05 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\install01\FUTURE_INVENTORY.proposal.json | 7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502
C06 | sha | T5\cl_mainline_operations_20261222\WF7B_ITEM13_20261222_r2.md | f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6
C07 | line | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\issue_WF7B241_PROJECT_A01\accepted.json | 1 | contains ""windows":4817"
C08 | line | T5\cl471_wayformer_training\remote\ssh142_log\3265_10.2.15.142\stdout.txt | 1 | contains ""files":29"
C09 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3266_10.2.15.142\stdout.txt | dc4cd3363db28dc4fca37d4716b59e5d0b5be0a04cae9c20d10fe5d484c37c27
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\phase.py | 0e5b94b219a6e4971a8fdb0c57658ecc47931c892b3ea6160ca9daa7923263fa
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\bind241_r4.py | 6cb0ceb9c8ac2d0ada718e6bcf5d824376ac6125af9aaf874143d5100bdefa7e
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\service241\bootstrap241.py | e595d37c1807cc93af81d646da1c5d3ab43f557ac2618e38afabecb26b96adf0
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\endpoint142.py | 6e319b5c46515043eae3ffe6af8457b58526ef8174ae42dba885e0278645813c
C14 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\mig142_pc_r1\site142_r2\attach142.py | 7faead7c1ee838394f67381e432df84890876c876c39bc14d44964ab24908549
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\service142\dependencies142.py | 16581843df098a85c02b5029443b13a5312cbb6a4149a85e4334133f72f86a46
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\pc13\ends13.py | b60b7738e569c36b2556caa9027e3d67926785c808099f155599ff1ce6719fa6
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\relay30.py | 93ce833f7f938b47ee699fc11580038ab18ded9b82fcda7338c8689749f6286e
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1323_dense\b3\AB\vault.py | 77861ee14def26a0a3111f4598248f4af94592f70d7134edeecebd1ed23f56e1
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\channel30.py | 207 | contains "r.GOT"
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\mig142_pc_r1\joint_lf\forward142.py | e37f483ba6d8101e3b8584fdcba9449e9e1ed4787fce623b6f3f55cf3311ca88
C21 | line | T5\cl788_wayformer_ledger_stage_b\records\S07_FORMAL_AVAILABLE_BINDINGS_20261205.json | 57 | contains "/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/formal/INDEX.json"
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\prior30.py | ba718851af19bcb148a6c0180ef2d00db0e0ae116cbce8b1825ea65ccbaa7d88
C23 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C24 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\issue_WF7B241_PROJECT_A01\permit.json | d0352aca8c6a6e960d0eed392f9ba7ea027247f5286154242ffb626ac6a1a924
N01 | nocode | 分级、用途和代价的说明
N02 | nocode | 服务器目录和网络分组，执行方第一步在站上核
N03 | nocode | 142 第 3241、3242 号读数里目录权限显示 0777，执行方第一步复核
```
