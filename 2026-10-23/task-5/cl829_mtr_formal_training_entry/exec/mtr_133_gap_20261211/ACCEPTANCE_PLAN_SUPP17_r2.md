# CL1017-17 服务器端触发的验收计划 r2（执行方写；首次运行前记摘要）

写于 2026-12-12 00:33:47（PC 时钟读数），会话「MTR WOMD（241）」。

r2 接在 r1（7852309c…）之后。r1 的 T3-1…T3-8（触发 3 r1）与触发 1 的 11 个情形不变，已在 139、133 上演练通过并在跑。r2 增加三部分：

- 触发 3 的 r2；
- 触发 2 与触发 4（两台共用 `tools/trig_s08_r2.sh`）；
- 08 运行目录的路径预检。

期望值的来源：本计划、补充 17 第 2–4 节、补充 04、07 第 3 节、13；不取自观测输出。

## 1 触发 3 r2（139）：r1 的零幅检查在锚点路径处被拒，换真目录后重来

- r1 的事实：
  - 00:09:40（139 时钟）条件满足，建了锁 `locks/noise_start`；
  - 零幅进程 11 s 后退出码 1，报 `Path or digest differs from binding: …/shared/intention_A.pkl`；
  - 原因是训练入口包的 `bound()` 要求 `resolve(path) == path`，而 139 噪声目录的 `shared` 是指向 07 运行目录的符号链接。
- 修法：
  - 把符号链接改名留存，把 07 的 `shared` 整体复制成真目录：1801 个文件，逐个比 SHA-256；
  - 代码字节不变，133 与 139 的噪声段代码摘要仍一致。
- r2 用新锁 `locks/noise_start_r2` 和新的零幅输出名 `zero_n2_02`，`shared` 仍是符号链接时不起。
- 检查程序：`tools/trig139_noise_r2.sh`（7479cc38…）；安装与演练由 `tools/fix139_shared_trig3r2_r1.sh` 做。
- 判据与 r1 相同：驱动桩运行次数 / 锁 / 关键行。

| 行 | 性质 | 必须通过的情形 | 必须不起的情形（单项违反） | 期望（驱动次数 / r2 锁 / 关键行） |
|---|---|---|---|---|
| T3R2-1 | 条件满足只起一次；r1 的旧锁不挡 r2 | A：PASS 行在、无生产进程、旧锁 `noise_start` 已在；再运行一次 | — | 1 / 有 / 第二次 `TRIG3_NOT_FIRED lock exists`，`TRIG3_FIRED` 恰 1 行 |
| T3R2-2 | 读回行缺失不起 | — | B | 0 / 无 / `TRIG3_GAVE_UP` |
| T3R2-3 | 生产进程在不起 | — | C | 0 / 无 / `TRIG3_GAVE_UP` |
| T3R2-4 | r2 锁已存在不起 | — | D | 0 / 有 / `TRIG3_NOT_FIRED lock exists` |
| T3R2-5 | 零幅不过不起噪声 | — | E | 0 / 有 / `TRIG3_NOT_FIRED zero check did not pass` |
| T3R2-6 | 停新段标记在不起 | — | F | 0 / 无 / `TRIG3_NOT_FIRED hold file` |
| T3R2-7 | 读回不是 PASS 不起 | — | H | 0 / 无 / `TRIG3_NOT_FIRED read-back not a pass` |
| T3R2-8 | 有 08 进程不起 | — | J | 0 / 无 / `TRIG3_NOT_FIRED a seed-08 process is alive` |
| T3R2-9 | `shared` 仍是符号链接不起 | — | K：`n/shared` 是符号链接 | 0 / 无 / `TRIG3_NOT_FIRED shared is a symlink` |
| T3R2-10 | 复制后的 `shared` 与原目录逐文件相同，且锚点路径解析到自身 | 真目录 | 两份摘要清单有任何一行不同：不换目录、恢复符号链接、不起 tmux | 清单相同；`readlink -f` 等于原路径 |

- 9 个情形与 T3R2-10 都符合，才换目录并起 tmux 会话 `cl1017_t139` 的窗口 `trig3r2`。
- 任何一项不符，什么都不换、不起。

## 2 触发 2（133）与触发 4（139）：08 终态 → 停噪声 → 08 账本

- 检查程序：`tools/trig_s08_r2.sh`，两台字节相同，以 `TRIG_HOST` 区分。
- 终态判据：
  - NAS `20261008/` 下恰有一个 `epoch=040-*.ckpt.replica.tensor_digests.json`；
  - 它的副本在；
  - 相隔一个检查间隔的两次读数里，副本名与大小相同。
- 动手之前，先用 `fill_s08_r2.py check` 核 NAS 回执：
  - 种子身份；
  - 241 路径中的尝试编号是否等于已备的 a0003；
  - 已备运行配置的摘要。
- 演练全用替身：
  - 替身 NAS 目录、替身噪声目录、替身 08 目录；
  - 替身运行配置与 STAGED.json；
  - 真的 `fill_s08_r2.py` 与 r2 模板；
  - 运行脚本用桩；
  - 噪声进程用演练专用名的 `sleep`；
  - 间隔 1 s，上限 6 s，噪声等待上限 20 s（G 情形 5 s）。
- 判据：桩运行次数 / 锁 `locks/s08_start` / 噪声目录里的 STOP_NOW / 关键行；133 另查 `locks/certB_start`。

| 行 | 性质 | 必须通过的情形 | 必须不起的情形（单项违反） | 期望（桩次数 / 锁 / STOP_NOW / 关键行） |
|---|---|---|---|---|
| T8-1 | 终态核过只起一次，且先停噪声、等噪声进程退出 | A：回执与副本齐、尝试编号对、替身噪声进程活 3 s；再运行一次 | — | 1 / 有 / 有 / `TRIG_S08_NOISE_CLEAR` 在 `TRIG_S08_LOCKED` 之前，`TRIG_S08_FIRED` 恰 1 行，第二次 `TRIG_S08_NOT_FIRED lock exists`；`production_s08.py` 与 TERMINAL_SEEN.json 在；133 有 certB_start |
| T8-2 | 无回执不起 | — | B：只有副本 | 0 / 无 / 无 / `TRIG_S08_GAVE_UP` |
| T8-3 | 锁已存在不起 | — | C | 0 / 有 / 无 / `TRIG_S08_NOT_FIRED lock exists` |
| T8-4 | 尝试编号不符不起，噪声不动 | — | D：回执里是 a0004 | 0 / 无 / 无 / `receipt check refused, noise untouched` |
| T8-5 | 两个第 40 轮回执不起 | — | E | 0 / 无 / 无 / `more than one epoch-40 receipt` |
| T8-6 | 种子身份不符不起 | — | F：身份是 s20261007 | 0 / 无 / 无 / `receipt check refused` |
| T8-7 | 噪声进程到时不退则不起 | — | G：替身噪声进程活 15 s，等待上限 5 s | 0 / 无 / 有 / `noise still running` |
| T8-8 | 已备运行配置摘要不符不起 | — | H：STAGED.json 里的摘要错一位 | 0 / 无 / 无 / `receipt check refused` |
| T8-9 | 有回执无副本不起 | — | J | 0 / 无 / 无 / `TRIG_S08_GAVE_UP` |

- 9 个情形都符合，才在该主机起 tmux 窗口：139 为 `trig4`，133 为 `trig2`。
- 任何一项不符，不起。

## 3 08 运行目录的路径预检（CPU，不占卡，用 08 第 28 轮的 NAS 副本当替身检查点）

- 性质：08 运行目录里的生产脚本，经 `s07` 解析后的真路径，能通过 `bound()`，并能在 CPU 上从副本建出模型、核过张量回执。
- 用 r2 模板，填入替身事实：第 28 轮副本、a0003 的运行配置。
- 只走到模型建好、回执核过，不做前向，不写账本。

| 行 | 性质 | 必须通过的情形 | 必须失败的情形 | 期望 |
|---|---|---|---|---|
| P8-1 | 解析后的路径过 `bound()`，模型建好，回执相符 | 用解析后的 `s07` | 同一程序改用未解析的符号链接路径 | 通过的打 `PF8_PASS`；失败的打 `Path or digest differs from binding` |

- 两台都做。
- 不过，就不起触发 2、4。
