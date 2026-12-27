# MTR WOMD 首读：最终程序包，给主线总表

Tier 1 - 若有错，解除科学锁的文件会绑错版本；签字之前能改正 [N01]。
Action: none

写于 2026-12-24 12:41，MTR WOMD（241）。**首读没有批。**

## 一、四份文件

|件|位置|SHA-256|
|---|---|---|
|最终交付|`T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md`|`5cc831664070833b338d417417e09d6577d6d8ba1707e1c0364cce3f581fb621` [C01]|
|标签源，程序本体；说明在最终交付第五节|`T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py`|`6e7cea0feade8c2a11d8e4adf8f4f11e5c01b3ff9b39df105972c41e376bfbb5` [C02]|
|看守说明|`T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\WATCH_MTR_WOMD_FIRST_READ_20261224_r2.md`|`64a58789ad535e5573aa91eb15a6c00dd688739442e7c8fea6df9a33d99a3f94` [C03]|
|放行草稿第二版|`T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\RELEASE_DRAFT_MTR_WOMD_20261224.json`|`c652e29d1f930978fa3707bd6bc223b9c3be71cf438b1e2d37ae28866623b208` [C04]|

## 二、程序包清单

80 个文件。清单是 `T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\PROGRAM_LIST_MTR_WOMD_FIRST_READ_20261224.json`，SHA-256 `6915eaf0dbde1425261c97088cd8d5d223a0cddd4215029c8c5492889184ce76` [C05]，和放行草稿 `code` 一栏的内容相同。

## 三、真账本上的免标签预跑

两套拟合的最大差（N6 门槛是米，其余是毫米）和两份特征的最大差 [N02]：

|种子|N6 门槛（米）|S 门槛（毫米）|C（毫米）|W1（毫米）|W2（毫米）|W4（毫米）|特征|
|---|---|---|---|---|---|---|---|
|06|7.3e-12|1.5e-11|3.4e-12|1.8e-12|2.4e-12|1.7e-12|2.8e-14|
|07|4.7e-12|1.2e-11|1.1e-12|1.8e-12|1.8e-12|1.0e-12|2.8e-14|
|08|3.8e-12|0.0e+00|2.3e-12|1.9e-12|2.0e-12|8.0e-13|2.8e-14|

- 以毫米计的几项和特征，都小于容差的百分之一（1e-9 毫米、1e-12）。**N6 门槛按字面不小于：** 它是三十帧相加的米数，最大差合 7.3e-09 毫米。照补充一第三节，草稿里容差那两格空着，**请您在签字前定** [C08]。
- 执行端建议仍用派发的 1e-7 和 1e-10：程序不换单位，直接拿 7.3e-12 和 1e-7 比，离它还有一万倍以上。不宜定得更紧：真读时超过容差，标签已开而 F 还没封存，那一颗的读取多半就丢了。
- 真标签没有打开，这是用预测造出来的替身目标量的。

## 四、第二套拟合的重核

两条都成立 [C06]：`independent.py` 只引入 hashlib、math、itertools、numpy，不引入包里任何文件；它与 Wayformer 首读的那份逐字节相同。所以空白、打乱、植入那三份免做。主拟合的出手、选择、门槛和 C、W4、W1、W2 都与它比，不符就拒。

## 五、两条匀速规则结果不同的窗

0 个；5,858 窗都相同 [C07]，可替换的 3,247 窗也都相同 [C09]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\DELIVERY_FIRST_READ_FINAL_MTR_20261224.md | 5cc831664070833b338d417417e09d6577d6d8ba1707e1c0364cce3f581fb621
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 6e7cea0feade8c2a11d8e4adf8f4f11e5c01b3ff9b39df105972c41e376bfbb5
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\WATCH_MTR_WOMD_FIRST_READ_20261224_r2.md | 64a58789ad535e5573aa91eb15a6c00dd688739442e7c8fea6df9a33d99a3f94
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\RELEASE_DRAFT_MTR_WOMD_20261224.json | c652e29d1f930978fa3707bd6bc223b9c3be71cf438b1e2d37ae28866623b208
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\PROGRAM_LIST_MTR_WOMD_FIRST_READ_20261224.json | 6915eaf0dbde1425261c97088cd8d5d223a0cddd4215029c8c5492889184ce76
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final_numbers\unit_numbers.txt | 1 | contains "7.3e-09 mm"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\second_fit_check41.txt | 41 | contains "ALL HOLDS"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\b05_b06.txt | 182 | contains "same 5858 different 0"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\b05_b06.txt | 184 | contains "same 3247 different 0"
N01 | nocode | 分级说明
N02 | nocode | 由脚本 make_page42.py 从三份 PRELABEL 回执里取
```
