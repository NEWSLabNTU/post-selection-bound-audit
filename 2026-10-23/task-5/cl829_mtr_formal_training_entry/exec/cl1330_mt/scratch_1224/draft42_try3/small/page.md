# MTR WOMD 首读：最终程序包，给主线总表

Tier 1 - 若有错，解除科学锁的文件会绑错版本；签字之前能改正 [N01]。
Action: none

写于 {{NOW}}，MTR WOMD（241）。**首读没有批。**

## 一、四份文件

|件|位置|SHA-256|
|---|---|---|
|最终交付|`T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\draft42_try3\small\delivery.md`|`48168fa99cb7e014e77dbf4af79fc5b2a50caac8e820883ea7326f88bc713ac9` [C01]|
|标签源，程序本体；说明在最终交付第五节|`T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py`|`6e7cea0feade8c2a11d8e4adf8f4f11e5c01b3ff9b39df105972c41e376bfbb5` [C02]|
|看守说明|`T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\draft42_try3\small\watch.md`|`48168fa99cb7e014e77dbf4af79fc5b2a50caac8e820883ea7326f88bc713ac9` [C03]|
|放行草稿第二版|`T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\draft42_try3\small\draft.json`|`3a09ab8620c32dc544a5dfc7dd448313fbad7f8c06b51080adf801c940311ecd` [C04]|

## 二、程序包清单

80 个文件，清单的摘要 `6915eaf0dbde1425261c97088cd8d5d223a0cddd4215029c8c5492889184ce76` [C05]。清单在放行草稿的 `code` 一栏里。

## 三、真账本上的免标签预跑

两套拟合的最大差（毫米）和两份特征的最大差 [N02]：

|种子|N6 门槛|S 门槛|C|W1|W2|W4|特征|
|---|---|---|---|---|---|---|---|
|06|8.1e-13|8.0e-13|2.3e-13|4.5e-13|5.7e-13|1.7e-13|7.1e-15|
|07|1.7e-13|5.0e-12|5.7e-13|1.1e-13|2.3e-13|2.3e-13|7.1e-15|
|08|1.8e-15|2.0e-11|9.1e-13|4.5e-13|4.5e-13|3.4e-13|7.1e-15|

- 都小于容差的百分之一（1e-9 毫米、1e-12）：是，草稿里照派发写了 1e-7 毫米和 1e-10。
- N6 的投影和门槛是三十帧相加、以米为单位的量，不是毫米；程序用同一个容差比。

## 四、第二套拟合的重核

`independent.py` 一个字节没有改，只引入 hashlib、math、itertools、numpy；主拟合的出手、选择、门槛和 C、W4、W1、W2 都与它比，不符就拒。都成立 [C06]。

## 五、两条匀速规则结果不同的窗

0 个；5,858 窗都相同，可替换的 3,247 窗也都相同 [C07]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\draft42_try3\small\delivery.md | 48168fa99cb7e014e77dbf4af79fc5b2a50caac8e820883ea7326f88bc713ac9
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\code\labels41.py | 6e7cea0feade8c2a11d8e4adf8f4f11e5c01b3ff9b39df105972c41e376bfbb5
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\draft42_try3\small\watch.md | 48168fa99cb7e014e77dbf4af79fc5b2a50caac8e820883ea7326f88bc713ac9
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\draft42_try3\small\draft.json | 3a09ab8620c32dc544a5dfc7dd448313fbad7f8c06b51080adf801c940311ecd
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\scratch_1224\draft42_try3\small_manifest.txt | 1 | contains "6915eaf0dbde1425261c97088cd8d5d223a0cddd4215029c8c5492889184ce76"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\final32\second_fit_check41.txt | 41 | contains "ALL HOLDS"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_final\records\site241\b05_b06.txt | 182 | contains "same 5858 different 0"
N01 | nocode | 分级说明
N02 | nocode | 由脚本 make_page42.py 从三份 PRELABEL 回执里取
```
