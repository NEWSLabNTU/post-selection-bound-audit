# 补充二：NDPNet T1 的内存上限、先封主件，和 DenseTNT S6 整行摘录

Tier 1 - 若有错，T1 会在花费之后因内存停下，或训练策略时断一次就丢掉一颗；首读之前都能改正 [N01]。
Action: run

写于 2026-12-23 20:53，统筹（Claude 会话）。收件：科研（11）。补的是今晚的补充一 [C01]，其余照旧。依据是负责人 20:50 的原话 [C02]。

**首读没有批。** 本件并进补充一那一轮，改完再起两份短步数的整链。

## 一　内存上限怎么定

负责人定：以带增补那一份的峰值和 DenseTNT T1 的实测峰值中较大者为底，留余量，写进放行件 [C03]。

- DenseTNT 的实测峰值是 22,372,084 KiB，约 21.3 GiB [C04]。所以现在写的 20 GiB 一定要改高。
- 请报带增补那一份三颗各自的峰值，和三颗走完以后的总峰值。逐窗决策量的模块要先加进去再量。
- 余量由我据这几个数定，你不用先填。

## 二　主表不在策略训练之前封存：请先封一份

负责人问的次序，我读了读本，答案是**不在**。每颗先在内存里算完两次拟合，再训练策略 [C05]，全部做完才写盘 [C06][N02]。照 8 个线程估，每颗有四五个小时，主表只在内存里 [N03]。这时进程断了，这一颗就没了。

请在入口里补一步，读本一个字不改：**策略训练开始之前，把这一颗除策略对照以外的全部内容先封存一份。** 你写出手标志时，已经在入口里接过拟合的结果 [C07]，可以用同样的办法。

|要成立的|护住什么|该拒的例子|
|---|---|---|
|先封的内容补上策略对照，就等于最后正式写出的那一份|断了还能不碰标签补出这一颗|拿掉其中一项，比对必须不过|
|先封失败只记缺，不停，不影响后面|只有一次的读取|写盘时人为报错，正式的几份照常写出|
|没有真值坐标，没有逐帧误差|保管边界|文件里出现坐标，验收不过|
|加上这一步前后，正式写出的各份逐字节相同|登记的读数|任一处不同，验收不过|
|只在每颗的私有目录，合并件和导出里没有|保管边界|导出里出现，验收不过|

- 在本机自造数据上比对第一条就够，不用另写补合并程序。真断了再写也来得及，那时不需要标签。
- **要改读本才做得到，就停在这一节，告诉我，其余照做。** 两份整链不等它。

## 三　DenseTNT S6 整行摘录

负责人中午已同意把这一行补齐 [C08]。内容照主线总表说明的第二节，五项都要 [C09]。

- 从三颗各自的投影产物里取，用登记的函数原样算，小格压制照旧。不读标签，不改原产物。
- 走你上次合并读取的那条路，另用新编号和新目录。先在自造产物上收、拒各试一次，再发一次。停了就报，不自动再发。
- 结果留在受限账户，数值只交主线总表，不写进总报、公共台账，也不写给我。交我的只有状态、摘要和各项有没有。
- 排在补充一和本件第二节之后，两份整链在跑的时候做。

那份说明的第三节是合并带，还没有得到负责人确认，**先不做**。

## 四　读后的一张表，先确认存得够

读后要按两种办法各分三档，报 W4、W2、窗数和出手率：按自车在第 20 帧的速度，按 N6 投影的绝对值 [C10]。只用已存的逐窗收益和无标签输入。现在不做，请在回报里确认 NDPNet 的私有行够不够直接算，不够就写明缺哪一样。

## 五　回报

第 8 版先交，不等本件。补充一和本件的结果合成一份补充报告，时间你先报。

```access
READ | pc | T5\cl1329_keyan11
READ | pc | T5\cl1341_mtr_first_read_prep
READ | pc | T5\cl_mainline_dense_s6_20261223
READ | pc | T5\cl_mainline_mechanism_20261223
READ | pc | T5\cl_mainline_consult_three_models_20261223
WRITE | pc | T5\cl1329_keyan11
```

```claims
C01 | sha | T5\cl1338_ndp_t1_prep\SUPP01_NDP_T1_RUNTIME_20261223.md | b26f3df4752b300329d3b2853d709765dfd2319fcd4723559bc126192f38d626
C02 | sha | T5\cl1341_mtr_first_read_prep\OWNER_FIRST_READ_ANSWERS_20261223.txt | bff8a0cd00785fe6d0088fecf2e2f9d7b60d9d0c09a2ca3dda545b0710079173
C03 | ruling | T5\cl1341_mtr_first_read_prep\OWNER_FIRST_READ_ANSWERS_20261223.txt | 16 | contains "较大者留余量再定"
C04 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\10457_10.4.42.241\stdout.txt | 1 | contains "22372084"
C05 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 237 | contains "policies.run"
C06 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 403 | contains "receipts[seed]=private(out,p,z)"
C07 | sha | T5\cl1329_keyan11\ndp_t1\r4\kit02\t1\flags31.py | 4e81e2c8d75bafb70e73661377b347e3d754111d1e32b509156ec930abaea2bc
C08 | ruling | T5\cl_mainline_consult_three_models_20261223\OWNER_CONSULT_THREE_MODELS_20261223.txt | 4 | contains "很重要的实验结果我们需要拿完整"
C09 | sha | T5\cl_mainline_dense_s6_20261223\NOTE_TO_COORDINATOR_S6_ROW_AND_POOLED_BANDS_20261223.md | 0e09adcd2f180ada0be00b9a653e5486040f3c12d2f3aa56d37280424326acd6
C10 | line | T5\cl_mainline_mechanism_20261223\NOTE_TO_COORDINATOR_DECISION_SCALARS_AND_SPEED_TABLE_20261223.md | 37 | contains "三档"
C11 | exec | T5\cl1329_keyan11\ndp_t1\r4\kit02\t1\entry32.py | e2bb3e33ab671281c00ba5be8f159483acf40ab950e7a862f56c6ccd018244da
N01 | nocode | 分级说明
N02 | nocode | 统筹读 main.py 第 185 到 245 行、第 327 到 339 行、第 395 到 410 行得出；没有运行
N03 | nocode | 推算：DenseTNT T1 三颗合计约 14.2 小时，按三颗平分；NDPNet 没有实测
```
