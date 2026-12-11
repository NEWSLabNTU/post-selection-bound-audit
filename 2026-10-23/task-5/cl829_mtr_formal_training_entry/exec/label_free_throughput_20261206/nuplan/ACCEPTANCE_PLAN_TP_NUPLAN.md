# nuPlan 无标签账本吞吐实测验收计划（T1–T4）
Tier 1 - 若写错，吞吐读数会挂在错误权重、错误装批或不含写出的墙钟上，卡时排程用错；恢复途径：原始计时/计数和读回原件保留在 142 任务根，按本计划重读即可修正。
Action: none

管辖文本为 DISPATCH_CL829_FIRST_CHECKPOINT_LABELFREE_THROUGHPUT.md 第5节的四项性质 [C01]。检查脚本统一为 tools/accept_tp_r2.py [C02]，它读取取回到 PC 的运行目录（不含分片载荷）、launch 目录、launch 输出和发出的 launch 脚本；每行打印观测值、期望值和 PASS/FAIL/NOT_MEASURED/NOT_APPLICABLE。派单第5节要求不新增反例测试矩阵 [C01]；下表的“应失败”列优先引用已经存在的材料，没有现成材料的行写出会使检查失败的单字段情形，标“未执行”。

| 行 | 性质 | 期望值与来源 | 应通过 | 应失败 |
|---|---|---|---|---|
| T1.1 | 权重是 a0002 完成第40轮的 checkpoint，按正式路线 strict 加载 | checkpoint_epoch 40、lineage_completed_epochs 40、cl89_meta.epoch_completed 40、run_id bb2dada5…、formal config 844b1be6…、strict_load 两表皆空、checkpoint SHA 等于准入时独立读出的第40行（来源：派单第3节、a0002 谱系、formal_model_tp 的 SHA/meta 比对） | 真实运行 | 合成替身 R1：checkpoint 为空，已 FAIL（records/accept_r2_standin_R1.txt）[C03] |
| T1.2 | 开测前 06 已终态且40份发布齐全 | ADM06_BAD 为空、terminal rc 0、runner/trainer 不活、run_end_record 恰一份、40 行 checkpoint_complete 依序、40 份源/副本张量摘要回执相等；ADMISSION_PASS 先于 CHAIN_PID（来源：a0002 启动器 terminal.json 写法、observe.sh 的回执配对、派单第1节开测触发） | 真实运行 | 142 只读探针，06 第28轮时 ADM06_RC 1，五条理由齐（records/probe_adm06_a1_out.txt）[C04] |
| T1.3 | 输入是 C06 绑定的单窗无标签包，未读标签 | manifest 4a944650…、分片 c1eae6b8…、labels_read false、scientific_ledger false（来源：step0 INPUT/HISTORY 绑定） | 替身 R1 已 PASS | 未执行：任一摘要改一位即 FAIL |
| T1.4 | 真实模式、正式精度、正确设备 | mode real；矩阵乘法精度在 identity、formal config、torch 报告三处相同；bus 00000001:01:00.0；设备名含 A100；S4 合成未来字段核对 pass（来源：formal config、a0002 启动器 admission） | 真实运行 | 合成替身 R1：mode synthetic，已 FAIL [C03] |
| T2.formal…N2 | 装批与实际输出路径 | 每段 batch_size 与 BATCH_TIMES 每轮批序列：formal/N2 为 25 批 128 加尾批 56，certificate 为 3256 批 1，N1/N1b 为 25 批 128 加尾批 24；LEDGER 行数等于完成轮数；读回 match_summary true（来源：派单第4节、PLAN_TP_REAL 7fa5fb7d、窗口动作枚举） | 替身 R1 五段已 PASS | 未执行：批序列少一批或 LEDGER 少一行即 FAIL |
| T2.plan | 运行用的是登记的计划 | plan_sha256 7fa5fb7d…（来源：records/PRE_RUN_SHA_build_2.txt） | 真实运行 | 替身 R1/R2/R3 使用排练计划，已 FAIL [C03] |
| T2.id | 正式与证书动作身份一致、全部读回一致 | formal_certificate_action_identities_equal true、all_match true；证书无完成轮时 NOT_MEASURED | 替身 R1 已 PASS | 未执行：读回记录为 false 即 FAIL [C02] |
| T3.各段 | 计数单位与含写出的墙钟 | completed_input_rows 等于完成轮数乘每轮行数（不含未完成轮）；r 等于该行数除以到最后完成写出的墙钟；wall_s 不小于编辑、前向、写出之和；无完成轮时计数为零且 r 为空（来源：派单第4、5节） | 替身 R1/R2/R3 已 PASS | 未执行：把未完成轮行数计入即 FAIL [C02] |
| T4.1 | 总占卡上限 | gpu_init_begin 到进程退出不超过 2700 s（来源：派单第2节） | 真实运行 | 未执行：退出时刻晚于起点 2700 s 即 FAIL |
| T4.2 | 正确交卡 | release_apps.csv 只有表头、GPU1 memory.used 不超过 64 MiB、UUID 为 GPU1；tp.rc 已写（来源：a0002 准入见过 1 MiB 空闲） | 真实运行 | 未执行：仍有计算进程即 FAIL [C02] |
| T4.3 | 只以自身进程组的 timeout 结束 | 服务器 chain.sh 的 SHA 等于发出脚本内 CHAIN 段的 SHA，也等于 launch 输出打印的 sha256sum（来源：make_launch_tp.py 生成的链） | 真实运行 | 未执行：链文本不同即 FAIL |

本计划之外的三项属性：（1）准入的 /tmp3 余量 100 GiB、RAM 32 GiB 下限，防止写出中途盘满；（2）launch 目录与运行目录事先不存在，防止覆盖已有原件；（3）启动前 pgrep 无其他 entry_tp 吞吐进程，防止同卡双跑。三项都在 launch_tp_a1.sh 内执行，失败即不启动 [C05]。

```claims
C01 | sha | cl858_handoff_wayformer_review_4/schedule_20261206/DISPATCH_CL829_FIRST_CHECKPOINT_LABELFREE_THROUGHPUT.md | 9b8671ff4480568bd95f50f3dd45e557bd7b67a46820896bf1238af096bd0694
C02 | sha | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/nuplan/tools/accept_tp_r2.py | d9fa7dc770c9747bf2ca22eeca542d58f89ee7f27aa9c5dbc5e933b2b6f2eb60
C03 | line | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/nuplan/records/accept_r2_standin_R1.txt | 20 | contains "SUMMARY rows=19 fail=['T1.1', 'T1.4', 'T2.plan']"
C04 | line | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/nuplan/records/probe_adm06_a1_out.txt | 6 | contains "ADM06_RC 1"
C05 | sha | cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/nuplan/derived_r2/launch_tp_a1.sh | c231dfd2ac580c38d8192f9f40c6096241972f8276813dae29508da04a558d0c
```
