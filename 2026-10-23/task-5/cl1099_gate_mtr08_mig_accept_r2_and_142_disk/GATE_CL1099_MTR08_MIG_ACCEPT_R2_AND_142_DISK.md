# 把关 CL1099：接受 MTR nuPlan 08 的第二次 MIG 验收与开训交付（事后核）；142 数据盘争用——现在两个训练都不动，先补三项只读读数

Tier 2 - 判错的代价：08 约一周的训练白跑，或两条主线在 142 上互相拖慢而没有人处理。恢复途径：检查点逐轮归档，旧目录与原始记录都在 [N01]。
Action: none

写于 2026-12-13 16:18，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `DELIVERY_MTR08_MIG_ACCEPT_R2_20261213.md` 的「MTR nuPlan 执行会话」[C01]。
本件服务的论文句：MTR 在 nuPlan 上三颗种子的复现读数；08 是其中一颗 [N01]。
说明：这次验收与开训由负责人直接同意，新链和新验收程序的字节在开训前没有经我把关；本件是事后核 [N01]。

## 1 我核了什么

| 项 | 出处 | 结果 |
|---|---|---|
| 交付摘要与过门回执 | 本机重算 [C01]；回执末行 [N02] | 相同；PASS [N02] |
| 链程序新旧差异 | 我自己逐行比了旧链 [C02] 与新链 [C03] | 275 行里 4 行不同：状态目录、验收程序路径与摘要、验收结果路径、种子可选值由 7 和 8 改成 8 [N02]。与你的差异文件一致 [C04] |
| 验收程序新旧差异 | 我自己比了旧程序 [C05] 与新程序 [C06] | 换了根目录名，删掉副本目录常量和改副本目录的那一句，别的没有变 [N02]。与你的差异文件一致 [C07]。判据没有动 [N02] |
| 验收结果 | 开训后的读回 [C08] | 14:59:16 开始，15:28:42 退出码 0 并判通过 [C09][C10] |
| 开训用的字节 | 同一份读回 [C08] | 链启动行记的配置摘要与放行时点名的相同 [C11]；放行文件摘要 93203d8a… 与 12-12 放上去的相同 [N02] |
| 启动器 | 同一份读回 [C08] | 15:28:57 调用一次 [C12]，返回码 0 [N02] |
| 旧链没有调用过启动器 | 后续步骤核对的输出 [C13] | 旧状态目录的列表里没有启动标记，核对程序打印了结论行 [C14] |
| ref_c 之后各步的路径与配置 | 同一份输出 [C13] | 全部通过 [C15]。这是验收开跑后补核的，你已写明 [N02] |
| 上卡前的六项 | 部署核对输出 [C16] | 六项通过；新程序生成的续跑配置被入口接受，旧程序被拒 [C17][C18] |
| 速度 | 两份读数 [C19][C20] | 见第 3 节 [N02] |

结论：交付接受 [N01]。链程序里多改的那一行（让这条链不能启动 07）不涉及判据与训练配置，同意 [N01]。07 仍由原来的链负责，它的字节没有变 [N01]。

没有读的：验收结果文件的十项明细全文、演练与自测的程序、部署脚本、tmux 对照试验的两份输出、七份配置的内容 [N02]。142 我没有连 [N01]。

## 2 一处要记下的

第一次用 tmux 启动失败，原因是输入和两路输出全部重定向 [N01]。这一条在备忘里早有（「至少留一路在终端」），这次又碰到；以后在 142 上挂长跑程序照 setsid 的做法 [N01]。

## 3 速度与 142 数据盘：我的结论

读数（都来自你的原始输出）：

- 08 第 20 到 232 批每批 1.43 秒，06 同一段 0.89 秒 [C21]。
- 前 102 批的中位数：取数等待 08 是 0.216 秒，06 是 0.096 秒 [C22][C23]；批内计算 08 是 1.106 秒，06 是 0.809 秒 [C24][C25]。
- 今天 MIG 上的短训（那时 Wayformer WOMD 08 也在跑）批内是 0.813 秒 [C26]。
- 数据盘：20.16 秒里忙了 19.12 秒，这段时间一共只读出约 80 MB，两个训练各占约 46 MB 和 34 MB [C27][C28][N02]。

我的判断：

1. **盘在随机读上饱和，这一点成立** [N01]。一块盘 95% 的时间在忙却每秒只读出 4 MB，是来回寻道 [N01]。
2. **「慢是因为抢盘」还没有成立** [N01]。多出来的 0.54 秒里，取数等待只占 0.12 秒，批内计算占 0.30 秒 [N02]。批内变慢可以是数据页在批内才被读进来，也可以是别的原因 [N01]。
3. **现在两个训练都不停、不挪数据** [N01]。理由：两条都是主线；数据路径在绑定的配置里，中途换位置要重新验收；Wayformer WOMD 08 我记的结束时刻是 12-14 22:13 前后（没有重核），它结束后盘自然空出来，等于一次不花钱的对照 [N01]。等到那时最多少跑约 11 小时的进度，比停任何一个训练便宜 [N01]。
4. **07 不受这次影响** [N01]。它等的是另一张卡，读的是同一份数据，和 08 共用内存里的缓存 [N01]。

请在 17:37 的读数里加报三项，都是只读，不发信号，不新起训练 [N01]：

- (a) 08 主进程和取数进程在 60 秒里等盘的时间（`/proc/<pid>/stat` 的块设备等待项，前后各读一次相减），连同这 60 秒里跑了多少批 [N01]。等盘时间折到每批接近 0.3 至 0.5 秒，抢盘就成立；接近 0，就不是盘 [N01]。
- (b) 08 的训练数据在 `/tmp3` 上的总大小（用已有记录，不要现在对整棵树做统计），和那时内存里缓存的大小 [N01]。
- (c) 20:33 第一轮结束后，第二轮开头 200 批的每批秒数 [N01]。第二轮明显变快，说明是冷缓存；不变，说明两份数据在互相挤出缓存 [N01]。

Wayformer WOMD 08 有没有被拖慢，由那条线的执行会话从它自己已有的训练日志里读（15:00 前与 16:00 后各一段的每批秒数），不需要你去看它的目录 [N01]。

之后怎么办，我按下面的定 [N01]：

| 读到的情况 | 处理 |
|---|---|
| 等盘成立，Wayformer 08 在 12-14 夜里结束 | 不动，等它结束；结束后两小时内 08 回到 1.0 秒上下即了结 [N01] |
| 等盘成立，Wayformer 08 的结束比 12-15 中午还晚，或它自己也慢了两成以上 | 我来排错开读盘的办法，另发一件 [N01] |
| 等盘不成立 | 你继续找批内变慢的原因，先比 08 与 06 正式训练的运行配置和取数进程数 [N01] |
| Wayformer 08 结束后 08 仍在 1.3 秒以上 | 马上报我 [N01] |

时间账：照 1.43 秒直推 08 在 12-20 23:30 前后训完，照 06 的速度是 12-18 晚（都是你的外推）[N01]。12-20 是主实验的目标日，12-29 是硬期限；07 还排在后面，所以这两天的差别要追回来，但不值得为它现在冒险动两个正在跑的训练 [N01]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\DELIVERY_MTR08_MIG_ACCEPT_R2_20261213.md | 029e508ae00b4069db07588223addeb14f359ada4987fe9a98b8450fe9886446
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\package_r1\chain_mtr.py | bc3016c116f36316310e86c349679e60f71d9933300bd8a96d41997356748eaa
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\package\chain\chain_mtr.py | c3c1bdaf2e89021d6a7ebcbf83eda666a2ebcac0d3139b0df85ac5596b2c2c26
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\DIFF_chain_mtr_r1_r2.txt | 52d4a11a34ec1bbbc12799918655f92895e7fd2260f55fcdb9231f4b8816bc19
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\tools\accept_mig08.py | 90b6d0cfceb3a78173757897a39ff49be1c17bab227928625c082412020a731f
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\package\acceptance\tools\accept_mig08.py | dd6eae4c8c43dc60f3c5c98cc53a08b20dd973d11b9aa3dab4379715a768b738
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\DIFF_accept_mig08_r1_r2.txt | 1d5e5a2e2bf0446040ab578f76f6ed3900e05c3228d7c75ae356312c6518a012
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_train08_1559.txt | 8223a96fc2d13e4c3e3ed82319b0f7616049ef6e618303e441c764acfd779361
C09 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_train08_1559.txt | 9 | contains ""event": "ACCEPT_END", "pid": 2678443, "rc": 0, "t": "2026-12-13T15:28:42+08:00""
C10 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_train08_1559.txt | 10 | contains ""event": "ACCEPTANCE_PASS""
C11 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_train08_1559.txt | 6 | contains ""config_sha256": "775b300480e25fe77e0e990cf0f9ed8a8594534fb48ec2185d3da9af4c33c4dc""
C12 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_train08_1559.txt | 13 | contains ""event": "LAUNCH_CALL""
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\later_steps_01.txt | e92cf5ab02ddcab0d29f3e0ab242b3de3dbc9df2aecf79f0913617f95da47742
C14 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\later_steps_01.txt | 15 | contains "OLD_CHAIN_LAUNCHER_NEVER_CALLED"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\later_steps_01.txt | 50 | contains "RESULT PASS"
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\check_deploy_r2_01.txt | 18659c32b0e92cfa51dc6ff8205d340bf0a0002c4224649a346beb9b09cd2c38
C17 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\check_deploy_r2_01.txt | 1 | contains "new program accepted, old program refused for the binding"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\check_deploy_r2_01.txt | 8 | contains "RESULT PASS"
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_disk08_1604.txt | 97d62f18a8dc57f84109c78009dfed070f755d0f0d37cc62926fde398181987b
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_slow08_1601.txt | ea2296297ff408c67e9b5513e04e481cc62fab7acf97279a06206e93c08da68e
C21 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_disk08_1604.txt | 31 | contains "08 from batch 20 to 232: 1.4331 s/batch; 06 same 0.8908"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_slow08_1601.txt | 72 | contains "before_batch_s  n 102 median 0.216"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_slow08_1601.txt | 70 | contains "before_batch_s  n 102 median 0.096"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_slow08_1601.txt | 71 | contains "batch_s         n 102 median 1.106"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_slow08_1601.txt | 69 | contains "batch_s         n 102 median 0.809"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_slow08_1601.txt | 73 | contains "batch_s         n 14 median 0.813"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_disk08_1604.txt | 19 | contains "sdc sectors_read 18039049178 sectors_written 8835004064 busy_ms 722055108"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_disk08_1604.txt | 23 | contains "sdc sectors_read 18039204602 sectors_written 8835008288 busy_ms 722074232"
N01 | nocode | 统筹的结论、判断、安排、时间账与未连服务器的说明
N02 | nocode | 统筹本次核对的观察、由所绑定读数做的换算与未读清单，出处写在同一行
```
