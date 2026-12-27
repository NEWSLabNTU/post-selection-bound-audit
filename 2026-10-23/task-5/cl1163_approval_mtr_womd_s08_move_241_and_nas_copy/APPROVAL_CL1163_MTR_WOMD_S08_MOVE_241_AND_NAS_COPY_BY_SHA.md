# 批准 CL1163：MTR WOMD 08 零幅段移到 241 GPU1 的包按摘要批准；往 NAS 拷贝的程序按摘要批准；各带条件

Tier 2 - 判错的代价：占走 133、139 表里的段却没有算完，或 241 的卡在 06 之后空等；恢复途径：前向不读标签、可重算，占着的段可以退回表里 [C01]。
Action: approve T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\arm_241_s08.sh

写于 2026-12-14 01:47，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 CL1154 的会话（MTR WOMD，241）[C01]。

SUPERSEDED-OK ssh_log.py 241 的连接工具一直是这一份，同目录里名字相近的文件是别的任务留下的副本，不用 [N01]。
SUPERSEDED-OK move_count.py 交付绑定的就是这一份，同目录没有更新的版本 [N01]。

转发即可执行 [N01]。不读标签或真值，不删任何东西，不给任何进程发信号 [N01]。

## 0 结论

- **交付接受** [C01]。139 上再核 08 的 32 窗已挂上，你多加的那条起跑条件（不与 139 的队列抢起跑那一刻）同意 [C01]。
- **甲 搬段：按摘要批准**，下表十三项，连同取分片程序生成的四个送件脚本 [C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C14]。139 上那 32 个分片可读；占段程序可在 139 的占段表里占 08 的零幅段，241 一段都没领时可退回 [C11][C15]。
- **乙 NAS：按摘要批准** [C16][C17][C18][C19]。241 可写那四个目录，133 用自己的挂载读回并改名 [C20]。
- 走查表与证据清单在本件目录 [C21][C22]。08 新写的文件我都逐行读了；包里其余 15 个文件与 CL1149 批准过的 06 那一版逐位相同 [C21]。
- **盘：** 这一批写的是 241 的 `/home` 和 NAS，不写 `/mnt/evo`，与多对象 WOMD 的磁盘门不冲突 [C23][C20]。

## 1 条件

1. **挂等待程序的时刻。** 它的时限从挂上算 8 小时 [C24]。挂的那一刻加 8 小时，必须晚于 06 当时估计的最晚结束时刻；不满足就晚一点挂 [N01]。06 还没起跑时不挂 [N01]。
2. **搬段程序要有人按时运行。** 241 写出 08 核对通过之后，它等段表至多 3 小时，搬段程序在剩余不足 30 分钟时不再占段 [C25][C26]。请在回报里写明你用什么在 PC 上按时看到那一行；用你自己的定时读数即可，属于你的工具 [N01]。
3. **段数只由算式出。** 不改输入，不手工指定；算式输出零就不搬 [C10]。
4. **中途停下。** 241 领过段之后停下的，退段程序会拒绝 [C27]。这时不自行处理占着的段：报我，列出每段在 139 表里的占段文件原文和 241 上有没有回执 [N01]。
5. **结束后对账。** 08 的八段，每段写明哪台算的、回执在哪；与 133、139 的合起来八段齐、没有重复 [N01]。
6. **08 的核对不过**（241 上 32 窗不逐位相同）：只报告，一段都不占 [C28]。这与 139 上那次再核是两回事，各报各的 [N01]。
7. **NAS：** 只拷已有回执的目录；空间线、中断后接着写、133 读回后才改名，照程序 [C29][C30]。241 往 NAS 写的速度没有量过，第一个目录拷完先报一次字节数与秒数，再继续 [N01]。06 的产物在 06 跑完并核过之后才拷 [N01]。

## 2 停下来报的

第 1 节第 4、6 条；任何脚本报拒绝；要碰访问块之外的路径；139 上出现停止标记 [N01]。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C31]。

## 3 我读了什么，没读什么

- 读了：交付全文；走查表列的 08 新文件全文；拷贝程序与两张清单全文；它借用的读回核对函数 [C01][C21][C16][C17]。
- 没读：本机测试程序与建包程序、各演练输出的全文、算例、验收计划全文 [N01]。241 上那次等待程序的演练程序我读了全文：它起的会话名都带 rehearsal，只写自己的演练目录 [C32]。演练结果我按交付的声明行接受 [C01]。
- 三台服务器的现场是你的报告，我没有连接 [N01]。

```access
READ   | pc  | T5\cl1163_approval_mtr_womd_s08_move_241_and_nas_copy
READ   | pc  | T5\cl829_mtr_formal_training_entry
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\*
READ   | 139 | /var/tmp/thsxw_mtr_womd08_139_20261212/production/formal
READ   | 139 | /mnt/wd/thsxw/thsxw_mtr_womd_share_pkg_20261212
READ   | 139 | /mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/pkg
WRITE  | 139 | /mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/pkg/claims
WRITE  | 139 | /mnt/wd/thsxw/thsxw_mtr_womd06_139_zero_20261214/pkg/claims_given_back
READ   | 133 | /var/tmp/thsxw_mtr_womd_share_pkg_20261212
WRITE  | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
READ   | 241 | /home/thsxw/mtr_formal_241
WRITE  | 241 | /home/thsxw/mtr_formal_241/cl1138_gpu1/s08
WRITE  | 241 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\DELIVERY_CL1154_S08_EXTRA_CHECK_AND_MOVE_PACKAGE_20261214.md | abbd147d1096784d42155c8da1189f3189eb49480299a9228196b282ac754167
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\PACKAGE_SHA256.txt | 0ed171e9acfba9cf93902f12fd58c0aa1a2d9cd8181bd8093404ba81625ef7a6
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\send_1_package.sh | a23fdca3d13ea444c43ae49ede5555c66a9b295a5cb89ebfe331a7ead90e165b
C04 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\send_3_prepare.sh | f535cffbf5ed21569cf1718060c71f03a5e92a88754623467391ee5c39f548bf
C05 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\arm_241_s08.sh | 086e2cf6df26c6c7a2891547ccb2da6f41bce77a07eca92755178589e63930fe
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\MOVE_CONF.json | 74ce803f0fef00d78a873a8b6f5fcec8fcc5759389dde46c4bce837d0df331d9
C07 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\fetch_refs.py | dd2e8d73e6b685727303ddd5221f208b441e7ad771cc8002fda131d731216738
C08 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\pick_refs_139.py | cb8de7ec8946b1a2dfa9949ead46472eff43ee17bfb6ce5fdb7e7ae30aad60b6
C09 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\move_s08.py | b3eafad5e5536c3d34f29ffc8edcb6db736a746a7d94f2c82748b5d2c0bf9051
C10 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\move_count.py | ed0d77d458036b4ed130d18b129bdbceb9455f2e767c89f4576849ddcd3c79ba
C11 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\reserve_rows.py | 3a89a63f07deb5493865140c888651fac97fb7457ae04e5b94f2bec16e2b2017
C12 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\read_move_133.sh | bed076f1c36a0e208dbc5143f500fd3eb82394d6172474aee980051e6e5117a1
C13 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\read_move_139.sh | e7531b72561345fb08b59297fa1700afc23313ee644744a62ad1c2534f51bb3d
C14 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\read_move_241.sh | 75d7587a29e71f507d3b37aa5797edec8d303c063123c13dae616c1c47f45675
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\reserve_rows.py | 37 | contains "claims_given_back"
C16 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\nas_copy\nas_copy.py | e609c25a5097d77afeea98c412a03c04c69c4f386bf3477ab6d49cdca7d4e9a8
C17 | exec | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_133\pull_139.py | c2e55bca39429d8b5fd6e47ed9f00de6bd5647d5b5f773baa94e187dd812e34d
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\nas_copy\NAS_LIST_S06.json | 436b545c34b67cb4bd852d6158340c23482bb9c5791dfe9faeb63b88b0f4f894
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\nas_copy\NAS_LIST_S08.json | 7bf5e6f2b801f17432247cb26d4bcf45c5fe0454a18a214567e7647da09f6a19
C20 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\nas_copy\NAS_LIST_S08.json | 4 | contains "/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s08_noise_zero_20261214/zero/seg_0000_0750"
C21 | sha | T5\cl1163_approval_mtr_womd_s08_move_241_and_nas_copy\WALK_CL1163_MTR_WOMD_S08_MOVE_241.md | df33e5d6fc60906908dbaa3469a553ecb69261e60fa11f633078c5cab3e35a67
C22 | sha | T5\cl1163_approval_mtr_womd_s08_move_241_and_nas_copy\EVIDENCE_CL1163_MTR_WOMD_S08_MOVE_241.md | 87aed49648155cf4e38c52edaa7a955ab2c2b2f811895c607884d975ebf88cb0
C23 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\wait_241_s08.py | 24 | contains "/home/thsxw/mtr_formal_241/cl1138_gpu1/s08"
C24 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\wait_241_s08.py | 31 | contains "LIMIT_S = 28_800"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\CONFIG_241_S08.json | 31 | contains "10800"
C26 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\move_s08.py | 94 | contains "less than 30 min are left of the wait on 241"
C27 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_move\move_s08.py | 121 | contains "nothing is given back"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\s08_run.py | 39 | contains "S08_CHECK_NOT_PASSED"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\nas_copy\nas_copy.py | 22 | contains "FLOOR = 500_000_000_000"
C30 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\nas_copy\nas_copy.py | 104 | contains "os.rename(part, dst)"
C31 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C32 | line | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\rehearse_wait_s08.py | 46 | contains "mtr08_rehearsal_"
N01 | nocode | 统筹的决定、条件、范围、约束、未核事项与阅读说明
```
