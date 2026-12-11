# CL984 交付：三个系统盲终拟合

Tier 3 - 记录已执行的三次开发集读取与封存，误记会影响读取次数和交接物身份，可用公开回执、记账链和签署存档复核。
Action: none

| 系统 | 首次运行状态 | 发布槽 UTC（台北时间） | 交接物 SHA-256 前缀与完整值来源 |
|---|---|---|---|
| 20261006 | SUCCESS | 2026-12-06T06:01:53Z（14:01:53） | 22650936d071…，`CL984_s20261006_a1_RECEIPT.json` [C01] |
| 20261007 | SUCCESS | 2026-12-06T09:04:08Z（17:04:08） | 494594863551…，`CL984_s20261007_a1_RECEIPT.json` [C02] |
| 20261008 | SUCCESS | 2026-12-06T12:06:02Z（20:06:02） | 90ef12f61ab6…，`CL984_s20261008_a1_RECEIPT.json` [C03] |

三次启动均在首槽成功，未重启。系统锁下仅检查封存目录状态，三份均为 READY，无需恢复改名。执行方仅收取公开回执，未查看 H5、私有输出或封存物。推送未执行。[C01][C02][C03][C04][C10]

## 访问日志

本机日志从 Wayformer 06 对账后的第 69 条开始。CL984 按 70、71、72 连续编号，每次均先追加意向再启动，上一系统的结果条先于下一系统的意向。复核了原日志前缀和每次追加后的实际字节。下表展示摘要前缀，完整前后摘要、编号、事件及启动身份在 `state.json` 的 `audit` 中。[C04][C11]

| 条号 | 事件 | 追加前末条 | 追加后末条 | 前摘要 | 后摘要 |
|---|---|---:|---:|---|---|
| 70 | 意向 | 69 | 70 | 8160a3394748… | 33de07af9920… [C04] |
| 70 | 关闭 | 70 | 70 | 33de07af9920… | ebd761f91512… [C04] |
| 71 | 意向 | 70 | 71 | ebd761f91512… | 144e0956d861… [C04] |
| 71 | 关闭 | 71 | 71 | 144e0956d861… | 8ee80a9dbfcb… [C04] |
| 72 | 意向 | 71 | 72 | 8ee80a9dbfcb… | 0c9842691d89… [C04] |
| 72 | 关闭 | 72 | 72 | 0c9842691d89… | 023464df1e1e… [C04] |

第 72 条关闭前，SSH #6135–6137 连接 241 超时。VPN 恢复后，#6142 收到原启动号的 SUCCESS，随后补齐结果条。回执发布于原首槽，和较晚的收取时刻分别记录。[C03][C04][C12][C13]

## W5 启动前读数

| 系统 | GPU 0 总量 MiB | 已用 MiB | 剩余 MiB | 门槛 MiB | MPS |
|---|---:|---:|---:|---:|---|
| 20261006 | 32,607 | 10,841 | 21,766 | 7,449 | 未见 [C05] |
| 20261007 | 32,607 | 18,303 | 14,304 | 7,449 | 未见 [C05] |
| 20261008 | 32,607 | 8,846 | 23,761 | 7,449 | 未见 [C05] |

同卡计算进程的 PID、用户、显存占用保存在逐次读数 `w5.jsonl`。[C05]

## 验收与前提

| 项 | 结果 |
|---|---|
| P1 意向与结果 | 三次意向均先于对应远端启动标记，三个编号连续且各有关闭事件。将意向时刻移到启动后的副本被拒绝。[C04][C06][C15] |
| P2 仅追加 | 独立核对原前缀和六次追加前后摘要，链条完整。中间变动一个字节的日志副本被拒绝。[C04][C06][C15] |
| P3 放行文件 | 三份五字段文件均经部署版原 `check_release` 通过。各副本仅改 phrase 首字符时均被原检查拒绝。远端原字节的本机副本为 `release_s20261006.json`、`release_s20261007.json`、`release_s20261008.json`。[C07][C08][C09][C14][C16] |
| P4 机器条件 | 三次 W5 均通过。同一读数下，门槛比剩余显存高 1 MiB 的负例均返回等待。[C05][C16] |
| P5 公开回执 | 仅使用各启动号公开路径读取回执，封存步骤仅在锁下检查目录元数据。静态扫描拒绝注入的封存路径读取。[C04][C10][C15][C16] |

前提清单

- 签署存档中的原话与放行单第 2 版对应，签署文本的三份绑定摘要逐字相符。签署文本原样存为 `OWNER_SIGNATURE.txt`。[C17][C18][C19][C20]
- Wayformer 06 的关闭条为第 69 条，第一次追加前实测日志摘要与对账记录一致。每次追加前均复核上一次追加后的摘要。[C04][C11][C20]
- 241 重核冻结部署 48/48 项、38 项可执行清单和三份绑定原字节，随后生成放行文件。真实运行经冻结包装串行启动。[C07][C08][C09][C14][C16][C20]
- 启动前保存了验收计划及其摘要。提交目录包含脚本、签署、放行文件、公开回执、逐次 W5 读数及完整对账记录。[C04][C05][C06][C21][C22]

```claims
C01 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261006_a1_RECEIPT.json | bb1cb5848b46e9f89709bf0f65660cc7aa9828e29078df474365529f24070317
C02 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261007_a1_RECEIPT.json | 2a6ee6a9c6e779061cbad558018e999fff86fbf41453af4a2672f54bb94aa2e7
C03 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261008_a1_RECEIPT.json | 1689d8343efd9e0e1e2a4f4c34dbcd64dc63d02001773a4d81c63d280ea0d8d4
C04 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\state.json | adcde8e60862e45346ff1b98d946e578f7e5e0fd7a4ad21256ae94328ed7735f
C05 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\w5.jsonl | efc631b9d204ad1f3eb00c66631f30c2b1cbc97a07cb3f81911a4a5aca641a9b
C06 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\ACCEPTANCE_PLAN_CL984.md | 356753250cb958534468fbd3697136ac9b01f7d9d0316789a0661ff3f5cfe736
C07 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\release_s20261006.json | 19ae3f7705041be4467a58b2e162efbf32d7a4ddfcf31408b026ae60895472bd
C08 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\release_s20261007.json | e577427ab782c4d721408b13506e353823037427591ebb2277a78c2509893336
C09 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\release_s20261008.json | 079966cde7a0ca8d969e08d2b66fa9ad6d9eead2f6b2c682414c908a1f1d1ee2
C10 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6143_10.4.42.241\stdout.txt | af93e1b08c7e3d99309010685a087a1353bbfd10959056ee86b015ee9082299f
C11 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\RECONCILED.json | 72 | contains "8160a3394748eb3955e454d1d6f75db289c970a01025d1f148ebe0c772a64224"
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6137_10.4.42.241\stderr.txt | 1 | contains "Connection timed out"
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6142_10.4.42.241\stdout.txt | c4fef6b110d48c183f759ef024077e3425f4de4dc5105d225d9c89b2e819a021
C14 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\preflight_241.txt | bdfed9493eff4eeea3b06d4dc450a1c0984570ec4cecdb650b2fecbfcea56959
C15 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\run_cl984.py | 2b78ca01ef2b1d53fcb5c8a06d6d72c61e5e4eff97050f2d80830046b694e3aa
C16 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\remote_run.py | 25ebaf0df0e6c4d581578b12fee7337f28dfb20868e6ae8753ee21a7312d0a59
C17 | sha | T5\cl984_heldout7b_blindfit_real_run\OWNER_SIGNATURE_2026-12-06_1053.txt | a2b1b257bdae33577f56377a09b5f81eafb59d5606da4d5022fd0bf93972fde7
C18 | sha | T5\cl972_heldout7b_blindfit_prelaunch\RELEASE_SHEET_BLINDFIT_REAL_FILLED_v2.md | 79c3126e8e015312b9899d94521cf744c51cde8d3fcfd70761996cf04f2e412b
C19 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\OWNER_SIGNATURE.txt | d7a7b5e64d71ac9087b1ce2224922cd445d087902ccb23c084e22beb9744a9df
C20 | sha | T5\cl984_heldout7b_blindfit_real_run\DISPATCH_CL984_BLINDFIT_REAL_RUN.md | 66b523d285f64acf540882938648ebebafcc18030188b02dcef7b213119f170d
C21 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\PLAN_SHA256.txt | 203b84c44510e4d4ae9e1c928339166828e57c63e939a5d1540a5da49ecf9208
C22 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\preflight.py | c51be9135cc8b5a2a925b5705394112bb6f7cf65a28f5f8e0ba25d9fd0ee0d71
```
