# CL213 补充 01 重开报告

状态：补充 01 重开阶段已完成。旧运行完整保留；新 64 步对照 PASS；前两颗正式运行均已进入优化，入口 data_order_seeded 事件均为零。第三颗排队接续。尚未完成三颗各 100 epoch。

## 授权与校验

- 补充 01：5c54e1686bf60950f8d20ac36fdafcb0c574d3cf88473fc6a9d35318842a5bbe。
- 用户 18:26 裁定：9016b8f1dc51db5a355977c937f12326e96dbe4cc5884789bffd771cd9593096。
- 登记稿补充 03：5cbaf0a5bc2f73f9e79311bde239ad71f8a42a60cec7b55eec4ea2b97763ecca。
- 三份文件 SHA 均相符；沿用已通过的第 16 次时间戳推送门。此次是从头重开，不恢复作废 checkpoint。

## 停止过程

第一次 SSH 连接超时，没有执行停止命令；用户重连 VPN 后连接成功。停止前逐个核对五个 PID 的 UID、命令行及 cwd，均确属本任务。18:29 现场已存在 epoch checkpoint，因此没有执行仅用于“第一个 epoch 尚未结束”的直接终止训练分支，改为优先使用原生受控停止。

| 进程 | 方式 | 时间（UTC+08） |
|---|---|---|
| 旧调度器 180899 | SIGTERM | 18:29:52.714570 已观察退出 |
| 种子 20261006 job 182535 / entry 182999 | 原生 stop_request；第 2 epoch 边界退出 | 请求 18:29:52.735216；job 终态 18:47:18.122210；18:47:39.803457 前两进程均观察退出 |
| 种子 20261007 job 357859 / entry 357949 | 原生 stop_request；第 2 epoch 边界退出 | 请求 18:29:52.748365；job 终态 18:46:57.748990；18:47:39.803487 前两进程均观察退出 |

退出观察以每 60 秒检查一次 /proc 为准，并非精确内核退出时刻。两份原生 job 终态均为 completed_controlled_stopped。18:47:39 的 nvidia-smi 确认两颗旧 entry 均不在 GPU 上，且 /proc 无旧运行目录对应的剩余命令。未使用 SIGKILL，未终止其他进程。

一次停止脚本在已成功写入两份请求后，因末尾 here-document 换行产生 NameError；请求及退出证据均已重新读取确认，没有重复发送请求或重启旧任务。

18:47:40 逐个重命名并保留：

- /home/thsxw/womd_training/cl213/womd-s20261006-v1_VOID_data_order_seed
- /home/thsxw/womd_training/cl213/womd-s20261007-v1_VOID_data_order_seed

全部目录、日志、step_log 与 checkpoint 原样保留。旧运行只作为停止与配置证据，不用于结果分析；原日志里的绝对路径保留原文。登记补充 03 描述“第一个 epoch 内停止”与现场不符：实测是在第 2 epoch 结束后停止，本报告按实测记载。

## 新配置逐键核对

| 种子 | seed | PYTHONHASHSEED | data_order_seed：旧 → 新 |
|---|---|---|---|
| 20261006 | 20261006 | 20261006 | 20261008 → 20261006 |
| 20261007 | 20261007 | 20261007 | 20261008 → 20261007 |
| 20261008 | 20261008 | 20261008 | 20261008 → 20261008 |

三份准备配置已生成，见 restart_v2/CONFIG_PREPARED_*.json；与 nuPlan 正式参考逐字段比较的完整 before/after 见 restart_v2/CONFIG_DIFF_*.json。除新运行身份、路径及派生 SHA 绑定外，与此前配置相比唯一新增训练参数变化是 data_order_seed。第三颗原值已等于其 seed，数值不变。

新身份 womd-s20261006-v2、womd-s20261007-v2、womd-s20261008-v2，根目录 /home/thsxw/womd_training/cl213/restart_v2。首颗 GPU0，第二颗 GPU1，各需启动前空闲至少 12288 MiB；第三颗在已成功完成的一颗所用卡上接续。后续颗的首颗 WOMD lineage 来源 SHA、第三颗实际 GPU 绑定在启动前填入并经原生申请核对。13 个 rev11 核心文件及原已适配的 CL129 job 不变。

其他参数不变：batch 128、单卡、100 epoch、3801 步/epoch、learning_rate 0.00075、precision 32-true、float32_matmul_precision medium；数据 100 根、486484 样本。每次原生入口仍完整校验 H5/file_list 及身份清单。停止后编排进程 PID 2877717，于 18:47:40 开始新短段。

## 64 步重复性与正式重开

两次短段均为新设置 seed=data_order_seed=PYTHONHASHSEED=20261006，GPU1，独立进程、独立输出目录，各 64 个优化步。short_a PID 4112072，用时 315.759909 s；short_b PID 340553，用时 364.102134 s；均退出 0。18:59:02 比较完成并进入正式调度。

- 未取整 loss：64/64 步 dtype 与原始字节一致，不同步数 0。
- 第 64 步 state_dict：123/123 张量（含参数和缓冲区）dtype、形状和原始字节一致，不同张量数 0。
- loss_hex 串 SHA：3559589ea5439f15b84161223566a21fc8482735563527e7558bd111393cf867。
- 两个短段入口均有完整 dataset_built、trainer_resolved 事件，data_order_seeded 均为 0。
- 证据：restart_v2/short_repeat_result.json、short_events.json。短段 checkpoint 不作为正式恢复来源。

| 种子 | 身份 | GPU | job PID | entry PID | 启动登记时间（UTC+08） | 首次检查 |
|---|---|---|---|---|---|---|
| 20261006 | womd-s20261006-v2 | 0 | 834705 | 835080 | 18:59:03.667413 | 19:09:12，第 1 epoch，1023 步 |
| 20261007 | womd-s20261007-v2 | 1 | 1108259 | 1108797 | 19:04:06.309177 | 19:14:48，第 1 epoch，925 步 |
| 20261008 | womd-s20261008-v2 | 待前一颗完成释放的卡 | 未启动 | 未启动 | 排队 | 三份准备配置已生成；实际来源 SHA/卡绑定启动前落定 |

表中启动时间为 launch.json 登记时间；entry 的 ps 时间可比登记早约一秒。新调度器沿用编排进程 PID 2877717，脱离会话运行；第一颗或第二颗成功完成 100 epoch 后，第三颗才接续至该卡。不会使用作废运行、短段输出或失败运行作为恢复来源；异常不会自动重跑。

每次启动均经过 GPU 空闲至少 12288 MiB 的检查。GPU0 同卡有 sf_server PID 1616584 和 Carla PID 2843034、2843036；GPU1 同卡有 Carla PID 2843030、2843032；另有 Xorg 1698 与 Carla 图形上下文。完整启动 nvidia-smi 留存在各 job/start_gpu.txt 及本地首次状态 JSON 的 gpu_start 字段，未动这些进程。

## 实际入口事件与数据成员

两个新正式运行均已存在 dataset_built 和 trainer_resolved 事件，且已有优化步；各自 run_events.jsonl 中 data_order_seeded 计数均为 0。实际配置均验证 seed=data_order_seed=int(PYTHONHASHSEED)。这同时从实际配置、原生分支事件、已优化步三方面确认新设置已生效。

必须区分冻结身份文件与按 dataset index 排列的运行清单：改数据顺序种子后，后者的行顺序会变，不能把其 SHA 写成冻结文件的 SHA。原生 entry_samples.manifest_bytes 按 dataset index 顺序序列化，而 check_membership 按根逐项核对成员计数。此次没有修改原生入口，也没有重排训练数据以追求旧的顺序 SHA。

- 冻结身份文件仍为 9ca2b31fb50cef415458f31f64dadc41100e7bc60faa5fb2fe25585d7232415c。
- 新 20261006 运行顺序清单 SHA：cc8544987b1ca9f87e261ea6f51e2258d3670e5cc10f2fcbb2d2bea9728c253c；两次新短段也为同一 SHA。
- 新 20261007 运行顺序清单 SHA：6e568f793d87f97283484d667fe04b2b0aded386c60537fcea68646a956ca6de。
- 另作只读多重集合比较：两颗均为 486484 样本，缺失 0、额外 0、重复 0；冻结与两颗清单将规范行按字节排序后的 SHA 均为 ee209facceaf985831e1cb67e50121b2f19b408dbfb0ffcebaeb22c1d5be6c96。此排序只用于核验，未写回或影响训练。

证据见 restart_v2/membership_check.json、status_first_initial.json、status_second_initial.json。新的顺序差异来自补充 01 明确批准的 data_order_seed 变更，样本成员和缓存文件未变。

## 实际配置与交付验证

- 20261006 实际配置 SHA：9dd4e6ead9254e266a53f142ab830bd7e0e30f90ed108392ae5afaacb3af21aa。
- 20261007 实际配置 SHA：78d0f56233b5001069d0d11b14781e0e74b7e41afe28109e9cd4d90aab066dc4。
- 实际配置原字节副本：restart_v2/config_actual_20261006.json、config_actual_20261007.json，与远端 SHA 完全一致。
- 与 nuPlan 参考的全部实际差异：restart_v2/CONFIG_DIFF_ACTUAL_20261006.json、CONFIG_DIFF_ACTUAL_20261007.json。实际字段差异与生成器 config_diff 逐项一致；剔除新运行身份/路径及派生绑定后，相对旧配置唯一新增训练参数差异为 data_order_seed。
- 13 个 rev11 核心 SHA 与参考一致；此前适配 CL129 job 的 SHA 也未改变。新首颗 lineage 快照绑定只用于后续颗来源追溯，不比较跨种子训练结果。
- 验证结果：restart_v2/DELIVERY_VERIFICATION.json。变更说明：CHANGES_RESTART.md。

首次约 10 分钟检查均已完成。后续训练进度检查不超过每小时一次。当前无正式终态、未完成 100 epoch；不得把本报告当作三颗训练完成报告。不评估、不读评估分片、不连接 243。

