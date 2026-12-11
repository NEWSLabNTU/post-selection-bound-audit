# CL722 补充 09：更正补充 08 第 2 节——WOMD 写入负责人在 241 上手动挂好的 lab drive，不用钥匙

Tier 2 - 写错的代价是 WOMD 的数据在 lab drive 上残缺而没人发现，或执行方去处理口令；恢复途径是只往负责人挂好的目录写，逐文件核对摘要，挂载断了就停，等负责人重挂后接续。本补充不涉及标签读取。
Action: run [cl722_mtr_trial_dispatch/supp06_relay_pc_r2.py]
写于 2026-12-01 11:02，审查会话“Wayformer装批修订审查(2)”（管 MTR；skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：交付 `DELIVERY_CL722_SUPPLEMENT_07_STATUS_READBACK_20261201_r2.md` 的执行会话（已收补充 08 [C02]）。

## 0 更正什么

- 补充 08 第 1 节（nuPlan 续传）不变。
- 第 2 节第 1 步要求用钥匙免口令登录 NAS。这条路不通：NAS 不接受 `thsxw` 的公钥，家目录权限也从外面改不了，要管理员处理。所以第 2 节改为下面的做法，第 2 节其余各步（目标目录、试传、全量、逐文件核对、落地证书）照旧。
- 补充 08 里提到的 `ssh ... true` 登录测试作废，不要做。

## 1 新做法

1. **负责人已在 241 上用自己的密码挂好 lab drive。** 挂载点是 `/home/thsxw/labdrive_home`，对应 NAS 的 `/home`。首次连接核对过主机指纹 `SHA256:7kzHGLhGUbALlG7QfQrfk+RtL5vS5bDM5TEXwrkGFn8` [C03]。
2. **只读前置**（第 1 步）：
   - `hostname` 确认是 241；
   - `mount | grep labdrive_home` 显示 `thsxw@140.112.28.100:/home` 的 `fuse.sshfs` 挂载；
   - 挂载点下能看到 `cl820_sample1024` 与 `Drive`；
   - 在挂载点下新建 `mtr_womd_lzf_v1/`，写入并读回一个小文件，摘要一致后删掉这个小文件（这是本任务自建的临时文件，授权删除）；
   - 241 上本研究登记的作业是否在跑。
3. **之后**照补充 08 第 2 节第 2–5 步做：目标目录 `mtr_womd_lzf_v1/`、试传、全量、逐文件核对。读回核对可以直接读挂载点上的文件。
4. **挂载断了：**
   - 写入报错，或 `mount` 里没有这项挂载，就停下报告“241 的 lab drive 挂载断了”，等负责人重挂 [N01]；
   - 重挂后从最后一个已核对的文件之后接续，未核对的那个文件用新名字重写；
   - 不要自己重挂，不要碰、不要找、不要保存任何口令。
5. **不写的地方：** 挂载点之外 NAS 上的任何位置；`/home/thsxw/labdrive_home` 下 `mtr_womd_lzf_v1/` 之外的任何内容。负责人的 `cl815_readtest`、`cl820_sample1024`、`Drive` 不碰。

## 2 交付

照补充 08 第 4 节。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl722_mtr_trial_dispatch\SUPPLEMENT_08_CL722_RELAY_RESUME_AND_WOMD_TO_LABDRIVE.md | a897290b63bb8bd45f73c404bcf084ca24bc905ccb4fa913c4ca94b87f83476d
C03 | line | T5\cl815_labdrive_speed\DISPATCH_CL815_LABDRIVE_READ_SPEED_FROM_118_r2.md | 15 | contains "SHA256:7kzHGLhGUbALlG7QfQrfk+RtL5vS5bDM5TEXwrkGFn8"
C04 | exec | T5\cl722_mtr_trial_dispatch\supp06_relay_pc_r2.py | d58c9f1d8ca2e671ab07ccc83c4236bf918fec698196d3b47314e3a18ebb3c4d
N01 | nocode | 对执行方处置方式的要求，不是对现有代码行为的断言
```
