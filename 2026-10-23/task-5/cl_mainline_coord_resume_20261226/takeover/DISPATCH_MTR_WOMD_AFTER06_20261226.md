# MTR WOMD 06 核收及按原批续接 07、08 与合并 [C16][C98]

Tier 3 - 后两颗打开标签后不可恢复。保留原放行件、本次实读和原批示四处条件。一次受理不明均不得重发 [C16][C20][C63][C74][C92][C98]。
Action: truth-read parent41.py
台北 2026-12-26 22:00。沿研究规范版本表、原分工、已签更正件和负责人原十三句。统筹按委托核收及排班。只接前单交还后的同号后半程。此单不能代替负责人原批，须统筹另行交还 241 独占时段才可接站 [C16][C17][C20][C27][C41][C49][C81][C104][C105][N01]。

## 核收和边界 [C100][C124]

原岗底单、前序授权和结束核回已核。统筹独核原 64 件、22 份本机记录和第 12705 至 12715 号行政链，原请求字节按包装器换行差核，命令与原双流、时序相符。第 12713 号在台北 21:15:18 已见 06 的 F_product，所记为见证时刻。06 在 20:32:27 首次开标签，在原批有效期内，只开一次，未重读。21:29:46 结束。最后 EXIT 为 0，末次 CHECK 首行过门，末行为 F ACCEPTED, C accepted，HANDED 的 acceptance 为 0、judged 为 none、open 为空。三件旁证 F_decision、F_gain、F_pick 均有封存标志，无相应告警。第 12714 与 12715 号及共用访问日志第 160、161 行互相对上。扫描是原请求与本机工具的直接检查和人工补记。核收限于行政件和受托原检查，不声称读过研究结果、全程命令或复算了真实值 [C16][C29][C63][C74][C76][C92][C98][C100][C101][C102][C103][C104][C105][C106][C107][C108][C109][C122][C123][C124]。

## 续接指令 [C16][C63][C98][C99]

1. 原 241 岗以原手册全七节及原计划 R1.P4、P8、P9 执行，先核第 0 步、同机账户、当班、无撤回、无并发、未有本单占号或重复读。保留十二个依赖目录，不与同盘重载、备份、nuPlan 争用。接独占时段后以原口 [C12] 一次核 [C59]，600 秒，原八核禁卡、无 FIRST_READ_PACE，核盘、换页与内存。沿原排期两盘各至少 20 GB、内存可用至少 24 GB，盘重载或编译占满先报。原 [C67] send 以文件名、请求摘要、未用序号及载具自身摘要核双流和真实退出。发 [C03] 0003 只核分片元数据，[C04] 按 12691、12706 和本轮三帧逐本复比十二本计数及总字节，未通过则不发后续。共用开始行仅核原件，不再写开始行 [C03][C04][C12][C16][C39][C40][C59][C63][C64][C67][C74][C85][C92][C100][C101][C120][C121][N01]。
2. 以上全符且仍可连续值守，按 [C67] 交 [C69] once 一次。原入口复核原放行件、全部免标签回执与阈值、06 父端 complete 和 rc 0、四处交接、07 与 08 未占。只准同一 tmux 入口 P all 跳过已完成段，顺序为 07、08、joint。首读只由原程序按原件接触原绑定和本颗标签、落原记录与交接，合并只按原件读已交记录。不得重起 06、换放行件、换根或另给 all，不增加新的研究量、留存、人工开表、重读、删除或推送 [C16][C20][C29][C31][C32][C33][C34][C51][C52][C53][C63][C65][C67][C69][C74][C81][C92][C98][C104][C116][C117][C118][C119]。
3. tmux 提交只证受理，立即按 [C112] 0001 核 07 原父子与八核并接续 [C111]，原长口 540 秒每五秒采样，事件即返，立即接下一段。整串即时口 [C110]。该两口各自从首个未用四位号依次使用。按手册连续看到 08 的 F_product，07 主件封存后仍连看。07 结束转 08 时先核 [C113] 0001 实启并保持看守。逐颗实封、真退和合并时点都报。各步起止和非连续期中间至多隔半小时。五分钟失联规则仅续看，不重发生产命令。事件、停点、超一小时无新封存、旁件告警按原文报，原授权手册与十三句优先。需要专口回话先交原证，不代答 accept 或 end。场景扫完至主结果未封停住，保进程、只报步骤和类别。07 退出 0 但交接有异常而父端已接 08，立即报并继续看守，不干预原作业 [C16][C29][C30][C31][C63][C67][C74][C98][C99][C110][C111][C112][C113]。
4. 原岗对各颗实际结束以 [C114]、[C115] 各 0001 及查看器核四处、旁件和原摘要。按手册第六节分别追加共用访问日志结束行一次并读回，不耽误连续值守。每颗的实际状态按手册填，不拿查看退出作子进程退出。合并核 joint 步退出和行政验收码，区分验收 0、2、3 以及实际缺项。未能从行政件确认者明记未证。失败保留原件按十三句报，不以退出 0 推断补表全齐。未启用独立重算或补页读取。附第 0 步、前提、命令扫描及未覆盖项，真实身份与行政回执交统筹。手册与原计划已有证据沿用，不加生产反例 [C16][C29][C31][C46][C47][C63][C74][C82][C83][C84][C86][C87][C94][C95][C98][C99][C110][C111][C114][C115][C116][C117][N01]。

SUPERSEDED-OK ssh_log.py 续用 [C12]，不用另一任务的 [C13]。

```access
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/ # ssh_log.py L11-12 guard constant only, L40-59 logs locally [C12][C99]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/ # ssh_log.py L11-12 guard constant only, L40-59 logs locally [C12][C99]
READ | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc
WRITE | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
RUN | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\compare_shards.py
RUN | pc | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\carrier26_r2.py
READ | 241 | /home
READ | 241 | /mnt/evo
READ | 241 | /proc
READ | 241 | /home/thsxw
NOWRITE | 241 | /home/thsxw # parent path only, dedicated RUN below [C31][C98]
READ | 241 | /mnt/evo/thsxw
NOWRITE | 241 | /mnt/evo/thsxw # spare_root parent only, parent41.py L48-51 uses the named spare below [C31][C99]
READ | 241 | /usr/bin/python3
READ | 241 | /home/thsxw/mtr_womd_first_read_5/code
READ | 241 | /home/thsxw/mtr_womd_first_read_run1
READ | 241 | /mnt/evo/thsxw/mtr_womd_first_read_run1_spare
WRITE | 241 | /home/thsxw/mtr_womd_first_read_run1/parent.txt
WRITE | 241 | /home/thsxw/mtr_womd_first_read_run1/root
WRITE | 241 | /mnt/evo/thsxw/mtr_womd_first_read_run1_spare/mtr_womd_first_read_run1
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
READ | 241 | /home/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209/INPUT.json
READ | 241 | /home/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209/SELECTION.json
READ | 241 | /home/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/stage0/windows.jsonl
READ | 241 | /home/thsxw/mtr_formal_241/mt_cl1308_a02/20261006_pair/CLOSED.json
READ | 241 | /home/thsxw/mtr_womd_label_free_4/files_20261006.json
READ | 241 | /home/thsxw/mtr_formal_241/mt_cl1308_a02/20261006_pair/out/fit.private
READ | 241 | /home/thsxw/mtr_womd_label_free_4/origins.json
READ | 241 | /home/thsxw/mtr_formal_241/mt_cl1308_a02/20261007_pair/CLOSED.json
READ | 241 | /home/thsxw/mtr_womd_label_free_4/files_20261007.json
READ | 241 | /home/thsxw/mtr_formal_241/mt_cl1308_a02/20261007_pair/out/fit.private
READ | 241 | /home/thsxw/mtr_formal_241/mt_cl1308_a02/20261008_pair/CLOSED.json
READ | 241 | /home/thsxw/mtr_womd_label_free_4/files_20261008.json
READ | 241 | /home/thsxw/mtr_formal_241/mt_cl1308_a02/20261008_pair/out/fit.private
READ | 241 | /home/thsxw/cl1286_mtr06_gpu0/certificate
READ | 241 | /home/thsxw/cl1284_mtr06_gpu0/formal
READ | 241 | /home/thsxw/MT_CL1330_ORDER_HIGH_06/formal/ledger
READ | 241 | /home/thsxw/MT_CL1330_ORDER_HIGH_06/certificate/ledger
READ | 241 | /home/thsxw/cl1341_mtr_ledgers_from139_20261223/07_C
READ | 241 | /home/thsxw/cl1341_mtr_ledgers_from139_20261223/07_F
READ | 241 | /home/thsxw/cl1341_mtr_ledgers_from139_20261223/07_O/ledger
READ | 241 | /home/thsxw/cl1341_mtr_ledgers_from139_20261223/07_O_CERT/ledger
READ | 241 | /home/thsxw/cl1341_mtr_ledgers_from139_20261223/08_C
READ | 241 | /home/thsxw/cl1341_mtr_ledgers_from139_20261223/08_F
READ | 241 | /home/thsxw/cl1341_mtr_ledgers_from139_20261223/08_O/ledger
READ | 241 | /home/thsxw/cl1341_mtr_ledgers_from139_20261223/08_O_CERT/ledger
READ | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/converted
READ | 241 | /mnt/evo/thsxw/womd_probe/raw/causal_labels.tfrecord
READ | 241 | /home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json
READ | 241 | /home/thsxw/cl131/cl196_womd_stage0/compiled_proto/causal_labels_pb2.py
READ | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
WRITE | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\shards.sh
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\watch\look41.py
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\parent41.py
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\seed41.py
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\pc_prep_1226_b\admin241.sh
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\look_all0.sh
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\look_all540.sh
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\active07.sh
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\active08.sh
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\close07.sh
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\close08.sh
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\joint41.py
RUN | 241 | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\after06.sh
```

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\CONDITION_CHECK_MTR_WOMD_FIRST_READ_20261226.md | df0e08b99d719ec590dba8884f7035437ea868abd6ddb777b77a9e19c3bb56b0
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_WOMD_241_PRELABEL_20261226.md | 8fedaf1fc4ecc02953b558450d08be82ff0f79f88db98b19ca9563a1cf4eb53c
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\shards.sh | fbbf78e4df21334efeb6adfe65211a2f5aa4e584b2258ba46b16b7edc9f9c74c
C04 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\compare_shards.py | 8ae97d0377c3302071df9125674d1591d954711ce07b378c046d5114280cb3a6
C08 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_WOMD_241_PRELABEL_20261226.txt | 97af05c1cfe5394d121a771fce7886862f2f34cff996764dbefc02ea7ac5905c
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\receipt_prelabel.sh | 55c43e0bb787d72488dc295b20a6d9282048d4af77497db2981916853cfe7c47
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\look0.sh | aaaae4aab781844ac75ac191d31ca22f9fa2df0c9c19e6df3b4b6895c7028049
C12 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log_cl447_s15.py | f899ef3f25e8886589de4f9c46bcf314e0f6d0c2ed6e34c6cc74233a57cec5bc
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\look540.sh | cca534bc02ba327e586475541b387c9d857443c1be0666fc1ed5b073ace676bd
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\pre_end26.txt | cfe5ca5d5a04b5bfab6f439865e43ee54c3ca1146677c7619ea46c4e78944b02
C16 | sha | T5\cl_mainline_owner_mtr_womd_20261226\OWNER_RULING_MTR_WOMD_20261226_1421.md | c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3
C17 | sha | T5\cl_mainline_owner_mtr_womd_20261226\CLAIMS_OWNER_RULING_MTR_WOMD_20261226_1421.txt | c0344f1a7c75782e7ebe519182742b7c30e7a614a480dc0735458c8acbc9391a
C18 | sha | T5\cl_mainline_coord_resume_20261226\takeover\TAKEOVER_RECEIPTS_20261226_r2.md | 195cba5bc8156b06031c919c6c0c3743a4de504845328d147b53318ffa4f0246
C19 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_TAKEOVER_RECEIPTS_20261226_r2.txt | 6e07d5dfcf603d6401219cc152f09b1867fea35a5ac7beb2c0c4e326fde10e89
C20 | sha | T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md | b0fa36a346192385139e420d2ecefbf25c1aa9f05e32ab2ec5924ddda44c2be0
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C29 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\watch\look41.py | 3f10cc3920c6a44b0ecee43ec3f4d73b1045ae4f52e31da0a6a37efb4c48d4f1
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\watch\answer41.py | c64d02a4929464b79d094e636ee1d9d5628f8527c9aaca35a7e92687d6796ce6
C31 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\parent41.py | 95356fcb8fbe3397730eed710829b9d09b74dc39af7e775e68992b959274ccc1
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\release41.py | a96a48572ff818ffbcdb1c61b65ebc0faa6ba147412514777fa5982dd9a09787
C33 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\seed41.py | 19a0a0d1b144eb0c2cb31f83a6b011029002f0159a5775314099b05f061eab76
C34 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\prelabel41.py | b1aab53ca9d5c12e1512463212bf65e781c3bc1149f0281795a6ae643ef8f096
C39 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12691_10.4.42.241\stdout.txt | f5ea4c0c0a99e6b4870f48433c43ec9a78afb503fee48b16927f9b2343d924df
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\base12691.txt | 32b4847e8fa8c685b707db17d50e34019ada2580c0aef0cc4f761ad1f7f1895a
C41 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C42 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\pre_end26.py | 565155e9796c02691a8a406f37cf06a7f2b2dee11616fee08af9149d98de95ce
C43 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_prelabel_start_241_26_01.txt | aac9030d18c5e20f426acad3d4b0edd6f9731da1b5baf6e8eb3f4eb65a931977
C44 | sha | T5\cl_mainline_coord_resume_20261226\takeover\audit_prelabel_start_241_26.py | ee3c5d493d02ab1b40537a8c8c71b6aeec4a6ba01f4e48237a4c33272ae8c531
C46 | sha | T5\cl_mainline_coord_resume_20261226\takeover\review_prel_and_carriers_26_r2.py | 178b14adb775d5e5afd38ca021ce5d7a618ace5df336a6f1fada33d6c20e3ac7
C47 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\review_carriers_02.txt | 7024caf23709fe3b2d4a69748fa6927a25cdc8cad2a8a43727cd290036682fbc
C48 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12703_10.4.42.241\stdout.txt | abeb509b795e2925743fe733c3e49ae158307fc2a774ddff3d6209ca86c82cfb
C49 | sha | T5\cl1347_coordinator_20261226\HANDOVER_TO_CODEX_COORDINATOR_20261226.md | 07a108e8a30ffd4f92bd0712907a2e15696e4ec3fa5498996655a41254edeaa1
C50 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12703_10.4.42.241\meta.json | 2db6e8eae2e85054ad549b2f0b95fb08d8979cf953471a02d3883aa7a487b4ad
C51 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\labels41.py | 6e7cea0feade8c2a11d8e4adf8f4f11e5c01b3ff9b39df105972c41e376bfbb5
C52 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\common41.py | afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38
C53 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\ledger41.py | 94bdfa52393123cb3730429c1db79975fe2de49d24c7aecf758e79dd6db6eb24
C54 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12704_10.4.42.241\stdout.txt | e3565883b905506d6248f270764d6839be207de8f78ce52f6ea0014d8097570f
C55 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12704_10.4.42.241\meta.json | de0e218ed56a033d02b2b24d9371d9ff21ed1fe9c7a2c13abb0eaf814d00526c
C56 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12704_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C57 | sha | T5\cl_mainline_coord_resume_20261226\takeover\review_pre_end26.py | e357e22286a3b816edae2cc20261c7d3026528b3eb4fa8324008b8fb8b5812fa
C58 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\review_pre_end26_01.txt | faddbc47d1253130805b4e6c653f73f8b03fc14ccff2774ee68b6b1dfe46e81c
C59 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\pc_prep_1226_b\admin241.sh | b95a92b251e1dd83cb2602b0281c77a6b6cf0602819f41184e83c39a0b66bc99
C63 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PLAN_RUN1_WATCH_CONTRACT_20261226_r2.md | f82417f386766cae44d6f8de3196c51ef5f7d69d02249c3dfc12434aebd97f4f
C64 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PLAN_RUN1_WATCH_CONTRACT_20261226_r2.txt | 63ac96560e06eaf671ccca61e1ef41f52902e403ca18c3a579821f833a6573ca
C65 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\measure41.py | 9d6cdfeff5df230b3380304bd2815e3de295148190ae4c50acb780f4103fce3f
C67 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\carrier26_r2.py | f74b2efbf96230118428301fca1eaf446010cded0e5dfe3259ddeef95587f228
C68 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\single06.sh | efba13291fa9da6932f22bb09f0eedcf745f92e67d3ede98dcddbf044f2d899d
C69 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\after06.sh | 940a41ae501e946f9ee73a8c7383b84b7bb50049717ae952451b4d94e15e6f16
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md | bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952
C75 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\active06.sh | 476da6f311e6566e371d672ca3bc438ddde071814454becb6c4a4e5d7eb51b50
C76 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\close06.sh | 7056b5b08df4c4af54b69c263926db282a6978917f5b09af6334384f359fd9e7
C81 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DESIGN_MTR_WOMD_EXECUTION_20261226.md | 3593c68dedc3adc9e217e3834de13b9cbf49d20848b80a381a5c68f702cc1034
C82 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\plan_dry26.txt | aac6a942b7d7373d83996ae80f925fd78eca375022420734b06cf49547285dd8
C83 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\dry26.py | 61f4f8828ee694d0a8d0af1bf89d073cb83d546957d583449f13d94dea4ecc75
C84 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\dry26.txt | 24afdc910882d6934da44e226ea97c152e0a5fe5e8e52538eb0510f471649d5b
C85 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\PC_WIRE26.tsv | 952d1f7742587a766523f348ebef14acff121d5e2c8f67a9eadca9c405cf5c33
C86 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\main_mock26.py | 1320db36292528146a54df021e47bde5cd2b1407219750b3f3f9c802e4e8758c
C87 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\plan_main_mock26.txt | a36fafb654ae5d6bf67e4de2f20c0d765ab9341bb2b3d9af7867a71d24baaffa
C88 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_WOMD_PC_RELEASE_20261226_r3.md | 95a05fb3fdc1a9cf1107b779fafd94042b7f598f9387923d1e334609da1bb8c3
C92 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\RELEASE.json | c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9
C94 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\main_mock26.txt | 51191ccd1909b3b27aa821bf320452141d830d134d470b5e15967d2d72cc7171
C95 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\pc_index26.txt | 9aed0b0ddc8eb6983834528bd06170714d17472764a0218194372b0795cac5e2
C96 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_release_pc_01.txt | 309c8e2c81f6a92acfa4bb9a0ef85f2cb907bce97c43b722daf82ce7e9a5b4c3
C97 | line | T5\cl_mainline_coord_resume_20261226\takeover\PLAN_RUN1_WATCH_CONTRACT_20261226_r2.md | 16 | contains "R1.P6 "
C98 | line | T5\cl_mainline_coord_resume_20261226\takeover\PLAN_RUN1_WATCH_CONTRACT_20261226_r2.md | 18 | contains "R1.P8 "
C99 | line | T5\cl_mainline_coord_resume_20261226\takeover\PLAN_RUN1_WATCH_CONTRACT_20261226_r2.md | 19 | contains "R1.P9 "
C100 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\s06_provenance.txt | 1ed0f7cc221a43d2e0db36629793caf79021c05439dae24fcc3814ac5d0d6c09
C101 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\s06end_readback.txt | 4072e5bb9f05267a48ecdd56902d688e5227f46c4c1c9975016e1bc70c65e29e
C102 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\s06seal.txt | 7c9643914f7ecbfe262377411c5086654dffde79b869154efd049a631b0c72bc
C103 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\s06close.txt | 6c28df706b7d3c4c4adfbb60063a0a42dd2f21e85799b55c77bf6ff7feab626a
C104 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_WOMD_SINGLE06_20261226_r2.md | fbed8c453aa7704d7d8204250d61e199d454aa90b2d14fbcafd1e60e0a632f76
C105 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_WOMD_SINGLE06_20261226_r2.txt | 6d13337edbff15b9c8a6bbc0b1a19bd658226883413f19a45dd87b14e62133f2
C106 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12713_10.4.42.241\stdout.txt | 4844774d5ef145b4f4e01d65fb46e6567eda6ea38b8f5d0411a066703ff150e1
C107 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12714_10.4.42.241\stdout.txt | 72cd61d9eed3440cb8c1c64146716edd45943cd294642505d05c97c68447eb25
C108 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12715_10.4.42.241\stdout.txt | be5d9df9400429be81a65ad51130fa0c132e5d0d9fb222dbaf93c6646332383f
C109 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12715_10.4.42.241\meta.json | 178825d19f3ad8382149d54c35a2bb54ddf2df3f269ce7b6fdca32a2e086e2f5
C110 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\look_all0.sh | c24fc70fee5df3ed1fbaf8bab78809cbc94ddf906b7868b979d29b7a514adc59
C111 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\look_all540.sh | 5abd4fbeabe68a3e02abdd0f4f2ebd5725af7bf62b1bf32e9a4f1da544ff948c
C112 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\active07.sh | 4040209770bec8c5d2b6a8dcfa1baa5b2726d35b2984580761383b236c878163
C113 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\active08.sh | 67fa0ac56aedce648e4bda58a99ca7653240ed946f750df97e2fd807ce9d8077
C114 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\close07.sh | 0548ac00f8a86a2050e955db4aed9873bd8cac6e5f2003fc8b0fd9c96408335c
C115 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\close08.sh | 37d625fb8a4b50df4bb96ba4c2f0e566a20295fcb400d768b45c1ba5015590d1
C116 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\joint41.py | 0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92
C117 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_extra42.py | 9bbc897a9018207391198bcdcc905bc16d48f96cb6edf85bc091515c2427dbe0
C118 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4
C119 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510
C120 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12706_10.4.42.241\stdout.txt | d3d5cc2dfa31a3afbafedcc4b81f558b020838ba94fc32dcca4eb887d610728f
C121 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records\compare12706.txt | 789871551a0164b0fb11e53e553fa12292b2e2c0e1f5ebf16fb5eb6480ead49f
C122 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12713_10.4.42.241\meta.json | 6b6e2340b6742fcffeb0b84348d40fa2e38d6b92445787f918b9085346d1d3fc
C123 | sha | T5\cl_mainline_coord_resume_20261226\takeover\audit_mtr06_completion26.py | 787db6c739b064ce9095f63cc2285cfe90d0ae5c0428a18f9acefb650fa03bd8
C124 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_mtr06_completion26.txt | e36a42232c80044d55598069767e24572a64065fe527ba05284cf59047dbba66
N01 | nocode | 统筹按原委托核收排班和错时交接，原科学、例外及负责人权限不变。
```
