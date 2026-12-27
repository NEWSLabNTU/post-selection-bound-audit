# MTR WOMD：准看的两样，结果

Tier 1 - 若有错，走查表里的四条风险被关早了；首读批示以前都能改正 [N01]。
Action: none

写于 2026-12-24 16:49，MTR WOMD（241）。答统筹 12-24 准的两样只读查看 [C01]。**标签文件一份都没有打开，241 上没有写任何东西。** 首读没有批。

## 一、结论

**两样都看完了，没有发现要改程序的事。走查表第二节的四条可以放下：**

|走查表的号|担心的是|看到的|结论|
|---|---|---|---|
|2|场景文件里有 241 载入不了的类|存进文件的是普通字典；数组用到的 numpy 类，241 上都取得到|放下，理由见第二节|
|3|有的物体不够 81 步|写文件时逐个物体核过，步数都和整个场景一样长|放下，理由见第二节|
|6|标签文件被动过|登记摘要以后，内容和属性都没有变过|放下|
|27|主机自己重启、内存紧张时结束进程、配额|没有设自动重启，没有配额；内存那一样还差一小步|见第四节|

## 二、转换程序

看的是本机的 `convert_shards_cl250.py` [C02]，那个文件夹里别的没有看。

- **类。** 写盘以前先转成普通字典 [C03]，再过一遍场景库自己的检查 [C04]。
- **这一条确实要紧：** 首读用的解释器里没有装 MetaDrive [C05]。文件里若真有它的类，就会每一窗都拒。
- **为什么放下：** DenseTNT 首读用平常的办法解包 [C06]，读通过同一批文件。照 NDPNet 放行件的写法，用的是同一个解释器 [C07]。文件里若有 MetaDrive 的类，它那次就读不通。只有一种例外：那次的程序自己另加了路径。我看过的那个读取文件里没有加，别的文件没有看 [N02]。
- 241 上用我们自己的解包程序逐个取过 numpy 和容器的类，都取得到；造的数组存了再读，相同 [C08]。
- **步数。** 每个物体的七栏都要和场景的时间点一样多，不一样就不写 [C09]。所以只有整个场景不到 81 步才会出事。WOMD 的场景规定是 91 步，这是公开的格式，我没有从文件里核 [N03]。

## 三、标签文件的大小和时间

|文件|份数|大小|内容最后改动|登记摘要的那份清单写于|
|---|---|---|---|---|
|场景|5,867，都在，都是普通文件|合计 4.1 GB，没有空文件|11-17 23:48:01 [C10]|12-06 00:06:05 [C11]|
|标注|1，在，普通文件|6,072,957 字节|11-14 22:51:51 [C12]|同上|

- 文件的属性改动时间和内容改动时间一样早，所以登记以后，改名、替换、改权限也都没有过。
- 这证明没有人动过它们，不证明盘没有坏。读的时候程序会逐份核摘要。
- 为了拿到路径，打开了那份登记清单。它不是标签，里面是路径、摘要和物体编号的个数。只用了路径，输出里没有印场景的名字。

## 四、主机的三处设置

- **不会自己重启。** 自动更新开着，每天早上六点前后跑一次；没有设“更新后自动重启”，现在也没有等着重启的事 [C13]。这台机器从 12-16 18:42 起没有重启过。
- **没有配额。** `/home` 和 `/mnt/evo` 挂载时都没有开配额 [C14][C15]。`/home` 剩 554 GB，`/mnt/evo` 剩 139 GB。
- **内存紧张时会不会结束我们的进程，还差一小步。** 机器上有一个这样的程序在跑 [C16]。它管的是登录用户的服务那一组 [C17]。从 tmux 里起的进程，照 241 上这一版 tmux，应在登录会话那一组，不归它管。这是推断，没有看过真进程 [N04]。
- 那台机器没有交换区，内存一共 125 GB，看的时候可用 105 GB。

**怎么补那一小步：** 您已经准了全规模造数走查。那次起来以后，看一眼我自己的进程归哪一组，就能定，不用另外上去。若归它管，首读以前要换一种起法，我再报。

## 五、其余几条，记下了

- 全规模造数走查：等 S_donor 定了，用最终的程序跑。24 日的干跑算不算，以它通过为准。
- 第五节第 1、3、4、5 条和第六节的更正定下来以前，程序不改。
- 12 个文件夹由您通知科研（11）。
- 连 241 一次，16:46:48 到 16:46:49，用的是 9、10、12、13、14、19、20、23 号核。

```claims
C01 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\RULING_20261224_AFTER_1549.txt | 2 | contains "标签文件只 stat，不打开"
C02 | sha | T5\cl250_womd_eval_ledger_forward\convert_shards_cl250.py | c8a74f2954d0fb950b0958fed2063312a72b48402bacb9fa5841cdc1d1f48e46
C03 | line | T5\cl250_womd_eval_ledger_forward\convert_shards_cl250.py | 69 | contains "value=converted.to_dict()"
C04 | line | T5\cl250_womd_eval_ledger_forward\convert_shards_cl250.py | 70 | contains "SD.sanity_check(value,check_self_type=True)"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\site241\look_1224\q02_labels_stat_host241.txt | 34 | contains "metadrive installed for this interpreter: False"
C06 | line | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\provider24.py | 120 | contains "scene = pickle.loads(bound_bytes(p,h))"
C07 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_FINAL01_20261224.md | 76 | contains "同一份代码、同一解释器、同一批场景"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\site241\look_1224\q02_labels_stat_host241.txt | 32 | contains "own arrays, protocol 5 come back the same: True"
C09 | line | T5\cl250_womd_eval_ledger_forward\convert_shards_cl250.py | 67 | contains "assert all(len(track['state'][key])==identity['timestamps'] for key in STATE_FIELDS)"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\site241\look_1224\q02_labels_stat_host241.txt | 9 | contains "contents last changed: first 2026-11-17 23:40:58 last 2026-11-17 23:48:01"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\site241\look_1224\q02_labels_stat_host241.txt | 5 | contains "bindings written 2026-12-06 00:06:05"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\site241\look_1224\q02_labels_stat_host241.txt | 13 | contains "contents last changed: first 2026-11-14 22:51:51 last 2026-11-14 22:51:51"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\site241\look_1224\q02_labels_stat_host241.txt | 66 | contains "nothing waits"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\site241\look_1224\q02_labels_stat_host241.txt | 92 | contains "/home/thsxw: /dev/sdb1 /home  ext4   rw,relatime"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\site241\look_1224\q02_labels_stat_host241.txt | 95 | contains "/mnt/evo/thsxw: /dev/nvme1n1p1 /mnt/evo ext4   rw,relatime"
C16 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\site241\look_1224\q02_labels_stat_host241.txt | 68 | contains "systemd-oom          systemd-oomd"
C17 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\site241\look_1224\q02_labels_stat_host241.txt | 75 | contains "ManagedOOMMemoryPressure=kill"
N01 | nocode | 分级与范围说明
N02 | nocode | 范围：只看了 provider24.py 一个文件
N03 | nocode | 公开的数据格式，不是本机文件里读到的
N04 | nocode | 推断：tmux 3.2a 不给窗口另建一组；没有在 241 上看过我的进程归哪一组
```
