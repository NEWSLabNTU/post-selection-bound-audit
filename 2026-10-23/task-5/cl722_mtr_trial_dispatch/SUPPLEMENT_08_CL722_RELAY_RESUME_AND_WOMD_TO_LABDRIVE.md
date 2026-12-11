# CL722 补充 08：续传 nuPlan 到 142；WOMD 训练输入从 241 直接上传 lab drive

Tier 2 - 写错的代价是续传拖慢第三颗 Wayformer 训练，或 WOMD 的数据在 lab drive 上残缺、被篡改而没人发现，118 的训练建在坏数据上；恢复途径是续传沿用已核过的护栏与分块回执，上传后逐文件按源端摘要核对，不符就重传，不进训练。
Action: run [cl722_mtr_trial_dispatch/supp06_relay_pc_r2.py]
写于 2026-12-01 10:39，审查会话“Wayformer装批修订审查(2)”（管 MTR；skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：交付 `DELIVERY_CL722_SUPPLEMENT_07_STATUS_READBACK_20261201_r2.md` 的执行会话 [C02]。依据：读回报告（我已核，接受）与 CL824 r2 的卡型与日程 [C03]。

## 1 nuPlan：现在续传第 0009–0020 批到 142

- 用你补充 06 的中转与续传办法，从第 0009 批第一个缺失偏移接着传 [C02]。已落地的 0001–0008 不动。
- 护栏照旧：第三颗 Wayformer 训练在跑时，按步时中位数 +10% 降速线约束，上限照你上次降到的 12 MiB/s。训练结束后不再受这条线约束。
- 每批落地后整文件核对摘要，与 243 的证书一致才算到位。
- **停下报告：** 摘要不符且重传一次仍不符；142 的 `/tmp3` 余量不够剩余批次；护栏降到最低速率仍触线。
- **按纪律 E 自行处理、事后记录：** 243 的 SSH 无响应、短流、中继中断（上次就是这样停的）。接续前只读核两端前缀，用新文件名接续，不删已收到的部分。

## 2 WOMD：从 241 直接上传 lab drive，118 直接读

**为什么改路线：** 118 连不上 241 的 22 端口，原计划只能经本机中转（118 线报告约 15 MB/s）。lab drive 是 NTU 的 NAS（`thsxw@140.112.28.100`）[C05]，241 上有别人对 NAS 的挂载，说明 241 在网络上很可能连得到它（推断）[C06]。241 直接上传可以省掉本机中转。

**前提（负责人做）：** 负责人在 241 上为自己的 `thsxw` 账号配好登录 NAS 的钥匙，并告诉你“241 钥匙已配好”。在那之前，本节只做第 1 步里不需要登录的部分 [N01]。

1. **只读前置：**
   - 241 到 `140.112.28.100` 的 22 端口是否连通；
   - 钥匙配好后，用 `ssh -o BatchMode=yes thsxw@140.112.28.100 true` 确认不用口令即可登录。BatchMode 下失败就停下报告，绝不输入或保存任何口令；
   - 核对 NAS 主机指纹等于 `SHA256:7kzHGLhGUbALlG7QfQrfk+RtL5vS5bDM5TEXwrkGFn8` [C05]，不符就停下；
   - NAS 上负责人家目录的可用空间；
   - 241 上当前是否有本研究登记的作业在跑（只读列本账户进程与 `nvidia-smi`）。
2. **目标目录：** 负责人家目录下新建 `mtr_womd_lzf_v1/`。在 118 上它出现在 `/home/thsxw/labdrive_home/mtr_womd_lzf_v1/`，那是 NAS `/home` 在 118 上的挂载点 [C05]。不写这个目录之外的任何位置，尤其不碰实验室共享区。
3. **试传一个分片：** 只读测速，算出全量预计时长；用 241 上的原件回读核对摘要。
4. **全量上传：**
   - 上传 100 个 LZF 分片，连同清单与逐笔摘要，共 207,770,522,588 字节，486,991 笔 [C02]；
   - 241 上若有本研究登记的作业在跑，限速，不使它变慢超过 10%（以它自己的计时为准），并记录读数；
   - 可断点续传，中断后从已核对的文件之后接续，不覆盖。
5. **上传后逐文件核对：**
   - 读回 NAS 上的每个文件，SHA-256 须等于 241 源端清单。读回办法由你选（NAS 端算、241 回读或其他），写明是哪一种；
   - 不符的文件重传一次再核，仍不符就停下报告；
   - 核对完写一份落地证书（文件数、总字节、清单摘要、每文件摘要），存在 `mtr_womd_lzf_v1/` 与本机 records 各一份。
6. **连不上 NAS 时：** 241 的 22 端口不通，或 BatchMode 登录不成功，就停下报告。不要改走本机中转，那条路线由我另定。

## 3 不做的事

- 不训练，不在 118 上启动任何东西；118 上的读回与确定性验收另有派发。
- 不删除任何文件，包括 lab drive 上的测试文件。`cl815_readtest/` 负责人自己删。
- 不碰 142 上的训练、CL807 与 CL788 的作业。

## 4 交付

- 一份报告，含前提段，内容：续传每批的落地与核对、护栏读数、NAS 连通与测速、全量上传与逐文件核对结果、落地证书路径与摘要。
- 可以分两次交：nuPlan 续传完一次，WOMD 上传完一次。每次交付后停步。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_07_STATUS_READBACK_20261201_r2.md | e830a6a273663cdc4e162f8faaa4f50d69ddd383896b067facad14af64d4dab0
C03 | sha | T5\cl824_mtr_4090_determinism_and_hardware\DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md | 499bdc0515d07922206719ae98b7fc9ddd2a4acf32831b0d3f3b5c01f2071d46
C05 | line | T5\cl815_labdrive_speed\DISPATCH_CL815_LABDRIVE_READ_SPEED_FROM_118_r2.md | 15 | contains "SHA256:7kzHGLhGUbALlG7QfQrfk+RtL5vS5bDM5TEXwrkGFn8"
C06 | line | T5\cl810_gate_cl776\GATE_CL776_DELIVERY_AND_118_RECOMMENDATION_r2.md | 22 | contains "142、243、241 上是同一个挂载"
C07 | exec | T5\cl722_mtr_trial_dispatch\supp06_relay_pc_r2.py | d58c9f1d8ca2e671ab07ccc83c4236bf918fec698196d3b47314e3a18ebb3c4d
N01 | nocode | 对负责人与执行方次序的要求，不是对现有代码行为的断言
```
