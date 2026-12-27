# DenseTNT 种子 20261008 主账本在 133 上跑完：读回核对全过

Tier 1 - 若写错，后面会用错一份账本；恢复：账本文件没有改动，按本件列的记录重读即可。

Action: read-only

时间：2026-12-13 12:06。写的会话：NDPNet和DenseTNT训练准备（2）。交给：科研（8）。

Inputs: 133 的运行目录读取记录、读回记录、本机核对输出（都列在末尾）。

## 1. 结论

- 08 主账本在 133 上于 2026-12-13T11:54:23 正常结束，退出码 0 [C01][C02]。从 01:42:57 起跑 [C03]。
- 账本齐全：5,858 个窗口，3,299,254 行 [C04]，文件 28,961,202,176 字节 [C05]。
- 权重是 08 的正式权重 205d819a7d18… [C06]；动作表 7ebad77db0aa… 与 06、07 用的相同 [C07]。
- 前向脚本的摘要与 06、07 不同：08 是 cbe4d07fa950…，06、07 是 68cce20c5e9f… [C08][C17]。差别是第 53 行的顺序证书表多了 08 这一项 [C18]，12-11 交代过，也得到认可 [C19]。前向没有改。
- 结束后的读回核对全过：第一个窗口应有 962 行，读到 962 行，逐行核对没有问题 [C09]；本机再按元数据逐项核一遍，也全过 [C10]。

## 2. 文件在哪里

- 133：`/var/tmp/thsxw_dense08_root_20261211/ledger_densetnt_20261008/`（predictions.sqlite、eval.1、receipt.json）。06、07 的账本在 `/mnt/p5plus`，08 的在系统盘，位置不同。
- 运行记录：`/var/tmp/thsxw_dense08_root_20261211/runtime/full_densetnt_20261008/`。

## 3. 现在的状态

- 133 的显卡在 11:55 已空出，占用 24 MiB [C11]。
- 本会话在 133 上没有任务在跑：随跑的观察程序在读回之后自己退出 [C12]。`cl1017_t133` 这个 tmux 会话还在，里面没有我要继续跑的东西 [N01]。
- 11:55 的可用空间：系统盘 201,615,609,856 字节，`/mnt/p5plus` 80,725,331,968 字节 [C13][C14]。
- CL1067 写的是：133 的预留在 DenseTNT 08 读回之后降到 0。读回已完成，这个条件到了；改预留是 MTR 那条线的事，我没有动 [N02]。

## 4. 没有做的

- 没有读标签，没有打分，没有跑噪声 [N03]。
- 读回逐行核对的范围是第一个窗口的 962 行；全表核对的是行数和窗口数 [C04][C09]。
- 08 账本没有复制到别处。要不要留副本由科研（8）定 [N03]。

## 5. 记录

- 运行目录读取记录：`n0_entry\records\dense08_final_133_01.txt` [C15]。
- 本机核对输出：`dense08_ledger\server_tmux_20261213\CHECK_READBACK_FINAL_02.txt` [C16]。

```access
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
```

```claims
C01 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\dense08_final_133_01.txt | 15 | contains "exit_code.txt: 0"
C02 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\dense08_final_133_01.txt | 16 | contains "finished_at.txt: 2026-12-13T11:54:23+08:00"
C03 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\dense08_final_133_01.txt | 17 | contains "2026-12-13T01:42:57.787313+08:00"
C04 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\dense08_final_133_01.txt | regex ^16:.* READING .*final.*windows.: 5858, .rows.: 3299254,  | exactly 1
C05 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\dense08_final_133_01.txt | regex ^28961202176 2026-12-13T11:51:56\S* /var/tmp/thsxw_dense08_root_20261211/ledger_densetnt_20261008/predictions\.sqlite | exactly 1
C06 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_tmux_20261213\CHECK_READBACK_FINAL_02.txt | regex ^PASS metadata checkpoint_sha256: observed '205d819a7d18\w+' expected '205d819a7d18 | exactly 1
C07 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_tmux_20261213\CHECK_READBACK_FINAL_02.txt | regex ^PASS metadata action_table_sha256: observed '7ebad77db0aa\w+' expected '7ebad77db0aa | exactly 1
C08 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_tmux_20261213\CHECK_READBACK_FINAL_02.txt | regex ^PASS metadata adapter_sha256: observed 'cbe4d07fa950\w+' expected 'cbe4d07fa950 | exactly 1
C09 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_tmux_20261213\CHECK_READBACK_FINAL_02.txt | regex ^  remote PASS (rows for the first window: observed 962 expected 962)$ | exactly 1
C10 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_tmux_20261213\CHECK_READBACK_FINAL_02.txt | regex ^RESULT PASS$ | exactly 1
C11 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\dense08_final_133_01.txt | regex ^0, NVIDIA GeForce RTX 5090, 24 MiB, 0 %$ | exactly 1
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\dense08_final_133_01.txt | regex ^18:\S+ EXIT 0 DONE$ | exactly 1
C13 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\dense08_final_133_01.txt | regex ^/ +1967317549056 1665692119040 201615609856$ | exactly 2
C14 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\dense08_final_133_01.txt | regex ^/mnt/p5plus +983349346304 +892605206528 +80725331968$ | exactly 1
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\dense08_final_133_01.txt | 3373a9f7c9ddece32cf83eae130e509a066f395b33fc09ecde3785ebb6cc6ac9
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_tmux_20261213\CHECK_READBACK_FINAL_02.txt | 9599d9997bf0fe9a20d03ae884a15962df9cb4656a2d5e6ae125076810154cc8
C17 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\rows\s0_meta_20261007.json | regex ^ .adapter_sha256.: .68cce20c5e9f | exactly 1
C18 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\final_20261213\entry_s08_vs_0607.diff | regex ^53c53$ | exactly 1
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1017_02_WITHDRAW_08LEDGER_R3_20261211.md | 162 | contains "答复 05 另外认可 entry_s08"
N01 | nocode | 本会话自己建的窗口；随跑程序的退出记录见 C12
N02 | nocode | CL1067 由科研（8）写给 MTR 那条线；本会话只说明读回已完成
N03 | nocode | 本会话在 133 上的动作只有账本前向、读回和只读查询
```
