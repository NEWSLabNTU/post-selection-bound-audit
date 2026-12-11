# CL999D 停止报告 01：第 1 步走查发现缓存与账本要读的两处 241 路径不在访问块里，确认侧清单也还没有到 241 的途径；只读，未写 241 任何文件 [C01][C20][C21][C30]

Tier 1 - 判错的代价是按错的路径或错的清单途径建缓存与账本，丢的是一轮重跑；恢复途径：本轮在 241 上只读，没有建任何目录，H5、场景与检查点都没动。[N01]
Action: none
写于 2026-12-08 00:43，执行会话「留出H5前提」。派发 CL999D [C01]，回执 [C02][C03]。交给「留出线7b」。[N01]

## 0 结论

- **停在第 1 步走查。** 派发第 1 节第 1 步写明：走查里发现与本派发约束相抵的，停下报告。[C04][N01]
- **要你定两件事**，见第 2 节：[N01]
  1. 241 的 READ 加两处路径。缓存与账本都要读 UniTraj 源；开发集对照要读开发集输入。
  2. 确认侧清单怎么到 241。车日和城市只在清单里，缓存的窗口表和逐窗属性文件都要用。
- **已定下的取值**：参数与出处见第 1 节，城市取法见第 3 节。批了就能接着做第 2 步。[N01]
- **241 上什么都没写**：目标目录仍不存在 [C21]。本轮 7 次 SSH 调用都是只读 [C30]。[N01]

## 1 第 0 步与走查读数

- **第 0 步。** 回执 PASS，记的摘要与收到的字节相同 [C02][C03]。派发引用的工具摘要相符：[N01]
  - `cache_build.py`、`ledger.py` [C05][C06]；
  - 本机 12 个 CL131 文件等于套用驱动的 v5 表，241 上开发集三份代码副本与 v5 冻结副本也一样 [C07][C08]。
  - 派发的理由里，没有被文件反驳的。相抵的只有第 2 节两处：一处是派发自己的访问块，另一处是派发没给清单途径。
- **开发集正式缓存**（`formal_s20261007/cache_v2`）[C09][C10]：[N01]
  - 2915 个窗口全部 cached；表头摘要 b3beef9b，等于三份绑定文件里的值。
  - 命令是 `cl131.cache_build`，参数 `--split dev`、`--h5-sha256 ab698b23`、写入器 651d3030，`nice -n 19`，不用 GPU。
  - 输入全在 `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133` 下 [C11]。
- **三份开发集正式账本** [C12][C13][C14]：参数如下，与三份绑定文件一致 [C15]。[N01]
  - 命令 `cl131.ledger`，`--batch-size 128 --store full --matmul-precision highest --device cuda:0`，`bound_seed2.json` f8ef0dcb；
  - 每份 2915 行；
  - 物理卡是 `CUDA_VISIBLE_DEVICES=1`。本次按派发用 GPU0，逐字节对照就是在检验换卡后能否复现。
- **检查点**（绑定文件 [C15]）：[N01]

  | 系统 | 检查点 |
  |---|---|
  | 20261006 | 84e51bcd |
  | 20261007 | e5faf007 |
  | 20261008 | 2fc343be |
- **受保护构建这边**：[N01]
  - 0.h5 由 CL999C 回执与 #6366 核过（41f9583d），本轮没有再读 [C34]；
  - provenance 132ea04f、安全键 a81ef6cd（4817 行，全部 qualified）、构建回执 332ce77c，本轮在 241 上重算都相符 [C16]；
  - 写入器读的 manifest 摘要 f0e4b74d，4817 个场景 [C17]。
- **GPU0**：00:24 读到占用 100%、已用 9661/32607 MiB、两个进程 [C18]。你 00:36 说剩余显存够用就行，占用和进程数不是阻碍 [C19]。我按这句做：开跑前只核剩余显存，派发里“GPU0 不空就停”那句由此取代。[N01]

## 2 要你定的两件事

**问题 1：241 的 READ 加两处。**[N01]
- `/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch`
  - 缓存要用（`--unitraj-root`，native 类），账本也要用（AutoBot 源，按 `bound_seed2.json` 逐文件核摘要）。
  - 三份开发集正式账本用的就是这棵树 [C13]，CL999C 构建的 `plan_a.json` 也指向它 [C20]。
- `/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133`
  - 第 2 步正对照要用：开发集窗口表、场景清单、场景、provenance 与 H5，都在这里 [C11]。
- 现在的访问块只有 `/home/thsxw` 与 `/mnt/evo/thsxw/unitraj_av2_v1/env` [C04]。缺这两处，第 2、4、5 步都没法照开发集的做法跑。

**问题 2：确认侧清单到 241 的途径。**[N01]
- 缓存工具读窗口表时要 `vehicle_day` 一列，它会写进每个窗口的 meta。逐窗属性文件也要车日与城市。这两样只在确认侧清单里，241 上只有录制编号表，没有车日 [C22]。
- **我建议照 CL999C 的办法**：[N01]
  - 在 `/home/thsxw/cl999_ho7b_decision/transfer` 生成密钥对，私钥不离开 241；
  - 本机用 `pb_encrypt_list.sh` 加密整份清单，载荷里只有密文 [C35]；
  - 241 上在脚本内解密，先核摘要等于构建回执里的 list_sha256（e0a2073f），再取 `recording_id`、`vehicle_day`、`city` 三列；
  - 清单内容不打印、不进日志。
- **主要风险**：清单明文会以文件形式留在 241 的 WRITE 目录里，因为窗口表和属性文件本身就带车日与城市。若你要更少的暴露，备选是本机只加密这三列的精简表；代价是 241 无法用 e0a2073f 核对完整清单。[N01]

## 3 城市列的取法（已核）

- 开发集属性文件的城市，取自 `eval_windows.csv` 的 `city_stratum` 列 [C23]；`features_v1.py` 再按车日从 folds 文件取这一列 [C24]。[N01]
- folds 的 `city_stratum` 等于清单的 `city` 列：[N01]
  - 按车日逐个比对，40 个车日全部相等，0 个不同 [C25]；
  - 分城市的车日数也相同：boston 4，las_vegas 23，pittsburgh 3，singapore 6，未认证 4 [C26][C27]。
- 所以留出的属性文件，城市就取确认侧清单的 `city` 列（按录制所在的车日），列名照模板四列 [C28]。[N01]

## 4 其他

- **残留的只读查找。** 走查第 3 部分在 `/home/thsxw` 下深度查找，10 分钟超时，什么都没回来 [C29]。[N01]
  - 远端留下一个只读的 find（pid 219600），00:40 时仍在跑 [C31]。
  - SSH 包装器禁止 `kill` 一词 [C36]，我没有绕过它，因此没有停这个进程。它只读、只占 IO，跑完会自己退出；你若要它早停，需要另行处理。
  - 改写的 3b 版只查具名路径 [C32]。
- **薄入口的草稿**在 `cl999d\code\ho7b_cache_entry.py`，未运行。它在一切检查通过之后，才调用 `cache_build.build_cache`，且不改动该函数；每个窗口的日志都丢弃。问题 1、2 定了之后，我先写验收计划、记下摘要，再开始第 2 步。[N01]
- **编号计数。** 本轮 49 份文件里，确认侧清单的 243 个编号出现 0 次 [C33]。这 49 份是脚本、记录、草稿，以及我的 7 次 SSH 调用的请求与输出。[N01]

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999D_HELDOUT_CACHE_FORWARD.md | 74e125e6ce871a83b7a4929f650fe2a9690e8417fe3124bfb64713857735dd1e
C02 | output | T5\cl999_heldout_protected_build_prep\CLAIMS_DISPATCH_CL999D_HELDOUT_CACHE_FORWARD_2.txt | regex ^RESULT: PASS$ | exactly 1
C03 | line | T5\cl999_heldout_protected_build_prep\CLAIMS_DISPATCH_CL999D_HELDOUT_CACHE_FORWARD_2.txt | 2 | contains "74e125e6ce871a83b7a4929f650fe2a9690e8417fe3124bfb64713857735dd1e"
C04 | output | T5\cl999_heldout_protected_build_prep\DISPATCH_CL999D_HELDOUT_CACHE_FORWARD.md | regex ^READ +. 241 . /mnt/evo/thsxw/unitraj_av2_v1/env$ | exactly 1
C05 | sha | T5\cl131_post_seed2_tools\tools\cl131\cache_build.py | b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3
C06 | sha | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6373_10.4.42.241\stdout.txt | 101 | contains "a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa  cl131/native_rows.py"
C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6373_10.4.42.241\stdout.txt | 239 | contains "a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa  native_rows.py"
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6372_10.4.42.241\stdout.txt | 79 | contains "b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002  HEADER.json"
C10 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6372_10.4.42.241\stdout.txt | regex ^ +2915 .status.:.cached.$ | exactly 1
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6376_10.4.42.241\stdout.txt | 12 | contains "D=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133"
C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6373_10.4.42.241\stdout.txt | 58 | contains "export CUDA_VISIBLE_DEVICES=1"
C13 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6373_10.4.42.241\stdout.txt | 61 | contains "--unitraj-root /mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch --bound-json bound_seed2.json"
C14 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6373_10.4.42.241\stdout.txt | 61 | contains "--device cuda:0 --matmul-precision highest --batch-size 128 --store full"
C15 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6372_10.4.42.241\stdout.txt | 161 | contains "2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381"
C16 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6373_10.4.42.241\stdout.txt | 246 | contains "a81ef6cd1d039a3226ae01876f9b23e7370a0bc590e738239a1a39328062226c  safe/safe_keys.json"
C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6373_10.4.42.241\stdout.txt | 266 | contains "scenes:list[4817]"
C18 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6372_10.4.42.241\stdout.txt | 8 | contains "0, 100 %, 9661 MiB, 32607 MiB"
C19 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\owner_message_2026-12-08_0036.txt | 2 | contains "剩余显存够用就行，100% 占用且有两个进程不是阻碍"
C20 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6376_10.4.42.241\stdout.txt | 60 | contains "unitraj_root /mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch"
C21 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6379_10.4.42.241\stdout.txt | 3 | contains "write target exists: no"
C22 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6372_10.4.42.241\stdout.txt | 330 | contains "list_recording_ids.json"
C23 | line | T5\cl999_heldout_protected_build_prep\exec_glue\tools\prep_rehearsal_inputs_02.py | 82 | contains "row['city_stratum']"
C24 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6377_10.4.42.241\stdout.txt | 193 | contains "fr = folds[m['vehicle_day']]"
C25 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\join_folds_city_01.txt | 1 | contains "in both 40 city_stratum equals list city 40 differ 0"
C26 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6377_10.4.42.241\stdout.txt | 221 | contains "('boston', 4), ('las_vegas', 23), ('pittsburgh', 3), ('singapore', 6), ('未认证', 4)"
C27 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\dev_city_pairs_01.txt | 7 | contains "未认证', 'unauthenticated_test_archive') vehicle days 4"
C28 | line | T5\cl999_heldout_protected_build_prep\exec_glue\tools\prep_rehearsal_inputs_02.py | 80 | contains "out.writerow(['window_id', 'recording_id', 'vehicle_day', 'city'])"
C29 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6374_10.4.42.241\meta.json | 6 | contains "2026-12-08T00:38:05+08:00"
C30 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\sent_scripts_sha.txt | dfa56dd96bb465844f782f239e7511c0af53a5abf95583eb9c53a2ad0975f7d1
C31 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6379_10.4.42.241\stdout.txt | 2 | contains "pid 219600 alive:"
C32 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\scripts\w3b_241_walk.sh | afa2839df231a74ae1f721cb0732cef87e0af433037770da1ae838ee2f05af4d
C33 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\count_ids_cl999d_stop01.txt | 50 | contains "ids in list 243; total occurrences 0"
C34 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6366_10.4.42.241\stdout.txt | 111 | contains "41f9583d19493dbbbab084498001226ce43f0ee478759ecd2e585dc792653c3c"
C35 | sha | T5\cl999_heldout_protected_build_prep\exec_build\scripts\pb_encrypt_list.sh | 38ed5784d8befd768710994567f1395b89c34bff5a8f1f6b6624c4e712f6646a
C36 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 10 | contains "pkill"
N01 | nocode | executor stop report of CL999D step 1: walk readings, two questions, the city rule and events
```
