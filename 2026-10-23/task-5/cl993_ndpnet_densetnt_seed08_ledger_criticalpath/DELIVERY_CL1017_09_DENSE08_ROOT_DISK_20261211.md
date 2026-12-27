# 交付 CL1017-09：DenseTNT 08 主账本的运行目录和全部输出改到 133 根分区 [C01]

Tier 1 - 若写错，08 主账本到时开不起来，或者写到快满的 /mnt/p5plus 上；恢复：新目录和脚本都在，改后可重做空跑，主账本还没开跑 [N01]。
Action: run [C02]
Inputs: 补充 09 [C01]。133 上的写入只在新目录 /var/tmp/thsxw_dense08_root_20261211 [C11]；/mnt/p5plus 上只读 [C44]。下游：08 主账本开跑、首段进度、回读，照补充 02 第 3 节。

写于 2026-12-11 23:16，「NDPNet 和 DenseTNT 训练准备（2）」执行会话。时间为 UTC+08。

## 1 新目录和那块盘

- **路径：** `/var/tmp/thsxw_dense08_root_20261211`，在根分区 /dev/nvme0n1p2（ext4，挂在 /）上 [C10]。
  - 权限 700，属 thsxw [C11]。
  - /var/tmp 没有按天数清理的规则：tmp.conf 里 30 天那一行是注释掉的 [C17]。
- **可用字节：**
  - 23:10:29 开跑脚本空跑读到 395,814,215,680 B [C12]；
  - 23:11:08 演练后读到 395,763,335,168 B [C13]。
  - 门槛是 07 账本目录的大小 29,016,860,839 B [C14]。开跑脚本现在用 statvfs 量新目录这块盘 [C16]，与门槛比 [C15]。
  - 根分区还有 MTR 线在用，补充 10 让它起新段前给这 29,016,860,839 B 留出来 [C59]。
- **新目录下放：**
  - `runtime/`：TMPDIR 和各缓存，08 的运行目录 `runtime/full_densetnt_20261008` 也建在这里；
  - `checkpoints/densetnt/20261008/`：权重和完训回执，拷贝时写入；
  - `ledger_densetnt_20261008/`：主账本输出；
  - `run_ledger_08_root.sh`：新的包装脚本；
  - `dryrun/`：这次的演练。
- **留在 /mnt/p5plus、只读的：** 入口 entry_s08 [C23]、venv、sources、输入 native_v1（含动作表）、numpy 1.26.4 目录 [N02]。
  - 133 上入口两个文件的摘要与开跑脚本核的一致：predict_ledger_133.py [C18]，run_ledger_133.sh [C19]（开跑脚本核的值 [C20]）。
- **权重也挪进新目录：** 拷贝发生在开跑前，那时 /mnt/p5plus 可能已经满了；挪过来就不靠那块盘 [N02]。

## 2 改了什么（都是新文件，旧文件一个没动）[N02]

| 新文件 | 从哪来 | 改了什么 | SHA-256 |
|---|---|---|---|
| `dense08_ledger/scripts_r2/run_ledger_08_root.sh` | entry_s08 的 run_ledger_133.sh | 新增 N 变量 [C21]；TMPDIR 和各缓存 [C68]、`--checkpoint` [C22]、`--output` [C67] 改到新目录；入口目录不变 [C23] | [C24] |
| `dense08_ledger/scripts_r2/launch08_02.sh` | launch08_01.sh | 运行目录、权重目录、空间、输出不存在的检查改到新目录 [C16]；核包装的摘要 [C25]；supervise 调新包装 [C26]；加 `dry` 参数：核完就退出，不建目录、不起进程 [C43] | [C02] |
| `dense08_ledger/scripts_r2/read08_root.sh` | read08.sh | 运行目录、写入进程的 `--output`、账本、可用空间都读新目录 | [C27] |
| `dense08_ledger/scripts_r2/readback08_root.sh` | dense07 readback133.sh | 账本读新目录 | [C28] |
| `dense08_ledger/tools/transfer08_root.py` | transfer08.py | 133 目的地改到新目录；本机副本放 records/transfer08_root | [C29] |
| `dense08_ledger/tools/check_readback08_root_02.py` | dense07 check_readback.py | 检查点路径改新目录；入口摘要改用 08 的入口（见下） | [C30] |
| `dense08_ledger/scripts_r2/deploy08_root_01.sh` | 新写 | 建新目录，放包装脚本并核摘要 | [C03] |
| `dense08_ledger/scripts_r2/rehearsal08_root_02.sh` | 新写 | CPU 演练 | [C04] |

- **生成和记录：**
  - 包装、开跑、读进度、回读、拷贝这五个文件，由 `tools/make_s08_scripts_r2.py` 从已交付文件派生；每处替换都断言只出现一次，源文件先核摘要 [C31]。
  - transfer08_root.py 和 check_readback08_root.py 生成在 scripts_r2，随后挪到 tools；差异记录里写的是生成时的位置 [N02]。
  - 逐行差异在 `dense08_ledger/outputs/DIFF_S08_R2_20261211.txt` [C32]。
  - 回读核对器 02 版由 `tools/make_check_readback08_root_02.py` 派生 [C33]。
- **回读核对器顺手修了一处：**
  - 07 的核对器要求账本元数据里的入口摘要等于 07 入口的摘要 [C34]。
  - 08 跑的是 entry_s08，元数据会写 cbe4d07f…（演练的元数据就是这个值 [C50]），所以 08 回读时这一项必然失败，跟换盘无关 [C34]。
  - 02 版改成要 entry_s08 的摘要，并断言它和开跑脚本核的是同一个值。
  - 测试四种情况都对：正常一份通过；旧检查点路径、07 入口摘要 [C35]、别的权重摘要，各改一处都失败。总结果 PASS [C36]。
- **作废：**
  - launch08_01.sh、read08.sh、transfer08.py 以后不用。
  - `rehearsal08_root_01.sh` 没跑过，由 02 版取代 [C37]。
  - `check_readback08_root.py` 由 02 版取代。
- **前向代码、入口和数值都没改：**
  - 入口两个文件照旧 [C18][C19]；
  - 包装只改了路径 [C21][C22]。
- **本机语法核对：**
  - 七个脚本 bash -n、三段内嵌 python、两个工具文件，以及开跑脚本绑的包装摘要，都通过 [C38]。核对器是 02 版 [C39]。

## 3 空跑核对（不占卡）

1. **建目录，23:10:24** [C40]：
   - 包装脚本落地后核摘要 OK [C41]。
2. **开跑脚本 dry 模式，23:10:29** [C42]：
   - 开跑前那些核对都跑过了 [C43]：
     - 入口两个文件的摘要；
     - 包装的摘要；
     - 新旧两处输出目录都不存在、运行目录不存在；
     - 新盘可用字节不低于门槛 [C12]。
   - 又在新目录 runtime 下写了 1 MiB，并落盘 [C43]。
   - 权重和回执还没拷，dry 模式跳过这一项，并照实打印出来 [C66]。
   - 没建运行目录，没起进程。
3. **CPU 演练，23:11:01–23:11:08** [C45]：
   - 设置：入口原样，用它自带的 --rehearsal 模式，挑一个窗、跑它的全部动作 [C47]；07 权重；看不到 CUDA；nice 19，单线程。
   - 结果：退出 0，用时 6 秒 [C46]，4 条预测 [C47]。
   - 写到哪：SQLite 在新目录的 dryrun 下 [C48]；缓存文件也落在新目录的 runtime 下 [C49]。
   - /mnt/p5plus 工作目录下，比演练前的标记文件新的文件有 0 个 [C44]。
   - 元数据里的入口摘要 [C50] 和动作代码摘要 [C51]，就是开跑时会用的那两个文件。

## 4 要统筹知道的

1. **卡上有别的账号的进程，开跑可能一直等下去。**
   - 22:33 等待脚本读到 teacup1117 的两个进程 [C52][C53]；
   - 23:10 空跑读到 MTR 06 证书的进程 [C54]，加上 teacup1117 的两个 [C55]。
   - 开跑脚本和等待脚本都要求卡上没有任何计算进程才开跑 [C56][C57]；补充 02 写的条件是 MTR 06 证书算完 [C58]。
   - 到时 teacup1117 的进程若还在，08 就一直等，等待脚本的上限是 12-14 12:00 [C60]。
   - 这条判据我不改，请你定：能不能和其他账号的进程同卡开跑。
2. **/mnt/p5plus 从 22:48:45 起没再降：**
   - 22:59:59 [C61]、23:10:24 [C62]、23:11:08 [C63] 读到的都是 38,194,937,856 B。
   - 是谁在写、还会不会接着写，我不知道 [N03]。
3. **本机 WSL 被我启动过（违反负责人 12-07 的指令）。**
   - 我写的三个本机核对脚本用不带路径的 `bash -n` 查语法；在这台机器上，它找到的是 C:\Windows\System32\bash.exe，也就是 WSL 的启动器。
   - 默认分发是 D:\WSL\Ubuntu-22.04 [C64]。23:03 前后起过两回，能确认（报错前缀是 /bin/bash，wslrelay 23:03:14 起）[C64]。
   - 20:30 前后、20:32 前后另有两次同样的调用，按同样的查找顺序也是 WSL；这两次只有输出，没有别的直接证据 [N03]。
   - 23:05:42 看进程时，WSL 已经自己退出。我没有运行 wsl.exe，没有关 WSL，没有碰 vhdx。
   - 经过和改正见 `dense08_ledger/records/INCIDENT_WSL_BASH_20261211.txt` [C64]。
   - 用过 WSL 的第一版核对器保留不动 [C65]；现在的核对器写死用 Git 的 bash [C39]。

SUPERSEDED-OK check_s08_scripts_r2.py 绑定它只为记下事故里用过的那一版；现行的是 check_s08_scripts_r2_02.py [C39]。

## 5 接下来

- **照常等开跑条件。** 等待脚本没停，也不用重启：它看 118 的回执和 133 卡上的进程，不看 /mnt/p5plus [C57]。
- **条件满足后，依次：**
  1. 用 transfer08_root.py 把权重和回执拷进新目录；
  2. 用 launch08_02.sh 开跑；
  3. 用 read08_root.sh 读首段进度，之后约每 60 分钟读一次；
  4. 跑完后，用 readback08_root.sh 加 check_readback08_root_02.py 回读。
- **其余照补充 02 第 3 节。**

```access
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
READ   | pc  | T5\cl635_skills_release_active
```

```claims
C01 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_09_DENSE08_OUTPUT_DISK.md | 9d23a57c6797bcf477dd6233f9f1266725b51316f72071032bc890b6352f8407
C02 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\launch08_02.sh | f1be06541393d9e96d90f8d75c60cb331b7c6f5093059fd8019a0106200f4558
C03 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\deploy08_root_01.sh | 5a1e93280efeb0d478fd7dd466facd670ac78d5918df3015d9998762070b15d5
C04 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\rehearsal08_root_02.sh | 77bb329aa983c7ee0c5c2a2a9eb4678ca1ea57ec25959afb44bb2f6e2bc3cdc1
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\probe133_root_01.txt | 14 | contains "/dev/nvme0n1p2 ext4"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\deploy08_root_01.txt | 23 | contains "MODE 700 thsxw:users /var/tmp/thsxw_dense08_root_20261211"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\launch08_02_dry_01.txt | 9 | contains "395814215680"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\rehearsal08_root_02.txt | 58 | contains "395763335168"
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\probe133_root_01.txt | 39 | contains "29016860839"
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\launch08_02.sh | 34 | contains "assert avail >= 29016860839"
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\launch08_02.sh | 33 | contains "v = os.statvfs(str(root))"
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\probe133_root_01.txt | 23 | contains "#q /var/tmp 1777 root root 30d"
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\probe133_root_01.txt | 26 | contains "cbe4d07fa950cd9380ffe7bf433b13ca09460630f70c2c9b771e256a80e4bf9e"
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\probe133_root_01.txt | 27 | contains "50467547be0081e452ea91eaac6b567b13a5914d535ecaf03382e0cb88ca541c"
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\launch08_02.sh | 14 | contains "cbe4d07fa950cd9380ffe7bf433b13ca09460630f70c2c9b771e256a80e4bf9e"
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\run_ledger_08_root.sh | 4 | contains "N=/var/tmp/thsxw_dense08_root_20261211"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\run_ledger_08_root.sh | 11 | contains "$N/checkpoints/$MODEL/$SEED/$NAME"
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\run_ledger_08_root.sh | 10 | contains "$W/entry_s08"
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\run_ledger_08_root.sh | a3ee0ecddba5dd8b0cf37a18779bdc90aa25f86c9ec2243dcf78cddf054505ba
C25 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\launch08_02.sh | 17 | contains "a3ee0ecddba5dd8b0cf37a18779bdc90aa25f86c9ec2243dcf78cddf054505ba"
C26 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\launch08_02.sh | 48 | contains "bash /var/tmp/thsxw_dense08_root_20261211/run_ledger_08_root.sh densetnt 20261008 cuda:0"
C27 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\read08_root.sh | b83de735190aeef83a67fb057d2067f7307fae8fa9f7f4b4250cfe130feb5358
C28 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\readback08_root.sh | 4811d95887bcbfa92b6773ae86604486daba94b73a046d83eb67e74ffc8818e2
C29 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\transfer08_root.py | 1e1222666aba3d55e56cfdd968f9913faaa4b578ca11abedb36763354d7f57b5
C30 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\check_readback08_root_02.py | 43ac09e90c7fafb32ded065b42ffaa6431c082538cd4972fb8a77ce7c3ee4970
C31 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\make_s08_scripts_r2.py | da2f15f866f7d5e5257669160019ed6adac47e201d164738a367f136108e8bf2
C32 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\DIFF_S08_R2_20261211.txt | 73aeff84a1681af129d991187fe5ce9d4dc46ecaf9b41f5a6bf809d67fae28de
C33 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\make_check_readback08_root_02.py | 15687fb5d0b71f812776be4f32fb6f99768b623bd3245a7bd6bebdb1285ba511
C34 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\check_readback08_root.py | 39 | contains "manifest['entry/predict_ledger_133.py']"
C35 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\TEST_CHECK_READBACK08_ROOT_02_20261211.txt | 3 | contains "PASS case 07 adapter digest: exit 1 wanted 1"
C36 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\TEST_CHECK_READBACK08_ROOT_02_20261211.txt | 6 | contains "RESULT PASS"
C37 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\rehearsal08_root_01.sh | d7ba17a7bbc16ca53e2277db06e103efee4b51dbad3fc4db7dbea3003a0f96fb
C38 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\outputs\CHECK_S08_R2_20261211_03.txt | 22 | contains "RESULT PASS"
C39 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\check_s08_scripts_r2_02.py | 69a8701db7a7e19d8bec9480f924f5c57f94288c3a1d862997c07d079dd92c9c
C40 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\deploy08_root_01.txt | 7 | contains "START 2026-12-11T23:10:24+08:00"
C41 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\deploy08_root_01.txt | 9 | contains "run_ledger_08_root.sh: OK"
C42 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\launch08_02_dry_01.txt | 1 | contains "PC_START 2026-12-11T23:10:28"
C43 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\launch08_02_dry_01.txt | 9 | contains "1 MiB written and synced in /var/tmp/thsxw_dense08_root_20261211/runtime"
C66 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\launch08_02_dry_01.txt | 7 | contains "DRY weight and receipt not yet in"
C44 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\rehearsal08_root_02.txt | 55 | contains "W_CHANGED_COUNT 0"
C45 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\rehearsal08_root_02.txt | 7 | contains "START 2026-12-11T23:11:01+08:00"
C46 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\rehearsal08_root_02.txt | 16 | contains "REHEARSAL_EXIT 0 SECONDS 6"
C47 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\rehearsal08_root_02.txt | regex predictions.: 4,$ | exactly 1
C48 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\rehearsal08_root_02.txt | 22 | contains "49152 Dec 11 23:11 predictions.sqlite"
C49 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\rehearsal08_root_02.txt | 29 | contains "fontlist-v330.json"
C50 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\rehearsal08_root_02.txt | 48 | contains "cbe4d07fa950cd9380ffe7bf433b13ca09460630f70c2c9b771e256a80e4bf9e"
C51 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\rehearsal08_root_02.txt | 49 | contains "36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a"
C52 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\records\wait08_20261211_01.log | 36 | contains "=== POLL 2026-12-11T22:33:22"
C53 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\records\wait08_20261211_01.log | 49 | contains "teacup1117_carla0916"
C54 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\launch08_02_dry_01.txt | 8 | contains "mtr_womd06_certificate_133_replay_20261210"
C55 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\launch08_02_dry_01.txt | 8 | contains "/home/teacup1117/deepsight_work/venv/bin/python"
C56 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\launch08_02.sh | 32 | contains "assert apps == ''"
C57 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\wait08.py | 71 | contains "if apps == '':"
C58 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_02_DENSETNT_SCOPE_AND_08_LEDGER.md | 37 | contains "133 GPU0 上 MTR WOMD 06 证书的计算已经结束"
C59 | line | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_10_MTR_133_ROOT_SPACE.md | 21 | contains "不少于 DenseTNT 07 账本目录（29,016,860,839 B"
C60 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\wait08.py | 28 | contains "CAP = datetime.datetime(2026, 12, 14, 12, 0"
C61 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\probe133_root_01.txt | 12 | contains "38194937856  97% /mnt/p5plus"
C62 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\deploy08_root_01.txt | 26 | contains "38194937856  97% /mnt/p5plus"
C63 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\rehearsal08_root_02.txt | 59 | contains "38194937856  97% /mnt/p5plus"
C64 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\records\INCIDENT_WSL_BASH_20261211.txt | 3922d6e4008181990a8aad01715242f56ade9956d101a78c43f499e7c4f79197
C67 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\run_ledger_08_root.sh | 11 | contains "$N/ledger_${MODEL}_${SEED}"
C68 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\run_ledger_08_root.sh | 8 | contains "$N/runtime"
C65 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\tools\check_s08_scripts_r2.py | 742770817e1af154a045ec34a09efe5080c10747d08c0e4b41b4652a06f5b258
N01 | nocode | 补充 09 的安排由统筹给出：08 主账本的输出挪到 133 根分区，其余照补充 02
N02 | nocode | 执行会话自己的工程处理与文件放置，事后记录
N03 | nocode | 执行会话不知道的事，照实写不知道
```
