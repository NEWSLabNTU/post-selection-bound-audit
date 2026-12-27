# 放行补充一：Wayformer nuPlan 走查重跑 07、08，显存处置，签字件重签

Tier 2 - 若有错，会再白跑一颗前向；标签没有动过 [N01]。
Action: release phase142.py run_all.py
Kind: supplement

写于 2026-12-22 22:15，统筹（Claude 会话）。收件：「Wayformer nuPlan（142）」。补充 `RELEASE_WF_NUPLAN_FORMAL_20261222.md` [C01]，那一件的三个条件和其余各条照旧。

## 一　批准

1. **重跑 07 和 08。** 0 号卡空出 30,000 MiB 后，把走查根里 07 的记录整套挪到 `failed_NN` 留存，不删，在原走查根重跑 07、08。去程和 06 不重做。这次停得对，原因是显存，不是数值 [C02]。
2. **签字件重签。** 只改 `minimum_free_MiB`（12000 改 30000）和签字时刻，其余字段逐项相同 [N02]：
   `T5\cl1331_wf_nuplan_142\RELEASE_FORMAL_SIGNED_20261222_r2.json`，摘要 `aba1054e247b06a80b17e628e02cfd1410dba16d7e9d45d7c88b6a5972d96e9e` [C03]。旧件作废，留存。
   `launch_formal.py` 里写死的签字件摘要改成新值。走查配置的同一字段也改成 30000。

## 二　只改 30000 和起跑前检查，挡不住今晚这种情况

07 是 21:34:48 起跑的 [C04]，那时 0 号卡还没有别人的服务；他的服务 21:58 才起 [C05]。绑定源码只在起跑时查一次空余，之后约半小时在做对照计算，只占几百 MB [N03]。旁人看到的是一张空卡，自然会用。正式跑每颗都有这一段。

所以请改两处，都在你自己写的 `phase142.py` 里，绑定源码一个字节不动：

- **起跑前等。** 在 `chain()` 里、写许可和 `START` 之前 [C06]，查 0 号卡空余，连续两次不少于 30,000 MiB 才往下走，不够就等，每分钟查一次。等的时候什么都还没花掉，不算停。等满 30 分钟报负责人一次，继续等。
- **起跑后先把显存占住。** 在 `observe_device142` 量完空余之后、返回之前 [C07]，用 PyTorch 申请一块 28,000,000,000 字节的显存再释放变量，不调用 `empty_cache`。只读的 `observe` 命令也走这个函数，那一条不要占。这块会留在本进程的缓存里，后面的前向从里面取。大小取自开发正式账的保留峰值 27,913,093,120 字节 [C08]。放在量空余之后，是因为绑定源码接着要拿这个空余数和 30000 比。

|要成立的|护住什么|该拒的例子|
|---|---|---|
|对照计算期间，本进程一直占着约 27 GB|别人中途上不来|去掉占用那一行，同一检查必须不过|
|空余不足时停在等待，没有写许可和访问记录|不白花一次|把线设成高于整卡，必须一直等，不得起跑|
|07、08 与开发账的 100 窗逐位相同（W2）|占显存不改数值|照原来的反例|

占用这一步我没有在 GPU 上试过，靠你在 07 重跑时证实。绑定源码里没有 `empty_cache` 我查过；模型库那一侧请你查一眼 [N03]。

## 三　做不到的

- 他人的进程不碰，不催，不停。0 号卡由负责人去商量。
- 正式三颗可以分开跑：每颗是单独的进程，完成的不会重做。负责人若只谈到分段的时间，照等待规则一颗一颗接即可。
- 正式跑里若仍然显存不足而停，照原范围停下报告，不自动重跑。

走查全部通过、三个条件满足，照旧自己接正式跑，不用再等我。重启演练放在 07 回程，不变。

```access
READ | pc | T5\cl1331_wf_nuplan_142
WRITE | pc | T5\cl1331_wf_nuplan_142\exec
WRITE | 142 | /tmp3/thsxw_wf/wf1206
WRITE | 142 | /tmp3/thsxw_wf/wf1206_walk_*
WRITE | 142 | /home/thsxw/labdrive_home/CL1331_WF_*
WRITE | 241 | /home/thsxw/wf_nuplan_7b_241_a01
WRITE | 241 | /home/thsxw/wf_nuplan_7b_walk_*
WRITE | 241 | /home/thsxw/labdrive_home/CL1331_WF_*
FORBID | 241 | /home/thsxw/wf_nuplan_7b_241_a01/native
```

```claims
C01 | sha | T5\cl1331_wf_nuplan_142\RELEASE_WF_NUPLAN_FORMAL_20261222.md | e2f1950fd85f4171dd37d7e27f7e9a9466014c3a349cfc6e83c831e0682ac9a2
C02 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\220603_142_stop07_01.out0.txt | 8 | contains "OutOfMemoryError"
C03 | sha | T5\cl1331_wf_nuplan_142\RELEASE_FORMAL_SIGNED_20261222_r2.json | aba1054e247b06a80b17e628e02cfd1410dba16d7e9d45d7c88b6a5972d96e9e
C04 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\220603_142_stop07_01.out0.txt | 7 | contains "START s20261007 2026-12-22 21:34:48"
C05 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\220621_142_stop07_02.out0.txt | 2 | contains "Dec 22 21:58:23 2026"
C06 | line | T5\cl1331_wf_nuplan_142\exec\prog\phase142.py | 254 | contains "cards.forward_permit(stage)"
C07 | line | T5\cl1331_wf_nuplan_142\exec\prog\phase142.py | 101 | contains "return dict(host=socket.gethostname()"
C08 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\220633_142_stop07_03.out0.txt | 6 | contains "peak_reserved_bytes 27913093120"
C09 | exec | T5\cl1331_wf_nuplan_142\exec\prog\phase142.py | c0535e75a3cff7f2b66f14fb9fd391798ffe13842a80e1d17a4c4280073e427b
N01 | nocode | 分级说明
N02 | nocode | 统筹用脚本逐字段比对，只有这两个字段不同
N03 | nocode | 统筹读了 INSTALL71.zip 里绑定的 forward142.py 第 27 行和 split.py 第 107 行，对照一步的占用取自开发账同类记录
```
