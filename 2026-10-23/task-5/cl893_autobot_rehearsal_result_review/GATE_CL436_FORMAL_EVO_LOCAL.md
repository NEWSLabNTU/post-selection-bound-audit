# CL436 · 正式入口的本机准备审查

Tier 1 - 本地核对候选外入口；本记录供正式访问前材料使用。
Action: read-only

接受本机准备。依据负责人已确认的裁定核对 CL298 的容量专项 WALK / EVIDENCE。交付回执第 2 份末行为 PASS，绑定本次收到的报告。最终材料引用已确认裁定即可，原交付的 C01 指向确认前的准备说明。[C01][C02]

- 入口在委托原入口前检查 environment.py 和 entry.py 的来源字节，导入同一环境模块，确认原值 70,000,000,000 后，仅将候选模块的 EVO_RESERVE 设置为 20,000,000,000 字节。它还设置导入搜索路径并输出带 PID 的行政记录。原参数留给原解析器，原 Writer 与预算检查保留。参数和退出码的运行证据来自执行方的替身，Linux 现场尚待绑定。[C02][C03][C04]
- 独立读取本地 dev35.tar，核对归档摘要，将全部 99 个普通文件逐项与成员清单及本地候选文件比较；逐项相符，包含两个冻结核。入口独立于候选，实算入口摘要与交付相符。[C03][C05][C06]
- 每颗及 joint 独立启动。后颗环境容量拒绝在其自身首次状态写入及访问登记之前；首颗若已读，其占用及产物保留，控制器停止全轮。不能续后颗、换根恢复或再开 joint。容量原因只有在相应现场证据能区分磁盘预算、EVO 与内存时才具体归因。[C02][C07]
- 当前可结案的是 20 GB 入口的本机准备。正式前置材料仍需绑定实际部署目录及完整成员、独立入口、解释器、正式运行参数、可写位置和两盘设备及余量。正式获准启动后按阶段将进程内生效值与该子进程 PID、启动历史和退出回执相配；无需为取得这项证据提前启动正式读者。共享日志排队及正式访问由负责人另行决定。[C01][C02][C03]

阅读范围包括容量专项报告、回执、入口、本机核验 JSON、成员清单及归档、原入口参数与发布清单检查路径。未执行候选，未连接 241 或读写访问日志。[C02][C03][C04][C05][C06]

```claims
C01 | sha | cl893_autobot_rehearsal_result_review/RULING_CL436_FORMAL_EVO_RESERVE_CONFIRMED.md | 8ac64e3ad1ca0d778915e0244948b872e76e3c6c33594ac8876b11ddc053ac72
C02 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_preaccess/CL436_FORMAL_EVO_PREACCESS_WALK_EVIDENCE.md | 5b42c29ed84107579d551af3f997d86dc54702d4b29d0fc4ab809f4f7e12d60e
C03 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_preaccess/formal_evo_entry.py | 604a5dbc74adc67453be7521f88836491fd727a03ac2bc8bfa5718badb8aabee
C04 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_preaccess/LOCAL_EVO_PREACCESS_CHECK.json | 403aec0504db32f5a1a556f5ba28fc07c0d02869092ca4c14352b3409ac81316
C05 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35.tar | c2c407d71645e205cc03079e24e3e48a199d9089a48c16419fca93015d6acd4b
C06 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35.tar.sha256 | 09dfa22b1b0ca5369482bf7ed26f9f335382f9b6b90fb5f07fa2eaa60cb9ddf5
C07 | sha | cl436_womd_reader_implementation/s12/records/cl879_merged_amendment/SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1
```
