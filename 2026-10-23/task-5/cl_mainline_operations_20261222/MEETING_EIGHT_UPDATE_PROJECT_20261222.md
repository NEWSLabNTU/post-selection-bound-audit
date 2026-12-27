# 论文主线总表更新　Wayformer nuPlan 7b 历史投影已交付

Tier 3 - 本页只更新 Wayformer nuPlan 的输入准备和后续核验依据。原总表及 NDPNet S5 异常更正保留。无新执行授权。规范版本见 [C14]〔[C01]–[C10][C29][C30]〕。
Action: none
Kind: supplement

## 已完成

台北 2026 年 12 月 22 日，241 在 15:42:27 记录投影结束，15:47:16 取回完成回执，15:49:11 唯一接收完成。上一页的已受理状态更新为已交付。原独立比对通过的 4817 窗与 144510 位掩码仍有效。历史投影给出 4975485 个候选动作，供每颗后续正式前向按同一顺序核对。此处记录的是输入规模。论文主表没有新增结果〔[C01][C03]–[C12][C22]–[C26][C28]〕。

原行政辅助程序把进度状态的字段位置规则套在完成回执上。经冻结程序、三份原记录和两次独立核对，确认启动信息里的 placement 与两处状态顶层的值相符。保留辅助误判，没有重发站端请求或改动已发程序〔[C03][C04][C09][C10][C12][C23]–[C26]〕。

## 到下一阶段还缺什么

- 首次去程只含历史索引和获准的历史分片，共 4818 件。两方从投影回执独立计算的交接标识相符。发送时仍要核每件身份、摘要、长度和总量，接收方按原程序核验实际内容。传输、前向、私域套用均尚未由本阶段授权，标签仍隔离〔[C03][C06]–[C10][C13][C22] 166–188 [C32] 内 attach241.py 第 58–76 行〕。
- 双端已有的导入记录只能证明当时所核程序能导入。真实同进程授权、双方公件核验、同一段的双方放行、两端原始二进制通道、收存回读和闭合仍须逐项核定。中继端只转密文。首段要核两端真实退出及流结束，不能将合成试验计作现场验收〔[C08] 80–83 [C16]–[C21][C32] 内 forward142.py 第 35–53 行〕。
- 三颗正式账按新动作数估 138601090548 B。若加本次投影逻辑峰值作规划，两项合计约 146223859459 B，未计全部其他开销。保留旧历史占用估值的对照情景见 [C03]。投影峰值还包括管理件和其他输出，不能直接充作传输量。上游构建写入器的 128 GiB 限额不用于判断三颗账合计是否超限。两端按当次实际余量及未兑现承诺核准，各段单独核额〔[C03][C06][C08] 50–52 [C09][C11][C20] 44–55、77–83 [C27] 32 [C28][C31][C32] 内 writer/run_wf_dev_h5_v1.py 第 139–141 行 [C33] 84–100〕。

原补充分析登记不变，只保留三颗正式账的批准范围。仍不建留出单行证书账，不接标签，不开展逐窗误差的长期留存。NDPNet 的原 S5 仍按异常更正保持停止〔[C02][C07][C08][C15][C29]〕。

```claims
C01 | sha | T5\cl_mainline_operations_20261222\MEETING_EIGHT_UPDATE_1457_20261222.md | 71af65e6a3379562dce4b935ed5018dda2762c43dedcbe9b2c9799f292ae3444
C02 | sha | T5\cl_mainline_operations_20261222\MEETING_EIGHT_UPDATE_S5_STOP_20261222.md | 0dc7724069b041290ad64750f75b242fb7f48c4fc3ef3106bd9df0cf0d34a446
C03 | sha | T5\cl_mainline_operations_20261222\WF7B241_PROJECT_RECEIPT_20261222_r2.md | 93b5fddbf874f9eafaab4017615186d0459e84eb3b6bf3fa8d5e934fb887ab87
C04 | sha | T5\cl_mainline_operations_20261222\CLAIMS_WF7B241_PROJECT_RECEIPT_20261222_r2.txt | 2714d0e27d664abc5e4c83824784bb6d6698b157be2505a76a04cade25f377b8
C05 | sha | T5\cl_mainline_operations_20261222\WF7B241_COMPARE_RECEIPT_20261222_r3.md | 6d079d6b3c7816af6494404ae03cfd50742bee3a9c3ec605b38d906e0634c4ac
C06 | sha | T5\cl_mainline_operations_20261222\WF7B241_PROJECT_A01.md | 0f73c8c101f64202653595bd721045e7c83ba97f76a6369f56650919a2db3479
C07 | sha | T5\cl_mainline_operations_20261222\WF7B_ITEM13_20261222_r2.md | f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6
C08 | sha | T5\cl1330_keyan10\wf\approval22\issue13_r3\SCOPE13.md | 88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031
C09 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\issue_WF7B241_PROJECT_A01\accepted.json | 40aebfdd4a37941bb3a55d81360f90754b6b458ab47f3be008c1fc413fd5b801
C10 | sha | T5\cl_mainline_operations_20261222\records\wf_project_01.txt | d5f688eebd86b3178528977d31059332dd693e24d451e8d90fd7bb76a68de99a
C11 | sha | T5\cl_mainline_operations_20261222\records\wf_project_estimate_after01.txt | ddb549c7fd801f5505fd0905a116393b54b00cd682653a83f4e3e9f0cf8aa994
C12 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\records\project_accept_pc01.txt | 443e128a7114bdf069969cf4dc905aa2d4c90c702324804ca6132218cdffbb43
C13 | sha | T5\cl1330_keyan10\wf\approval22\link_pc01\history_project_admin01.txt | a944c186c320c1f8fc5447118e3cbff387dc5880104782e53afbb49b8c55e81b
C14 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C15 | sha | T5\cl_mainline_operations_20261222\WF7B_FINAL_RECEIPT_20261222.md | a958b0ad6c97a85c18504ca528068c3ded1fa877a2ffe7ed9d61a9231df8df33
C16 | sha | T5\cl_mainline_operations_20261222\WF142_DEPENDENCIES_20261222.md | cdde7f276d157efaba6711187b748596e4f8c127dfd6065e0c564453831030bc
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\pc13\join142_pc.py | 24ae4cbdb2013cb857d643024af3c1229c25e4b01b1c5e1e21412cb2a496dd19
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\pc13\ends13.py | b60b7738e569c36b2556caa9027e3d67926785c808099f155599ff1ce6719fa6
C19 | sha | T5\cl1330_keyan10\wf\approval22\service_pc01\custody.py | 78bafd20279b5064ce31dc734cd7a5a6dafb9c25f9d0c14ed0390f738b37a932
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1330_wf_channel\r2\relay30.py | 93ce833f7f938b47ee699fc11580038ab18ded9b82fcda7338c8689749f6286e
C21 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10468_10.4.42.241\stdout.txt | 1daf2b60f6f599816848d81fff8cecf83459f7e94292eecd53c1cf4312736226
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\project_pc02\project_parent.py | 18c717010ed2d21dc20129fddd6644879100d1a8a76784b779cd55ff646bd726
C23 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\launch_project.py | 20be8fee82ad2414ec430f876d6e4aaf0d3b57954a18eb0259cbaddc0ca3a83c
C24 | sha | T5\cl1330_keyan10\wf\approval22\preflight13\project_pc02\project_desk.py | 38b525fa8f7877ee4dad8bbd52272311899850fe7ddc4d5beeec609b7200cd00
C25 | sha | T5\cl_mainline_operations_20261222\records\wf_project_frame01.txt | d706df2065da1c9333aea33c7ccba9a9b456bda2c909b3764423be7bdef3078b
C26 | sha | T5\cl_mainline_operations_20261222\wf_project_review02.py | b0809defb7deb765794fb9aee174becbd7a9728d3e443aca8e0c09f76c848375
C27 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206_FIRST_r3.md | f9f284d3fc131df76d9310a76b8e46f38ad5d6927f5e809775f2e01c9c3b41c4
C28 | sha | T5\cl_mainline_operations_20261222\wf_project_estimate_after01.py | 6fdf73c08926345d6a7ff483d161cc1529671532fec1830ccce2242103e8e167
C29 | sha | T5\cl_mainline_operations_20261222\CLAIMS_MEETING_EIGHT_UPDATE_S5_STOP_20261222.txt | 6218ae5a8859ba18a363da8330fe9140a26e16c879c0cfa82017b699c5203340
C30 | sha | T5\cl_mainline_operations_20261222\CLAIMS_MEETING_EIGHT_UPDATE_1457_20261222.txt | 50671f459865c8f0bbf35b64b70267bff90aa944c6127895086274d0355da683
C31 | sha | T5\cl1330_keyan10\wf\approval22\link_pc01\capacity_numbers01.txt | 4f63acea0c15db6eccedb10f229881db90bde3e35d3b16678e33b8ee7ebc9d13
C32 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\first22_r3\COLD.zip | 14b81a33751d9ab158f248c998811f5e4b6fa9c89af2b08b265ab91c625e42aa
C33 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\split\pc22\sources\site241\parent241_pc02\project_pc01\meter_project.py | b01b6ede4c1d2bee688dbdd99134999a75bd3e7885552ef0d4bf13d94fae25ca
```
