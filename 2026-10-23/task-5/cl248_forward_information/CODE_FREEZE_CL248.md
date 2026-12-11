# CL248 代码冻结记录（真值读取之前）

写于 2026-11-17 22:1x（UTC+08:00），执行方 Claude Code。**按规格 v1.1 执行**：`SPEC_CL248_v1_1.md` `c9493dc0c99b7f191237a95c8c70b8bba306663e6947d2b25d258519e8254db5`，修订 `AMENDMENT_01_CL248.md` `a9df00a6052168f8d33db1ff1da5ef86e4c1c2036f45968ae7b2d506894bf9db`；派发 `PROMPT_CL248_forward_information.md` `d0cb4b0b0d5842ef25e803de91a67b1883c7cb92165a3c183a225082730afabc`。派发书中"一处澄清"一段按修订作废。

| 文件 | SHA-256 | 来源 |
|---|---|---|
| `code/cl240_core.py` | `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40` | CL240 冻结文件原样 |
| `code/cl240_run.py` | `59f038e09a86734fa70638f65eb3e9c5f9a0aa9003f74d1f13db55ddc20e10ad` | CL240 冻结文件原样 |
| `code/cl243_core.py` | `5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8` | CL243 冻结文件原样 |
| `code/cl244_core.py` | `97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c` | CL244 冻结文件原样 |
| `code/cl244_run.py` | `667a4efa702d9881910ef8a16e8c8def8113cd775e458ce90f3556516bef1702` | CL244 冻结文件原样 |
| `code/cl245_core.py` | `d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb` | CL245 冻结文件原样 |
| `code/cl245_run.py` | `8619be90f12af7eee460009605e424b8761cacce2ed049e4eb45ffbe9be2b096` | CL245 冻结文件原样（`features`、`i0_of`、`qblock`） |
| `code/cl248_core.py` | `2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de` | 新增 |
| `code/cl248_run.py` | `c599b5e18785f7e8388db6fb60b10148c2ea14ff4f5ceaf46cd8f209a011c4c9` | 新增 |
| `code/config_real.json` | `5041ebdc0f5ce805d9843bbd004118359b6a71c00c6ba2898807d4c94e556947` | 新增 |
| `code/config_dry.json` | `26845954fbb6d5699aa31932af3cceebc76f407cc38ed6a12c24a9714f8779b1` | 新增 |
| `code/tests/test_cl248.py` | `dd84e5119bbbfdd49914692b17b68576194d4a21294b88842a947b4b25a29c14` | 新增 |
| `deploy_cl248_v2.tar` | `0f41606717c4a45923f4ee8a03825188aafb41faf76b9ba860058505c25a5350` | 以上 12 个文件 |

冻结前已完成（241 `cl248_fwdinfo/v2/`，#369，2026-11-17 19:32–22:07）：
- 合成测试 7 项通过，含修订新增的"解耦模式下单值 λ 网格、τ = −∞ 时 CG 与 C 逐窗相同"；
- 三个系统的干跑（合成替身真值，与 CL245 干跑的替身公式相同，不构造 H5Truth、不调用 `check_split`），rc = 0，用时 2:34:24；
- 派发书第 1 项测试（F0 两臂与 CL245 逐位一致）取"合成替身上同码路径比对"：F0 在 CL245 耦合调参下的 C、S 两臂与 CL245 干跑 `SUMMARY.json` 的 C-c（R-learn-rep）、S-PI-c（R-learn-rep，全量）比较 U、增量、出手率与每折 λ / α，**22 / 22 逐位一致**。

此前按规格 v1.0 写的版本（`deploy_cl248_v1.tar` `72c9e6df…`，241 `cl248_fwdinfo/v1/`）在收到修订后作废，只跑过合成测试与部分干跑（合成替身真值），没有读真值，结果不使用。
